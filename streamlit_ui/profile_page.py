import streamlit as st
import pandas as pd
import os
from datetime import datetime

def show_profile_page():
    """
    Creates a user profile page to view personal data and manage credentials.
    """
    st.title(f"👤 My Profile")
    st.markdown("---")

    logged_in_user = st.session_state.get('enroll_no')
    if not logged_in_user:
        st.error("Could not identify logged-in user. Please log in again.")
        return

    USER_DB_PATH = "authorized_users.csv"
    user_db = pd.read_csv(USER_DB_PATH)
    user_record = user_db[user_db['enroll_no'] == logged_in_user].iloc[0]

    # --- Display User Information ---
    st.header(f"Welcome, {logged_in_user}!")
    
    tab1, tab2, tab3 = st.tabs(["My Attendance", "My Photos", "Manage Account"])

    # --- Tab 1: My Attendance ---
    with tab1:
        st.subheader("My Attendance History")
        log_file = "attendance_logs/log.csv"
        if os.path.exists(log_file) and os.path.getsize(log_file) > 0:
            log_df = pd.read_csv(log_file)
            my_attendance = log_df[log_df['Name'] == logged_in_user]
            
            if not my_attendance.empty:
                st.dataframe(my_attendance, use_container_width=True)
                st.line_chart(my_attendance.set_index('Date')['Time'])
            else:
                st.info("You have no attendance records yet.")
        else:
            st.info("No attendance has been logged in the system yet.")

    # --- Tab 2: My Registered Photos ---
    with tab2:
        st.subheader("My Registered Photos")
        user_folder = os.path.join("dataset", str(logged_in_user))
        if os.path.exists(user_folder):
            img_files = sorted(os.listdir(user_folder))
            st.image([os.path.join(user_folder, f) for f in img_files], caption=[f"Image {i+1}" for i in range(len(img_files))], width=150)
        else:
            st.warning("You have not completed your face registration yet.")

    # --- Tab 3: Manage Account ---
    with tab3:
        st.subheader("Update Your Credentials")

        with st.form("update_password_form"):
            st.write("Change Your Password")
            new_password = st.text_input("New Password", type="password")
            confirm_password = st.text_input("Confirm New Password", type="password")
            if st.form_submit_button("Update Password", type="primary"):
                if not new_password or new_password != confirm_password:
                    st.warning("Passwords do not match or are empty.")
                else:
                    user_db.loc[user_db['enroll_no'] == logged_in_user, 'password'] = new_password
                    user_db.to_csv(USER_DB_PATH, index=False)
                    st.success("Password updated successfully!")
        
        st.markdown("---")

        with st.form("update_security_form"):
            st.write("Change Your Security Question")
            questions = ("What is your mother's maiden name?", "What was the name of your first pet?", "What city were you born in?")
            current_question = user_record['security_question']
            # Set index to the current question for better user experience
            current_index = questions.index(current_question) if current_question in questions else 0
            
            new_question = st.selectbox("New Security Question", options=questions, index=current_index)
            new_answer = st.text_input("New Answer").lower()

            if st.form_submit_button("Update Security Info", type="primary"):
                if not new_answer:
                    st.warning("Answer cannot be empty.")
                else:
                    user_db.loc[user_db['enroll_no'] == logged_in_user, 'security_question'] = new_question
                    user_db.loc[user_db['enroll_no'] == logged_in_user, 'security_answer'] = new_answer
                    user_db.to_csv(USER_DB_PATH, index=False)
                    st.success("Security question and answer updated successfully!")