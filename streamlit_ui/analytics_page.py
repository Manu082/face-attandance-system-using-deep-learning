import streamlit as st
import pandas as pd
import os
from datetime import datetime

def show_analytics():
    """
    Creates a dynamic and interactive analytics dashboard for attendance data.
    """
    st.title("📊 Attendance Analytics Dashboard")
    st.markdown("Explore attendance trends, filter data, and gain insights.")

    # --- Data Loading and Preprocessing ---
    log_file = "attendance_logs/log.csv"

    if not os.path.exists(log_file) or os.path.getsize(log_file) == 0:
        st.warning("No attendance log file found. Mark attendance to generate data.")
        return

    try:
        # This line is updated. Pandas will now automatically read the header.
        df = pd.read_csv(log_file)
        
        # Convert 'Date' and 'Time' columns to appropriate types
        df['Date'] = pd.to_datetime(df['Date'], format='%Y-%m-%d')
        df['Time'] = pd.to_datetime(df['Time'], format='%H:%M:%S').dt.time
    except Exception as e:
        st.error(f"Error loading or processing the log file: {e}")
        return

    if df.empty:
        st.info("No attendance has been recorded yet.")
        return

    # --- Sidebar Filters ---
    st.sidebar.header("Filter Options")
    
    min_date = df['Date'].min().date()
    max_date = df['Date'].max().date()
    
    start_date = st.sidebar.date_input("Start Date", min_date, min_value=min_date, max_value=max_date)
    end_date = st.sidebar.date_input("End Date", max_date, min_value=min_date, max_value=max_date)

    start_date_dt = datetime.combine(start_date, datetime.min.time())
    end_date_dt = datetime.combine(end_date, datetime.max.time())

    all_users = df['Name'].unique()
    selected_users = st.sidebar.multiselect("Select Users", options=all_users, default=all_users)

    # --- Filtering Logic ---
    if not selected_users:
        st.sidebar.warning("Please select at least one user.")
        return
        
    filtered_df = df[
        (df['Date'] >= start_date_dt) & 
        (df['Date'] <= end_date_dt) & 
        (df['Name'].isin(selected_users))
    ]

    if filtered_df.empty:
        st.warning("No attendance data found for the selected filters.")
        return

    # --- Main Dashboard Display ---
    st.markdown("---")

    # Key Metrics
    total_records = len(filtered_df)
    unique_users_in_range = filtered_df['Name'].nunique()
    today = datetime.now().date()
    present_today_df = df[df['Date'].dt.date == today]
    present_today_count = present_today_df['Name'].nunique()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Records in Range", f"{total_records}")
    col2.metric("Unique Users in Range", f"{unique_users_in_range}")
    col3.metric("Users Present Today", f"{present_today_count}")

    st.markdown("---")

    # --- Visualizations ---
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Attendance Count Per Person")
        st.bar_chart(filtered_df['Name'].value_counts())
    with col2:
        st.subheader("Attendance Trend Over Time")
        daily_attendance = filtered_df.groupby(df['Date'].dt.date).size()
        st.line_chart(daily_attendance)

    # --- Today's Attendance List ---
    if not present_today_df.empty:
        with st.expander(f"✅ See Who's Present Today ({today.strftime('%B %d, %Y')})"):
            present_today_df_sorted = present_today_df.sort_values(by='Time')
            st.dataframe(present_today_df_sorted[['Name', 'Time']], use_container_width=True)

    # --- Raw Data Expander ---
    with st.expander("📄 View Filtered Raw Data"):
        st.dataframe(filtered_df)