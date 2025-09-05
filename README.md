ፊት Face Attendance System using Deep Learning
<div align="center">
<img src="https://www.google.com/search?q=https://placehold.co/600x300/2B303B/E0E0E0%3Ftext%3DApp%2BScreenshot%2BHere%26font%3Dinter" alt="Project Screenshot or GIF">
</div>

<p align="center">
A real-time, AI-powered attendance system that uses facial recognition to automatically mark attendance. Built with Python, Streamlit, and DeepFace.
</p>

<p align="center">
<img alt="Python" src="https://www.google.com/search?q=https://img.shields.io/badge/Python-3.10%2B-blue%3Fstyle%3Dfor-the-badge%26logo%3Dpython%26logoColor%3Dwhite">
<img alt="Streamlit" src="https://www.google.com/search?q=https://img.shields.io/badge/Streamlit-1.25%2B-FF4B4B%3Fstyle%3Dfor-the-badge%26logo%3Dstreamlit%26logoColor%3Dwhite">
<img alt="License" src="https://www.google.com/search?q=https://img.shields.io/badge/License-MIT-green%3Fstyle%3Dfor-the-badge">
</p>

📋 Table of Contents
About The Project

✨ Key Features

🚀 Getting Started

Prerequisites

Installation

▶️ How to Run

📂 Project Structure

🤝 Contributing

📄 License

📧 Contact

🌟 About The Project
This project eliminates the need for manual attendance tracking by leveraging the power of deep learning and computer vision. It provides a seamless and secure way to record attendance through facial recognition. The intuitive web interface, built with Streamlit, allows for easy user registration and management.

Built With:

Python

Streamlit for the web interface

OpenCV for real-time video capture

DeepFace for the core facial recognition engine

Pandas for data handling

✨ Key Features
Real-Time Face Recognition: Instantly detects and identifies registered users via webcam.

Secure User Registration: New users can easily register their face through the app interface.

Automated Attendance Logging: Automatically records attendance in a CSV file with names and timestamps.

User-Friendly Web UI: A clean and interactive dashboard for managing the system.

Login with Captcha: Enhanced security for user authentication.

🚀 Getting Started
Follow these instructions to get a copy of the project up and running on your local machine.

Prerequisites
Make sure you have Python (version 3.8 or higher) and pip installed on your system.

Installation
Clone the Repository:

git clone [https://github.com/Manu082/face-attandance-system-using-deep-learning.git](https://github.com/Manu082/face-attandance-system-using-deep-learning.git)
cd face-attandance-system-using-deep-learning

Create and Activate a Virtual Environment:

Windows:

python -m venv venv
.\venv\Scripts\activate

macOS / Linux:

python3 -m venv venv
source venv/bin/activate

Install Required Packages:
All the necessary libraries are listed in requirements.txt.

pip install -r requirements.txt

▶️ How to Run
Once the installation is complete, run the following command in your terminal from the project's root directory:

streamlit run app.py

Your web browser will automatically open to the application's interface.

📂 Project Structure
Here is an overview of the project's file structure:

├── .streamlit/         # Streamlit configuration files
├── dataset/            # Stores registered user images
├── utils/              # Utility scripts and helper functions
├── .gitignore          # Files for Git to ignore
├── app.py              # The main Streamlit application script
├── authorized_users.csv # Database of registered users
├── attendance_log.csv  # Generated attendance records (example)
├── requirements.txt    # List of Python dependencies
└── README.md           # You are here

🤝 Contributing
Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are greatly appreciated.

If you have a suggestion that would make this better, please fork the repo and create a pull request. You can also simply open an issue with the tag "enhancement".

Fork the Project

Create your Feature Branch (git checkout -b feature/AmazingFeature)

Commit your Changes (git commit -m 'Add some AmazingFeature')

Push to the Branch (git push origin feature/AmazingFeature)

Open a Pull Request

📄 License
Distributed under the MIT License. See LICENSE for more information.

📧 Contact
Manas Didwania - [Your Email Address] - [Link to Your LinkedIn, optional]

Project Link: https://github.com/Manu082/face-attandance-system-using-deep-learning
