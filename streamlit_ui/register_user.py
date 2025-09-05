import streamlit as st
import cv2
import os
import shutil
import pandas as pd
import numpy as np
from deepface import DeepFace

def show_register_user():
    """
    Creates a modern, guided face registration page using Streamlit's
    built-in camera widget for improved stability and user experience.
    """
    st.title("🧑‍💼 Register Your Face")
    
    logged_in_user = st.session_state.get('enroll_no')
    if not logged_in_user:
        st.error("Could not identify logged-in user. Please log in again.")
        return

    USER_DB_PATH = "authorized_users.csv"
    user_db = pd.read_csv(USER_DB_PATH)
    user_record = user_db[user_db['enroll_no'] == logged_in_user]

    # Use the correct 'account_status' column
    if not user_record.empty and user_record.iloc[0]['account_status'] == 'yes':
        st.success("✅ You have already completed your face registration.")
        st.info("Your account is fully active and ready for attendance marking.")
        return

    # --- Registration State Initialization ---
    PICS_TO_TAKE = 5
    if 'pics_taken' not in st.session_state:
        st.session_state.pics_taken = 0
    
    user_folder = os.path.join("dataset", str(logged_in_user))
    os.makedirs(user_folder, exist_ok=True)
    
    # --- UI Layout ---
    st.progress(st.session_state.pics_taken / PICS_TO_TAKE, text=f"Capture Progress: {st.session_state.pics_taken} / {PICS_TO_TAKE}")

    col1, col2 = st.columns([2, 1])
    with col1:
        with st.container(border=True):
            st.subheader("Step 1: Take Picture")
            st.info("Please look directly at the camera and click the 'Take photo' button below.")
            
            img_file_buffer = st.camera_input(
                "Capture your face", 
                label_visibility="collapsed",
                disabled=(st.session_state.pics_taken >= PICS_TO_TAKE)
            )

    with col2:
        with st.container(border=True):
            st.subheader("Step 2: Captured Images")
            preview_container = st.container(height=500)
            
    # --- Logic to process the captured image ---
    if img_file_buffer is not None:
        bytes_data = img_file_buffer.getvalue()
        cv2_img = cv2.imdecode(np.frombuffer(bytes_data, np.uint8), cv2.IMREAD_COLOR)

        try:
            dfs = DeepFace.find(
                img_path=cv2_img, 
                db_path="dataset", 
                model_name="VGG-Face", 
                detector_backend="mtcnn",
                enforce_detection=True, 
                silent=True
            )
            
            if any(not df.empty for df in dfs):
                st.error("This face seems to be already registered under another user.")
                if os.path.exists(user_folder): shutil.rmtree(user_folder)
            else:
                img_path = os.path.join(user_folder, f"face_{st.session_state.pics_taken + 1}.jpg")
                cv2.imwrite(img_path, cv2_img)
                st.session_state.pics_taken += 1
                st.toast(f"Image {st.session_state.pics_taken} captured!", icon="👍")
                st.rerun()

        except ValueError:
            st.warning("No clear face was detected in the photo. Please try again.")
        except Exception as e:
            st.error(f"An error occurred: {e}")

    # --- Finalization ---
    if st.session_state.pics_taken >= PICS_TO_TAKE:
        # Use the correct 'account_status' column
        user_db.loc[user_db['enroll_no'].astype(str) == str(logged_in_user), 'account_status'] = 'yes'
        user_db.to_csv(USER_DB_PATH, index=False)
        
        st.success("✅ Face Registration Complete!")
        st.info("Your account is now fully active and ready for attendance marking on the Dashboard.")
        
        if 'pics_taken' in st.session_state:
            del st.session_state['pics_taken']
    
    # --- Show Captured Previews ---
    with preview_container:
        if os.path.exists(user_folder):
            img_files = sorted(os.listdir(user_folder))
            st.image([os.path.join(user_folder, f) for f in img_files], width=100)