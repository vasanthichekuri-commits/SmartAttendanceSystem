# Smart Attendance System - User Guide

## Quick Start

### Launch the App
1. **Desktop Shortcut**: Double-click **"Smart Attendance System"** on your desktop
2. **Manual**: Open your browser and go to `http://localhost:5000`

## Features & How to Use

### 1. 📊 Dashboard
- **View Statistics**: See how many people are marked present/absent today
- **Quick Mark Present**: Manually mark someone present by entering their name

### 2. 📝 Registration
Register new people for attendance tracking:
1. Go to **"📝 Registration"** tab
2. Enter the person's **Full Name**
3. (Optional) Add Email and ID
4. Click **"Start Camera"**
5. The system will **automatically detect** and capture 3 face images
6. You'll see progress: "Captured 1/3", "Captured 2/3", "Captured 3/3"
7. Once 3 faces are captured, registration is **complete automatically**
8. Click **"✅ Complete Registration"** to save

### 3. 🤳 Face Recognition
Automatically detect and mark attendance:
1. Go to **"🤳 Recognize"** tab
2. Click **"Start Camera"**
3. (Optional) Check **"Auto Capture"** to enable continuous scanning
4. The system will **automatically recognize** registered faces
5. When a face is recognized:
   - Name appears: "✅ John Doe recognized! (85% confidence)"
   - Attendance is marked automatically
   - Person's name added to **"✅ Present List"**

### 4. ✅ Present List
View everyone marked present today:
1. Go to **"✅ Present List"** tab
2. See the name of each person and the time they were marked present
3. **Delete an entry** by clicking the "Delete" button if needed
4. **Statistics updated** automatically in dashboard

### 5. ❌ Absentees List
View who hasn't been marked present:
1. Go to **"❌ Absentees List"** tab
2. See list of all registered people not marked present
3. Shows when each person was registered

### 6. 📋 All Records
View complete attendance history:
1. Go to **"📋 All Records"** tab
2. See all attendance entries with dates and times
3. Useful for generating reports

## Tips for Best Results

### ✅ Registration Tips
- **Good lighting**: Ensure bright, even lighting on the face
- **Front facing**: Face the camera directly, not at an angle
- **Still position**: Keep your face still while capturing
- **Face visible**: Make sure entire face is visible in the video
- **3 images**: System captures 3 different angles for better accuracy

### 🤳 Recognition Tips
- **Good lighting**: Better lighting = more accurate recognition
- **Distance**: Keep your face about 1-2 feet from camera
- **Clear view**: No obstructions like hands or objects blocking face
- **Natural expression**: Smile or keep neutral expression
- **Auto capture**: Let the system automatically detect your face

## API Details

The system has 2 servers running:
- **Node.js Server** (Port 5000): Web interface
- **Python Face API** (Port 5001): Face recognition engine

## Troubleshooting

### Camera Not Working
- Check browser permissions for camera access
- Allow camera access when browser asks
- Try refreshing the page (Ctrl+F5)

### Face Not Being Detected
- Ensure good lighting on your face
- Face the camera directly
- Keep your face fully visible
- Move closer to camera if too far away

### Registration Taking Too Long
- Make sure face is visible throughout capture
- Check if there's enough lighting
- Try repositioning your face in the frame

### Recognition Accuracy Low
- Register people in good lighting conditions
- Capture faces at similar distances as they'll appear during recognition
- Ensure clear, frontal view of face

## Data Storage

- **Embeddings**: Stored in `embeddings/` folder as `.npy` files
- **Attendance Records**: Stored in `attendance.csv`
- **Registered People**: Saved locally in browser storage

## Support

For issues or improvements, check the logs in the terminal windows running the servers.

---
**Version**: 1.0  
**Last Updated**: March 5, 2026
