import streamlit as st
import pandas as pd
import os
from captcha.image import ImageCaptcha
import random, string

def show_admin_login_page():
    """
    Displays a dedicated login page for the administrator, secured with an image CAPTCHA.
    """
    st.title("🔒 Admin Panel Login")
    st.markdown("---")

    USER_DB_PATH = "authorized_users.csv"
    
    # --- UPDATED CAPTCHA Configuration ---
    captcha_chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    length_captcha = 4
    width = 250
    height = 100
    image_captcha = ImageCaptcha(width=width, height=height)

    st.subheader("Admin Login")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        if 'admin_captcha_text' not in st.session_state:
            st.session_state.admin_captcha_text = ''.join(random.choices(captcha_chars, k=length_captcha))
        captcha_image_data = image_captcha.generate(st.session_state.admin_captcha_text)
        st.image(captcha_image_data)
    with col2:
        st.write("")
        st.write("")
        if st.button("🔄 Refresh", use_container_width=True):
            if 'admin_captcha_text' in st.session_state:
                del st.session_state.admin_captcha_text
            st.rerun()

    with st.form("admin_login_form"):
        admin_id = st.text_input("Admin ID", value="admin")
        password = st.text_input("Password", type="password")
        captcha_input = st.text_input("Enter the text from the image above")
        privacy_policy = st.checkbox("I agree to the Privacy Policy and Terms of Service.")

        submitted = st.form_submit_button("Login as Admin", type="primary", use_container_width=True)

        if submitted:
            if not privacy_policy:
                st.error("You must agree to the Privacy Policy to proceed.")
            elif captcha_input.strip().upper() != st.session_state.get('admin_captcha_text', ''):
                st.error("CAPTCHA is incorrect. Please try again.")
                if 'admin_captcha_text' in st.session_state:
                    del st.session_state.admin_captcha_text
            else:
                user_db = pd.read_csv(USER_DB_PATH)
                admin_record = user_db[user_db['enroll_no'] == admin_id]
                
                if not admin_record.empty and admin_record.iloc[0]['password'] == password:
                    st.session_state.admin_logged_in = True
                    if 'admin_captcha_text' in st.session_state:
                        del st.session_state.admin_captcha_text
                    st.success("Admin login successful!")
                    st.rerun()
                else:
                    st.error("Invalid Admin ID or Password.")
                    if 'admin_captcha_text' in st.session_state:
                        del st.session_state.admin_captcha_text

    st.markdown("---")
    st.markdown("Go back to the [User Login Page](/)")