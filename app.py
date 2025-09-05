import streamlit as st
import os
from streamlit_ui.dashboard import show_dashboard
from streamlit_ui.admin_panel import show_admin_panel
from streamlit_ui.register_user import show_register_user
from streamlit_ui.analytics_page import show_analytics
from streamlit_ui.auth_page import show_auth_page
from streamlit_ui.admin_login_page import show_admin_login_page
from streamlit_ui.profile_page import show_profile_page # Import the new profile page

def create_required_dirs():
    """
    Ensures that all necessary directories for the application exist.
    """
    dirs = ["dataset", "attendance_logs"]
    for dir_name in dirs:
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)

def main_app():
    """
    This function runs the main application for regular, logged-in users.
    """
    st.sidebar.title("Navigation")
    st.sidebar.info(f"Logged in as: **{st.session_state.get('enroll_no', '')}**")

    # The navigation now includes the "My Profile" page
    PAGES = {
        "📸 Dashboard": show_dashboard,
        "🧑‍💼 Register Face": show_register_user,
        "📊 Analytics": show_analytics,
        "👤 My Profile": show_profile_page,
    }
    selection = st.sidebar.radio("Go to", list(PAGES.keys()))
    
    if st.sidebar.button("Logout"):
        st.session_state.clear()
        # UPDATED: Using the modern, official command
        st.rerun()
        
    PAGES[selection]()

def admin_app():
    """
    This function runs the dedicated admin application flow.
    """
    if not st.session_state.get('admin_logged_in', False):
        show_admin_login_page()
    else:
        show_admin_panel()

def main():
    """
    This is the main router for the entire application.
    """
    create_required_dirs()
    st.set_page_config(page_title="Face Attendance System", page_icon="✅", layout="wide")
    
    # UPDATED: Using the modern, official command for URL parameters
    page = st.query_params.get("page", "main")

    if page == "admin":
        admin_app()
    else:
        if not st.session_state.get('logged_in', False):
            show_auth_page()
        else:
            main_app()

if __name__ == "__main__":
    main()