import streamlit as st
import cv2
import os
import pandas as pd
from datetime import datetime
import time
from deepface import DeepFace
from utils.face_utils import mark_attendance

def show_dashboard():
    """
    Creates a modern, real-time attendance dashboard using DeepFace.
    """
    st.title("📊 Real-Time Attendance Dashboard")
    st.markdown("---")

    # --- Session State Initialization ---
    if 'camera_active' not in st.session_state:
        st.session_state.camera_active = False
    if 'todays_attendance' not in st.session_state:
        st.session_state.todays_attendance = set()

    # --- Data Loading and KPI Calculation ---
    log_file = "attendance_logs/log.csv"
    user_db_path = "authorized_users.csv"

    total_users = len(pd.read_csv(user_db_path)) if os.path.exists(user_db_path) else 0
    present_today_count = 0
    
    if os.path.exists(log_file) and os.path.getsize(log_file) > 0:
        log_df = pd.read_csv(log_file) # Reads header automatically
        today_str = datetime.now().strftime('%Y-%m-%d')
        if 'Date' in log_df.columns:
            today_df = log_df[log_df['Date'] == today_str]
            present_today_count = today_df['Name'].nunique()
            st.session_state.todays_attendance = set(today_df['Name'])
        else:
             today_df = pd.DataFrame()
    else:
        today_df = pd.DataFrame()

    attendance_rate = (present_today_count / total_users * 100) if total_users > 0 else 0

    # --- KPI Metrics Display ---
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Registered Users", f"{total_users} 👥")
    col2.metric("Users Present Today", f"{present_today_count} ✅")
    col3.metric("Daily Attendance Rate", f"{attendance_rate:.2f}%")
    clock_placeholder = col4.empty()

    st.markdown("---")
    
    # --- UI Layout ---
    col1, col2 = st.columns([2, 1])
    with col1:
        with st.container(border=True):
            st.subheader("📷 Live Camera Feed")
            stframe = st.empty()
            status_placeholder = st.empty()

    with col2:
        with st.container(border=True):
            st.subheader("📝 Today's Attendance Log")
            if not today_df.empty:
                st.dataframe(today_df[['Name', 'Time']].sort_values(by='Time'), use_container_width=True)
            else:
                st.info("Log is empty for today.")

    # --- Camera Controls ---
    st.sidebar.header("Camera Controls")
    if st.sidebar.button("Start Camera", type="primary", use_container_width=True):
        st.session_state.camera_active = True
        st.rerun() # UPDATED to modern command
    if st.sidebar.button("Stop Camera", use_container_width=True):
        st.session_state.camera_active = False
        st.rerun() # UPDATED to modern command

    # --- Main Camera Loop using DeepFace ---
    if st.session_state.camera_active:
        cap = cv2.VideoCapture(0)
        db_path = "dataset"

        if not os.path.exists(db_path) or not any(os.scandir(db_path)):
            st.warning("Dataset folder is empty. Please register users first.")
            st.session_state.camera_active = False
            return

        status_placeholder.info("Camera started. Looking for faces...")

        while st.session_state.camera_active:
            ret, frame = cap.read()
            if not ret:
                st.error("Failed to grab frame from camera."); break
            
            clock_placeholder.metric("Current Time", datetime.now().strftime("%H:%M:%S"))

            try:
                dfs = DeepFace.find(
                    img_path=frame,
                    db_path=db_path,
                    model_name="VGG-Face",
                    enforce_detection=False,
                    silent=True
                )

                if dfs and not dfs[0].empty:
                    best_match = dfs[0].iloc[0]
                    identity = best_match['identity']
                    name = os.path.basename(os.path.dirname(identity))

                    if name not in st.session_state.todays_attendance:
                        mark_attendance(name)
                        st.session_state.todays_attendance.add(name)
                        status_placeholder.success(f"Welcome, {name}! Attendance marked.")
                        time.sleep(3)
                        st.rerun() # UPDATED to modern command
                    
                    x, y, w, h = best_match['source_x'], best_match['source_y'], best_match['source_w'], best_match['source_h']
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.putText(frame, name.replace("_", " "), (x, y - 10), cv2.FONT_HERSHEY_DUPLEX, 0.7, (255, 255, 255), 1)
            except Exception:
                pass

            stframe.image(frame, channels="BGR")
        
        cap.release()
        if not st.session_state.camera_active:
            status_placeholder.info("Camera stopped.")
    else:
        clock_placeholder.metric("Current Time", datetime.now().strftime("%H:%M:%S"))