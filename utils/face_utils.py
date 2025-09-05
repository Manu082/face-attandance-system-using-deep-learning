import os
import csv
from datetime import datetime
# The numpy, face_recognition, and cv2 imports are no longer needed here

# --- Constants for File Paths ---
LOG_FILE = "attendance_logs/log.csv"
# DATASET_PATH and EMBEDDINGS_FILE are no longer needed as global constants in this file

def mark_attendance(name):
    """
    Records a user's attendance by appending their name and the current
    time/date to the log CSV file. Creates the file and header if needed.
    """
    # Create directory for logs if it doesn't exist
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    # Check if the log file is empty to decide whether to write the header
    write_header = not os.path.exists(LOG_FILE) or os.path.getsize(LOG_FILE) == 0

    time_now = datetime.now().strftime("%H:%M:%S")
    date_now = datetime.now().strftime("%Y-%m-%d")

    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if write_header:
            writer.writerow(["Name", "Time", "Date"])
        writer.writerow([name, time_now, date_now])