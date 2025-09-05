import streamlit as st
import pandas as pd
import os
from datetime import datetime, timedelta
from captcha.image import ImageCaptcha
import random, string

def show_auth_page():
    """
    Displays the authentication page with Login/Registration tabs,
    password recovery, and a local image CAPTCHA for security.
    """
    st.title("Welcome to the Face Attendance System")
    USER_DB_PATH = "authorized_users.csv"
    DELETED_DB_PATH = "deleted_users.csv"

    # CAPTCHA Configuration
    captcha_chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    length_captcha = 4
    width = 250
    height = 100
    image_captcha = ImageCaptcha(width=width, height=height)

    if 'forgot_password_flow' not in st.session_state:
        st.session_state.forgot_password_flow = False

    if not os.path.exists(USER_DB_PATH):
        # Use 'account_status' instead of 'registered_status'
        df = pd.DataFrame(columns=['enroll_no', 'password', 'account_status', 'security_question', 'security_answer', 'deletion_date'])
        default_admin = {'enroll_no': 'admin', 'password': 'admin', 'account_status': 'yes', 'security_question': 'What is your favorite color?', 'security_answer': 'blue','deletion_date': None}
        df = pd.concat([df, pd.DataFrame([default_admin])], ignore_index=True)
        df.to_csv(USER_DB_PATH, index=False)

    if st.session_state.forgot_password_flow:
        forgot_password_flow()
        if st.button("⬅️ Back to Login"):
            st.session_state.forgot_password_flow = False
            st.rerun()
        return

    login_tab, register_tab = st.tabs(["🔐 Login", "📝 Register"])
    
    with login_tab:
        st.subheader("Login to Your Account")
        
        col1, col2 = st.columns([3, 1])
        with col1:
            if 'login_captcha_text' not in st.session_state:
                st.session_state.login_captcha_text = ''.join(random.choices(captcha_chars, k=length_captcha))
            captcha_image_data = image_captcha.generate(st.session_state.login_captcha_text)
            st.image(captcha_image_data)
        with col2:
            st.write("") 
            st.write("")
            if st.button("🔄 Refresh", use_container_width=True):
                if 'login_captcha_text' in st.session_state:
                    del st.session_state.login_captcha_text
                st.rerun()
        
        with st.form("login_form"):
            enroll_no = st.text_input("Enrollment No. / Admin ID")
            password = st.text_input("Password", type="password")
            captcha_input = st.text_input("Enter the text from the image above")
            privacy_policy = st.checkbox("I agree to the Privacy Policy and Terms of Service.")
            
            submitted = st.form_submit_button("Login", use_container_width=True, type="primary")

            if submitted:
                if not privacy_policy:
                    st.error("You must agree to the Privacy Policy to proceed.")
                elif captcha_input.strip().upper() != st.session_state.get('login_captcha_text', ''):
                    st.error("CAPTCHA is incorrect. Please try again.")
                    if 'login_captcha_text' in st.session_state:
                        del st.session_state.login_captcha_text
                else:
                    user_db = pd.read_csv(USER_DB_PATH)
                    user_record = user_db[user_db['enroll_no'].astype(str) == str(enroll_no)]
                    
                    if not user_record.empty and str(user_record.iloc[0]['password']) == password:
                        status = user_record.iloc[0]['account_status']
                        
                        if status == 'pending_approval':
                            st.warning("Your registration is pending. Please wait for an administrator to approve your account.")
                        elif status == 'deleted':
                            st.error("This user account has been deleted by an admin.")
                        else: # If status is 'yes' or 'no' (approved), login is successful
                            st.session_state.logged_in = True
                            st.session_state.enroll_no = enroll_no
                            if 'login_captcha_text' in st.session_state:
                                del st.session_state.login_captcha_text
                            st.success("Logged in successfully!")
                            st.rerun()
                    else:
                        is_deleted = False
                        if os.path.exists(DELETED_DB_PATH):
                            deleted_db = pd.read_csv(DELETED_DB_PATH)
                            if str(enroll_no) in deleted_db['enroll_no'].astype(str).values:
                                is_deleted = True
                        
                        if is_deleted:
                            st.error("User is not found, please first register this number.")
                        else:
                            st.error("Invalid ID or Password.")
                        
                        if 'login_captcha_text' in st.session_state:
                            del st.session_state.login_captcha_text
        
        if st.button("Forgot Password?"):
            st.session_state.forgot_password_flow = True
            st.rerun()

    with register_tab:
        st.subheader("Create a New Account")

        col1_reg, col2_reg = st.columns([3, 1])
        with col1_reg:
            if 'reg_captcha_text' not in st.session_state:
                st.session_state.reg_captcha_text = ''.join(random.choices(captcha_chars, k=length_captcha))
            captcha_image_data_reg = image_captcha.generate(st.session_state.reg_captcha_text)
            st.image(captcha_image_data_reg)
        with col2_reg:
            st.write("")
            st.write("")
            if st.button("🔄 Refresh", key="reg_refresh", use_container_width=True):
                if 'reg_captcha_text' in st.session_state:
                    del st.session_state.reg_captcha_text
                st.rerun()
        
        with st.form("registration_form"):
            new_enroll_no = st.text_input("Choose an Enrollment No.")
            new_password = st.text_input("Choose a Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")
            st.markdown("---")
            st.subheader("Security Question")
            questions = ("What is your mother's maiden name?", "What was the name of your first pet?", "What city were you born in?")
            security_question = st.selectbox("Choose a question", options=questions)
            security_answer = st.text_input("Your Answer").lower()
            
            captcha_input_reg = st.text_input("Enter the text from the image above", key="reg_captcha")
            privacy_policy_reg = st.checkbox("I agree to the Privacy Policy and Terms of Service.", key="reg_policy")
            
            if st.form_submit_button("Register", use_container_width=True):
                if not privacy_policy_reg:
                    st.error("You must agree to the Privacy Policy to proceed.")
                elif captcha_input_reg.strip().upper() != st.session_state.get('reg_captcha_text', ''):
                    st.error("CAPTCHA is incorrect. Please try again.")
                    if 'reg_captcha_text' in st.session_state: del st.session_state.reg_captcha_text
                else:
                    was_recently_deleted = False
                    if os.path.exists(DELETED_DB_PATH):
                        deleted_db = pd.read_csv(DELETED_DB_PATH)
                        deleted_record = deleted_db[deleted_db['enroll_no'].astype(str) == str(new_enroll_no)]
                        if not deleted_record.empty:
                            deletion_date = datetime.strptime(str(deleted_record.iloc[0]['deletion_date']), '%Y-%m-%d').date()
                            days_since_deletion = (datetime.now().date() - deletion_date).days
                            if days_since_deletion <= 5:
                                was_recently_deleted = True

                    user_db = pd.read_csv(USER_DB_PATH)

                    if was_recently_deleted:
                        st.error("User not found or not used same number enrollment no. and password for next 5 days.")
                    elif new_enroll_no in user_db['enroll_no'].values:
                        st.error("This Enrollment No. is already taken.")
                    elif not all([new_enroll_no, new_password, security_answer]):
                        st.error("All fields are required.")
                    elif new_password != confirm_password:
                        st.error("Passwords do not match.")
                    else:
                        new_user_data = {
                            'enroll_no': [new_enroll_no], 
                            'password': [new_password], 
                            'account_status': ['pending_approval'], # Set new user status
                            'security_question': [security_question], 
                            'security_answer': [security_answer], 
                            'deletion_date': [None]
                        }
                        new_user = pd.DataFrame(new_user_data)
                        updated_db = pd.concat([user_db, new_user], ignore_index=True)
                        updated_db.to_csv(USER_DB_PATH, index=False)
                        st.success("Registration successful! An administrator must approve your account before you can log in.")
                        if 'reg_captcha_text' in st.session_state: del st.session_state.reg_captcha_text

    st.markdown("---")
    st.markdown("Are you an administrator? [Click here to access the Admin Panel](/?page=admin)")

