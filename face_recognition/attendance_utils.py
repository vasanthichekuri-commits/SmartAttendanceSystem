import csv
import os
from datetime import datetime

ATTENDANCE_FILE = "attendance.csv"
SESSION_LOG = set()

def mark_attendance(name):
    if name in SESSION_LOG:
        return  # Already marked in this session

    time_now = datetime.now()
    date_str = time_now.strftime("%Y-%m-%d")
    time_str = time_now.strftime("%H:%M:%S")

    # Check if file exists
    file_exists = os.path.isfile(ATTENDANCE_FILE)

    with open(ATTENDANCE_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Date", "Time"])  # header
        writer.writerow([name, date_str, time_str])

    SESSION_LOG.add(name)
    print(f"[✔] Attendance marked for {name} at {time_str}")
