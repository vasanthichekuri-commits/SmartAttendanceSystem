# 📋 Smart Attendance System - Live Face Recognition

A complete web-based attendance tracking application with **live face registration** and **real-time face recognition**.

## 🎯 Features

✅ **Live Face Registration** - Capture 5 face frames per person  
✅ **Real-Time Face Recognition** - Auto-detect and mark attendance  
✅ **Dashboard** - View statistics (present, absent, total)  
✅ **Attendance Lists** - View present, absent, and all records  
✅ **Modern UI** - Responsive design for all devices  
✅ **Fast & Simple** - Minimal dependencies

---

## 📂 Project Structure

```
web-minimal/
├── server/
│   └── server.js (Node.js Express API)
├── public/
│   ├── index.html (Frontend UI)
│   ├── style.css (Styling)
│   └── app.js (Client logic with video capture)
├── face_api.py (Python Flask Face Recognition API)
├── package.json (Node.js dependencies)
├── face_requirements.txt (Python dependencies)
└── README.md (This file)
```

---

## 🚀 Quick Start

### Step 1: Install Node.js Dependencies

```bash
npm install
```

This installs: Express, CORS, Body-Parser, Axios

### Step 2: Install Python Dependencies

```bash
pip install -r face_requirements.txt
```

This installs: Flask, Flask-CORS, OpenCV, NumPy, DeepFace

### Step 3: Start the Servers

**Terminal 1 - Node.js Server:**
```bash
npm start
```
Runs on `http://localhost:5000`

**Terminal 2 - Python Face API:**
```bash
python face_api.py
```
Runs on `http://localhost:5001`

### Step 4: Open in Browser

Go to: **http://localhost:5000**

---

## 📱 How to Use

### 1️⃣ **Registering a New Person**

1. Click **📝 Registration** in the navigation
2. Enter full name, email, and ID
3. Click **Start Camera**
4. Click **Capture Face** repeatedly (5 times needed)
5. When all 5 frames are captured, click **Complete Registration**
6. The face embedding is saved to the database

### 2️⃣ **Live Recognition**

1. Click **🤳 Recognize** in the navigation
2. Click **Start Camera**
3. Enable **Auto-capture** checkbox (auto-captures every 2 seconds)
4. When a registered face is detected, it's automatically marked present
5. Check the **Dashboard** to see updated statistics

### 3️⃣ **View Attendance**

- **Dashboard** - See today's stats (present/absent count)
- **Present List** - All who marked attendance today
- **Absentees List** - Who didn't mark attendance (auto-calculated)
- **All Records** - Complete attendance history

---

## 🔧 API Endpoints

### Attendance API
```
GET    /api/attendance              - Get all records
POST   /api/attendance              - Add new record
GET    /api/attendance/:id          - Get single record
DELETE /api/attendance/:id          - Delete record
```

### Face Recognition API
```
POST   /api/face/register           - Register face with captured frame
GET    /api/face/register/progress/:name - Get registration progress
POST   /api/face/recognize          - Recognize face and mark attendance
GET    /api/face/registered         - Get list of registered faces
GET    /api/face/health             - Check if Face API is running
```

---

## 🎥 Camera Requirements

- ✅ Webcam/Camera connected to computer
- ✅ Good lighting (face recognition works better with bright lighting)
- ✅ Face fully visible (for registration and recognition)
- ✅ Browser must have camera permissions

---

## ⚙️ Configuration

### Change Port Numbers

**For Node.js Server** - Edit `server/server.js`:
```javascript
const PORT = 5000; // Change this
```

**For Python API** - Edit `face_api.py`:
```python
app.run(debug=True, port=5001) # Change this
```

### Change Face Recognition Sensitivity

Edit `face_api.py`:
```python
MATCH_THRESHOLD = 0.55  # Lower = more strict, Higher = more lenient
```

---

## 📊 Data Storage

- **Attendance Records** - Stored in memory (Node.js server)
- **Registered Persons** - Stored in browser localStorage
- **Face Embeddings** - Saved as `.npy` files in `face_recognition/embeddings/`

> **Note:** Attendance data resets when server restarts. For persistent storage, upgrade to MongoDB/PostgreSQL.

---

## 🛠️ Troubleshooting

### Camera Not Working
```
❌ Error: Could not access camera
```
- Check if browser has camera permission
- Ensure no other app uses the camera
- Refresh browser and try again

### Face API Not Running
```
❌ Error: Face API error
```
- Start Python API: `python face_api.py`
- Check if port 5001 is available
- Check Python dependencies: `pip install -r face_requirements.txt`

### No Face Detected
```
❌ Error: No face detected
```
- Improve lighting conditions
- Move face closer to camera
- Ensure face is fully visible (not covered)

### Face Not Recognizing
- Make sure face is registered (go to Registration first)
- Ensure good lighting during recognition
- Try multiple times (Face recognition isn't always 100% accurate)

---

## 📈 Future Enhancements

- 🗄️ Database integration (MongoDB/PostgreSQL)
- 📊 Advanced reports (PDF export, charts)
- 🔐 User authentication & admin panel
- 📱 Mobile app version
- 🌙 Dark mode
- 📧 Email notifications

---

## 📝 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Support

For issues or questions:
1. Check troubleshooting section above
2. Ensure all ports (5000, 5001) are available
3. Verify camera permissions in browser settings

---

**Built with ❤️ for Smart Attendance Tracking**

