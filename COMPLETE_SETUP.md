# 🎓 Smart Attendance System - Complete Integration

A full-stack face recognition attendance system with Python backend, Node.js API server, and React dashboard.

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   SMART ATTENDANCE SYSTEM                    │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  📸 Face Recognition (Python)                               │
│     ↓                                                         │
│     Detects faces → Matches embeddings → Logs to CSV       │
│                                                               │
│  📊 Attendance CSV                                           │
│     ↑                                                         │
│     Updated by Python detection                             │
│                                                               │
│  🔧 Backend Server (Node.js)                                │
│     ↓                                                         │
│     Reads CSV → Sends JSON via API                         │
│                                                               │
│  💻 Frontend Dashboard (React)                              │
│     ↓                                                         │
│     Displays attendance records in real-time               │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
SmartAttendanceSystem/
├── face_recognition/          # Python Face Detection System
│   ├── main.py               # Registration
│   ├── detect.py             # Real-time Detection
│   ├── face_utils.py         # Face utilities
│   ├── attendance_utils.py   # CSV utilities
│   ├── attendance.csv        # Attendance records (auto-updated)
│   ├── embeddings/           # Face embeddings storage
│   └── known_faces/          # Registered faces
│
├── server/                    # Node.js Backend
│   ├── server.js             # Express API server
│   ├── package.json          # Dependencies
│   └── .env                  # MongoDB config
│
├── client/                    # React Frontend
│   ├── src/
│   │   ├── App.js           # Main component
│   │   ├── App.css          # Styling
│   │   └── index.js
│   └── package.json
│
├── start_all.bat             # Quick start script (Windows)
├── run_all.py                # Python launcher (All OS)
└── README.md                 # This file
```

## 🚀 Quick Start

### Option 1: Windows (Easiest)
Simply double-click the batch file:
```
start_all.bat
```

This will open 3 windows:
1. Backend Server (Port 5000)
2. React Frontend (Port 3000)
3. Face Recognition (Camera)

### Option 2: Manual Start (All OS)

**Terminal 1 - Backend:**
```bash
cd server
node server.js
```

**Terminal 2 - Frontend:**
```bash
cd client
npm start
```

**Terminal 3 - Face Recognition:**
```bash
cd face_recognition
python detect.py
```

### Option 3: Python Launcher
```bash
python run_all.py
```

## 📊 Usage

1. **Register Faces** (One-time setup):
   ```bash
   cd face_recognition
   python register.py
   ```
   - Shows camera feed
   - Press 'r' to register a face
   - Press 'q' to quit

2. **Start Detection**:
   - Use `start_all.bat` or start services manually
   - Face recognition runs in background

3. **View Dashboard**:
   - Open browser: http://localhost:3000
   - Displays all attendance records
   - Updates in real-time as faces are detected

## 🔌 API Endpoints

**Backend Server** (http://localhost:5000)

- `GET /api/attendance` - Get all attendance records
- `POST /api/attendance` - Add attendance record
- `GET /api/health` - Health check

### Example API Call:
```bash
curl http://localhost:5000/api/attendance
```

Response:
```json
[
  {
    "name": "vasanthi",
    "timestamp": "2026-01-28T11:54:12.000Z",
    "status": "present"
  }
]
```

## 📋 CSV Format

`attendance.csv`:
```
Name,Date,Time
vasanthi,2026-01-28,11:54:12
hima,2026-01-28,11:49:15
pranay,2025-05-23,19:30:15
```

## 🔧 Configuration

### Backend (.env)
```
MONGO_URI=mongodb+srv://vasanthichekuri_db_user:Chekuri@2705@cluster0.rsxzgrv.mongodb.net/attendance
PORT=5000
```

### Face Recognition (detect.py)
```python
MIN_FACE_SIZE = 100          # Minimum face size in pixels
MATCH_THRESHOLD = 0.55       # Face matching confidence
DISPLAY_SCALE = 0.7          # Display scaling factor
```

## 🐛 Troubleshooting

### Backend won't start:
```bash
# Check if port 5000 is available
netstat -ano | findstr :5000

# Or install dependencies:
cd server
npm install
```

### Frontend won't start:
```bash
cd client
npm install
```

### Face detection issues:
```bash
cd face_recognition
python -m pip install deepface opencv-python numpy
```

### CSV not found:
```bash
# Run detection once to create CSV
python detect.py
```

## 📦 Dependencies

### Python
- deepface
- opencv-python
- numpy

### Node.js
- express
- cors
- csv-parser

### React
- react
- react-dom

## 💾 Data Flow

```
Face Detection (Python)
    ↓
    Matches against embeddings
    ↓
    Logs to attendance.csv
    ↓
Backend Server (Node.js)
    ↓
    Reads CSV file
    ↓
    Sends JSON via /api/attendance
    ↓
Frontend Dashboard (React)
    ↓
    Displays in beautiful table
    ↓
Real-time attendance tracking
```

## 🎨 Dashboard Features

- 📊 Real-time attendance display
- 🔄 Auto-refresh every 30 seconds
- 📅 Date and time tracking
- 👤 Name and status display
- 📱 Responsive design
- 🎨 Modern UI with gradient background

## 🔐 Security Notes

- MongoDB credentials in `.env` (not in git)
- Face embeddings stored locally
- CSV file accessible to all components
- Consider implementing:
  - Authentication for API
  - Rate limiting
  - Data encryption

## 📈 Future Enhancements

- [ ] Web-based face registration
- [ ] Absence detection
- [ ] Photo capture and storage
- [ ] Leave management
- [ ] Email notifications
- [ ] Mobile app
- [ ] Analytics dashboard
- [ ] Database integration

## 🤝 Support

If you encounter issues:
1. Check terminal logs
2. Verify all dependencies are installed
3. Ensure ports 3000 and 5000 are free
4. Check camera permissions

## 📄 License

This project is part of the Smart Attendance System.

---

**System Status**: ✅ All Systems Operational

**Last Updated**: January 28, 2026

**Version**: 1.0