def forgot_password_flow():
    """
    Handles the multi-step process for a user to reset their password.
    """
    st.title("🔑 Password Reset")
    USER_DB_PATH = "authorized_users.csv"
    user_db = pd.read_csv(USER_DB_PATH)

    enroll_no = st.text_input("Enter your Enrollment No. to begin")
    if not enroll_no: return

    user_record = user_db[user_db['enroll_no'].astype(str) == str(enroll_no)]
    if user_record.empty:
        st.error("Enrollment No. not found."); return

    question = user_record.iloc[0]['security_question']
    correct_answer = user_record.iloc[0]['security_answer']
    
    st.subheader("Answer your security question:")
    st.info(f"**Question:** {question}")
    user_answer = st.text_input("Your Answer").lower()

    if user_answer and user_answer.strip() == correct_answer:
        st.success("✅ Answer correct!")
        with st.form("reset_password_form"):
            st.subheader("Set a new password")
            new_password = st.text_input("New Password", type="password")
            confirm_new_password = st.text_input("Confirm New Password", type="password")
            if st.form_submit_button("Reset Password"):
                if not new_password or new_password != confirm_new_password:
                    st.error("Passwords do not match or are empty.")
                else:
                    user_db.loc[user_db['enroll_no'].astype(str) == str(enroll_no), 'password'] = new_password
                    user_db.to_csv(USER_DB_PATH, index=False)
                    st.success("Password has been reset successfully! You can now log in.")
    elif user_answer:
        st.error("Incorrect answer.")