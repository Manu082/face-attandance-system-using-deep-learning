import streamlit as st
import pandas as pd
import os
import shutil
from datetime import datetime

def show_admin_panel():
    st.title("🛠️ Admin Panel")
    st.sidebar.title("Admin Controls")
    if st.sidebar.button("Logout from Admin Panel"):
        st.session_state.admin_logged_in = False
        st.rerun()

    USER_DB_PATH = "authorized_users.csv"
    DELETED_DB_PATH = "deleted_users.csv"
    
    # Add a new tab for approvals
    tab_approval, tab_manage, tab_logs = st.tabs(["🆕 User Approval", "👤 User Management", "📊 Attendance Data"])
    
    # --- NEW: User Approval Tab ---
    with tab_approval:
        st.subheader("Pending Registration Requests")
        user_db = pd.read_csv(USER_DB_PATH)
        
        # Use the new 'account_status' column
        pending_users = user_db[user_db['account_status'] == 'pending_approval']

        if pending_users.empty:
            st.info("There are no new user registration requests.")
        else:
            st.write("The following users are waiting for approval:")
            for index, user in pending_users.iterrows():
                with st.container(border=True):
                    col1, col2, col3 = st.columns([2, 1, 1])
                    enroll_no = user['enroll_no']
                    with col1:
                        st.write(f"**Enrollment No:** {enroll_no}")
                    with col2:
                        if st.button("✅ Approve", key=f"approve_{enroll_no}", use_container_width=True):
                            # Change status from 'pending' to 'no' (approved, user can now log in to register face)
                            user_db.loc[user_db['enroll_no'] == enroll_no, 'account_status'] = 'no'
                            user_db.to_csv(USER_DB_PATH, index=False)
                            st.success(f"User {enroll_no} has been approved.")
                            st.rerun()
                    with col3:
                        if st.button("❌ Reject", key=f"reject_{enroll_no}", use_container_width=True, type="primary"):
                            # Remove the user record completely
                            user_db = user_db[user_db['enroll_no'] != enroll_no]
                            user_db.to_csv(USER_DB_PATH, index=False)
                            st.warning(f"User {enroll_no} has been rejected and deleted.")
                            st.rerun()

    with tab_manage:
        st.subheader("Manage Registered Users")
        dataset_path = "dataset"
        
        user_db = pd.read_csv(USER_DB_PATH)
        # Only show users who are fully approved and registered
        active_users_df = user_db[user_db['account_status'].isin(['yes', 'no'])]
        
        users_with_photos = [
            user for user in active_users_df['enroll_no'].tolist() 
            if os.path.isdir(os.path.join(dataset_path, str(user))) and str(user).lower() != 'admin'
        ]

        if not users_with_photos:
            st.info("No active users have registered their face yet.")
        else:
            selected_user = st.selectbox("Select a User to Manage", users_with_photos)
            
            if selected_user:
                st.write(f"Displaying photos for **{selected_user}**:")
                user_folder = os.path.join(dataset_path, selected_user)
                st.image([os.path.join(user_folder, img) for img in os.listdir(user_folder)], width=120)
                
                with st.expander(f"⚠️ Delete User: {selected_user}"):
                    st.warning("This will permanently remove the user's login and face data.")
                    if st.button(f"Confirm Deletion of {selected_user}", key=f"del_{selected_user}", type="primary"):
                        if not os.path.exists(DELETED_DB_PATH) or os.path.getsize(DELETED_DB_PATH) == 0:
                            deleted_df = pd.DataFrame(columns=['enroll_no', 'deletion_date'])
                        else:
                            deleted_df = pd.read_csv(DELETED_DB_PATH)
                        
                        today_date_str = datetime.now().strftime('%Y-%m-%d')
                        new_deleted_user = pd.DataFrame([{'enroll_no': selected_user, 'deletion_date': today_date_str}])
                        deleted_df = pd.concat([deleted_df, new_deleted_user], ignore_index=True)
                        deleted_df.to_csv(DELETED_DB_PATH, index=False)
                        
                        user_db = user_db[user_db['enroll_no'] != selected_user]
                        user_db.to_csv(USER_DB_PATH, index=False)
                        
                        if os.path.exists(user_folder):
                            shutil.rmtree(user_folder)
                            
                        st.success(f"Successfully and completely deleted all data for user '{selected_user}'.")
                        st.rerun()

    with tab_logs:
        st.subheader("Manage Attendance Logs")
        log_file = "attendance_logs/log.csv"
        if os.path.exists(log_file) and os.path.getsize(log_file) > 0:
            df_log = pd.read_csv(log_file)
            st.dataframe(df_log, use_container_width=True)
            with open(log_file, "rb") as file:
                st.download_button(
                    label="📥 Download Attendance Log",
                    data=file,
                    file_name="attendance_log.csv",
                    use_container_width=True
                )
            with st.expander("⚠️ Clear All Attendance Logs"):
                if st.button("Confirm and Delete All Logs", type="primary"):
                    pd.DataFrame(columns=['Name', 'Time', 'Date']).to_csv(log_file, index=False)
                    st.success("All attendance logs have been cleared.")
                    st.rerun()
        else:
            st.info("No attendance log file found.")