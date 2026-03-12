# 🚀 Live Face Recognition System - Complete Setup Guide

This guide will help you set up and run the Smart Attendance System with **live face registration and recognition**.

---

## 📋 Requirements

Before starting, make sure you have:

- ✅ **Node.js** (v14 or higher) - [Download](https://nodejs.org/)
- ✅ **Python** (v3.8 or higher) - [Download](https://www.python.org/)
- ✅ **Webcam/Camera** connected to your computer
- ✅ **Good Internet Connection** (for downloading packages)

---

## 🎯 Step-by-Step Setup

### **Step 1: Navigate to Project Directory**

```bash
cd C:\Users\vasan\OneDrive\Documents\SmartAttendanceSystem\web-minimal
```

### **Step 2: Install Node.js Dependencies**

```bash
npm install
```

This will install:
- `express` - Web server framework
- `cors` - Cross-origin requests
- `axios` - HTTP client
- `body-parser` - Parse request bodies
- `nodemon` - Auto-reload on changes (dev only)

**Expected output:**
```
added XX packages, and audited XXX packages in XXs
```

### **Step 3: Install Python Dependencies**

```bash
pip install -r face_requirements.txt
```

This will install:
- `flask` - Python web server
- `flask-cors` - Enable cross-origin requests
- `opencv-python` - Computer vision library
- `numpy` - Numerical computing
- `deepface` - Face recognition AI model

**Note:** First installation may take 2-5 minutes due to downloading ML models.

---

## ▶️ Running the Application

You need to run **2 servers** simultaneously. Open 2 separate terminal windows:

### **Terminal 1: Start Node.js Server**

```bash
npm start
```

Expected output:
```
✅ Server running at http://localhost:5000
📸 Make sure Face API is running on http://localhost:5001
```

### **Terminal 2: Start Python Face API**

```bash
python face_api.py
```

Expected output:
```
🚀 Face Recognition API starting on http://localhost:5001
 * Running on http://127.0.0.1:5001
```

### **Step 4: Open in Browser**

Once both servers are running, open:

```
http://localhost:5000
```

You should see the **Smart Attendance System** dashboard! 🎉

---

## 🎥 Using the System

### **Registering a New Person**

1. Click **📝 Registration** tab
2. Enter:
   - Full Name (required)
   - Email (optional)
   - ID/Roll Number (optional)
3. Click **Start Camera**
4. Aim your face at the camera
5. Click **📸 Capture Face** button (repeat 5 times)
   - Good lighting is important
   - Face should be clearly visible
   - Each capture should show a different angle
6. After 5 captures, click **✅ Complete Registration**
7. Person is now registered!

### **Marking Attendance with Face Recognition**

1. Click **🤳 Recognize** tab
2. Click **Start Camera**
3. Enable **Auto-capture & recognize** checkbox
4. System will scan every 2 seconds
5. When registered face is detected:
   - Shows **✅ Recognition Successful!**
   - Displays name and confidence %
   - Attendance is automatically marked
6. Check **Dashboard** to see updated stats

### **Viewing Attendance**

- **📊 Dashboard** - Statistics for today
- **✅ Present List** - Who marked attendance
- **❌ Absentees List** - Who didn't mark attendance
- **📋 All Records** - Complete history

---

## 🔍 Checking Servers are Running

### **Check if Node.js Server is Running:**
```bash
# Open browser and go to:
http://localhost:5000
```
Should load the attendance system homepage.

### **Check if Python API is Running:**
```bash
# Open browser and go to:
http://localhost:5001/api/face/health
```
Should show:
```json
{"status": "ok", "message": "Face API running"}
```

---

## 🛠️ Common Issues & Solutions

### **Issue 1: "Could not access camera"**

**Solution:**
- Check browser has camera permission
  - Chrome: Settings → Privacy → Camera → Allow
  - Firefox: Settings → Privacy → Permissions → Camera → Allow
- Close any other apps using the camera
- Refresh browser (Ctrl+R)

### **Issue 2: "Face API not running"**

**Solution:**
```bash
# Make sure Python API is started in Terminal 2
python face_api.py

# If port 5001 is busy, check with:
netstat -ano | findstr :5001

# Kill the process using port 5001 (Windows):
taskkill /PID <PID> /F
```

### **Issue 3: "No face detected on registration"**

**Solution:**
- Ensure good lighting (sit in front of a window)
- Move slightly further from camera
- Make sure no shadows on face
- Try clicking capture multiple times

### **Issue 4: "Face not being recognized"**

**Solution:**
- Register the person first (go to Registration tab)
- Ensure similar lighting conditions as during registration
- Try moving closer to camera
- Recognition is ~90% accurate, may need multiple tries

### **Issue 5: Python packages not installing**

**Solution:**
```bash
# Update pip first
python -m pip install --upgrade pip

# Then try again
pip install -r face_requirements.txt

# If still fails, install one by one:
pip install flask
pip install flask-cors
pip install opencv-python
pip install numpy
pip install deepface
```

---

## 📊 File Locations

After registration/recognition, files are saved in:

```
face_recognition/embeddings/          ← Face recognition models
├── person1.npy
├── person2.npy
└── ...

attendance.csv                         ← Attendance records (if enabled)
```

---

## 🔧 Customization

### **Change Port Numbers**

Edit `server/server.js`:
```javascript
const PORT = 5000;  // Change to your desired port
```

Edit `face_api.py`:
```python
app.run(debug=True, port=5001)  # Change to your desired port
```

### **Change Recognition Accuracy**

Edit `face_api.py`:
```python
MATCH_THRESHOLD = 0.55  # 0-1 scale
# Lower value = stricter (fewer false positives)
# Higher value = lenient (more matches)
```

---

## 💾 Data Storage

- **Attendance Records** - Stored in Node.js memory (resets when server stops)
- **Registered Faces** - Stored as `.npy` files in embeddings folder
- **Face Database** - Stored in browser localStorage

---

## 🚦 Next Steps

After setup is complete:

1. ✅ Register 3-5 test people
2. ✅ Test face recognition on each person
3. ✅ Check attendance lists and statistics
4. ✅ Delete test records before actual use

---

## 📞 Getting Help

If you encounter issues:

1. **Check server terminals** - Look for error messages
2. **Check browser console** (F12) - Look for JavaScript errors
3. **Verify camera permissions** - Check browser settings
4. **Test camera separately** - Use Windows Camera app
5. **Restart both servers** - Sometimes a fresh start helps

---

## 🎉 You're Ready!

Your **Smart Attendance System** is now set up and running with **live face recognition**!

**Features available:**
- ✅ Live face registration
- ✅ Real-time face recognition  
- ✅ Automatic attendance marking
- ✅ Statistics dashboard
- ✅ Attendance lists
- ✅ Record management

Enjoy your attendance system! 🎓
