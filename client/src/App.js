import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
  // Page Navigation
  const [currentPage, setCurrentPage] = useState('home'); // home, choice, register, detect, attendance, absentees
  
  // Attendance & Registration State
  const [attendance, setAttendance] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [registeredFaces, setRegisteredFaces] = useState([]);
  
  // Photo & Detection State
  const [capturedPhoto, setCapturedPhoto] = useState(null);
  const [detectionResult, setDetectionResult] = useState(null);
  const [detecting, setDetecting] = useState(false);
  
  // Registration State
  const [registrationName, setRegistrationName] = useState('');
  const [registrationPhoto, setRegistrationPhoto] = useState(null);
  const [registering, setRegistering] = useState(false);

  // Calculate today's attendance names
  const getTodayAttendance = () => {
    const today = new Date().toLocaleDateString();
    return attendance
      .filter(record => new Date(record.timestamp).toLocaleDateString() === today)
      .map(record => record.name);
  };

  // Calculate absentees
  const getAbsentees = () => {
    const todayAttendance = getTodayAttendance();
    return registeredFaces.filter(face => !todayAttendance.includes(face));
  };

  // Fetch registered faces
  useEffect(() => {
    const fetchFaces = async () => {
      try {
        const response = await fetch('http://localhost:5000/api/registered-faces');
        if (response.ok) {
          const data = await response.json();
          setRegisteredFaces(data.faces || []);
        }
      } catch (err) {
        console.error('Error fetching registered faces:', err);
      }
    };
    
    fetchFaces();
    const interval = setInterval(fetchFaces, 10000);
    return () => clearInterval(interval);
  }, []);

  // Fetch attendance records from backend
  useEffect(() => {
    const fetchAttendance = async () => {
      try {
        setLoading(true);
        const response = await fetch('http://localhost:5000/api/attendance');
        if (!response.ok) {
          throw new Error('Failed to fetch attendance records');
        }
        const data = await response.json();
        setAttendance(data);
        setError(null);
      } catch (err) {
        console.error('Error:', err);
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchAttendance();
    // Refresh every 30 seconds
    const interval = setInterval(fetchAttendance, 30000);
    return () => clearInterval(interval);
  }, []);

  // ========== REGISTRATION HANDLERS ==========
  const handleCaptureRegistration = async () => {
    try {
      setDetecting(true);
      const response = await fetch('http://localhost:5001/capture');
      if (response.ok) {
        const blob = await response.blob();
        const url = URL.createObjectURL(blob);
        setRegistrationPhoto(url);
      }
    } catch (err) {
      alert('Failed to capture photo: ' + err.message);
    } finally {
      setDetecting(false);
    }
  };

  const handleFaceRegister = async () => {
    if (!registrationName.trim()) {
      alert('Please enter a name');
      return;
    }
    if (!registrationPhoto) {
      alert('Please capture a photo first');
      return;
    }
    
    try {
      setRegistering(true);
      // Add to attendance records
      const response = await fetch('http://localhost:5000/api/attendance', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name: registrationName, status: 'Registered' })
      });
      
      if (response.ok) {
        alert(`✓ ${registrationName} registered successfully!`);
        setRegistrationName('');
        setRegistrationPhoto(null);
        // Refresh attendance records
        const updatedResponse = await fetch('http://localhost:5000/api/attendance');
        if (updatedResponse.ok) {
          const data = await updatedResponse.json();
          setAttendance(data);
        }
        setCurrentPage('choice');
      } else {
        alert('Registration failed');
      }
    } catch (err) {
      alert('Error: ' + err.message);
    } finally {
      setRegistering(false);
    }
  };

  // ========== DETECTION HANDLERS ==========
  const handleCapturePhoto = async () => {
    try {
      setDetecting(true);
      const response = await fetch('http://localhost:5001/capture');
      if (response.ok) {
        const blob = await response.blob();
        const url = URL.createObjectURL(blob);
        setCapturedPhoto(url);
        setDetectionResult(null);
      }
    } catch (err) {
      alert('Failed to capture photo: ' + err.message);
    } finally {
      setDetecting(false);
    }
  };

  const handleDetectFace = async () => {
    try {
      setDetecting(true);
      const response = await fetch('http://localhost:5001/detect');
      if (response.ok) {
        const data = await response.json();
        setDetectionResult(data);
        
        // Get the photo
        const photoResponse = await fetch('http://localhost:5001/capture');
        if (photoResponse.ok) {
          const blob = await photoResponse.blob();
          const url = URL.createObjectURL(blob);
          setCapturedPhoto(url);
        }
        
        // If face detected, add to attendance
        if (data.faces_detected > 0 && data.faces[0].name !== 'Unknown') {
          await fetch('http://localhost:5000/api/attendance', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name: data.faces[0].name })
          });
          // Refresh attendance
          setTimeout(() => {
            fetch('http://localhost:5000/api/attendance')
              .then(r => r.json())
              .then(d => setAttendance(d));
          }, 500);
        }
      }
    } catch (err) {
      alert('Face detection failed: ' + err.message);
    } finally {
      setDetecting(false);
    }
  };

  // ========== PAGE COMPONENTS ==========
  const HomePage = () => (
    <div className="home-page">
      <div className="home-container">
        <h1 className="app-title">👤 Face Recognition</h1>
        <h2 className="app-subtitle">Smart Attendance System</h2>
        <p className="app-description">Recognize faces and mark attendance automatically</p>
        <button 
          className="btn btn-start"
          onClick={() => setCurrentPage('choice')}
        >
          Get Started →
        </button>
      </div>
    </div>
  );

  const ChoicePage = () => {
    const todayAttendance = getTodayAttendance();
    const absentees = getAbsentees();
    
    return (
      <div className="choice-page">
        <div className="choice-container">
          <h1>What would you like to do?</h1>
          
          {/* Stats Bar */}
          <div className="stats-bar">
            <div className="stat-box">
              <div className="stat-number">{registeredFaces.length}</div>
              <div className="stat-label">👥 Registered</div>
            </div>
            <div className="stat-box">
              <div className="stat-number">{todayAttendance.length}</div>
              <div className="stat-label">✓ Present Today</div>
            </div>
            <div className="stat-box">
              <div className="stat-number">{absentees.length}</div>
              <div className="stat-label">⏸ Absent Today</div>
            </div>
          </div>
          
          <div className="choice-buttons">
            <div className="choice-card">
              <div className="choice-icon">📝</div>
              <h2>New Registration</h2>
              <p>Register a new face for attendance</p>
              <button 
                className="btn btn-choice"
                onClick={() => {
                  setRegistrationName('');
                  setRegistrationPhoto(null);
                  setCurrentPage('register');
                }}
              >
                Register New →
              </button>
            </div>
            
            <div className="choice-card">
              <div className="choice-icon">✓</div>
              <h2>Mark Attendance</h2>
              <p>Detect face and mark attendance</p>
              <button 
                className="btn btn-choice"
                onClick={() => {
                  setCapturedPhoto(null);
                  setDetectionResult(null);
                  setCurrentPage('detect');
                }}
              >
                Detect Face →
              </button>
            </div>

            <div className="choice-card">
              <div className="choice-icon">📋</div>
              <h2>View Attendance</h2>
              <p>View all attendance records</p>
              <button 
                className="btn btn-choice"
                onClick={() => setCurrentPage('attendance')}
              >
                View Records →
              </button>
            </div>

            <div className="choice-card">
              <div className="choice-icon">⏸</div>
              <h2>Absentees List</h2>
              <p>View who hasn't marked attendance today</p>
              <button 
                className="btn btn-choice"
                onClick={() => setCurrentPage('absentees')}
              >
                View Absentees →
              </button>
            </div>
          </div>

          <button 
            className="btn btn-back"
            onClick={() => setCurrentPage('home')}
          >
            ← Back to Home
          </button>
        </div>
      </div>
    );
  };

  const RegistrationPage = () => (
    <div className="registration-page">
      <div className="reg-container">
        <h1>📝 Face Registration</h1>
        
        <div className="reg-form">
          <label>Enter Your Name:</label>
          <input 
            type="text"
            placeholder="Enter full name"
            value={registrationName}
            onChange={(e) => setRegistrationName(e.target.value)}
            className="input-field"
          />

          <button 
            className="btn btn-capture"
            onClick={handleCaptureRegistration}
            disabled={detecting}
          >
            {detecting ? '📸 Capturing...' : '📸 Capture Face'}
          </button>

          {registrationPhoto && (
            <div className="photo-display">
              <img 
                src={registrationPhoto}
                alt="Registration Photo"
                className="displayed-photo"
              />
              <p className="photo-label">✓ Photo Captured</p>
            </div>
          )}

          {registrationPhoto && (
            <button 
              className="btn btn-register-submit"
              onClick={handleFaceRegister}
              disabled={registering || !registrationName.trim()}
            >
              {registering ? '⏳ Registering...' : '✓ Complete Registration'}
            </button>
          )}

          <button 
            className="btn btn-back"
            onClick={() => setCurrentPage('choice')}
          >
            ← Back
          </button>
        </div>
      </div>
    </div>
  );

  const DetectionPage = () => (
    <div className="detection-page">
      <div className="detect-container">
        <h1>✓ Face Detection & Attendance</h1>
        
        <div className="detect-controls">
          <button 
            className="btn btn-capture"
            onClick={handleCapturePhoto}
            disabled={detecting}
          >
            {detecting ? '📸 Capturing...' : '📸 Capture Photo'}
          </button>

          <button 
            className="btn btn-detect"
            onClick={handleDetectFace}
            disabled={detecting || !capturedPhoto}
          >
            {detecting ? '🔍 Detecting...' : '🔍 Detect Face'}
          </button>
        </div>

        {capturedPhoto && (
          <div className="photo-display">
            <img 
              src={capturedPhoto}
              alt="Captured Photo"
              className="displayed-photo"
            />
          </div>
        )}

        {detectionResult && (
          <div className={`detection-result ${detectionResult.faces_detected > 0 ? 'success' : 'no-face'}`}>
            <h3>Detection Result</h3>
            {detectionResult.faces_detected === 0 ? (
              <p>❌ No faces detected</p>
            ) : (
              <div>
                {detectionResult.faces.map((face, idx) => (
                  <div key={idx} className="face-info">
                    <p>✓ Face {idx + 1} detected</p>
                    <p className={`name ${face.name === 'Unknown' ? 'unknown' : 'recognized'}`}>
                      {face.name === 'Unknown' ? '❓ Unknown Person' : `✓ ${face.name}`}
                    </p>
                    {face.confidence > 0 && (
                      <p>Confidence: {(face.confidence * 100).toFixed(1)}%</p>
                    )}
                  </div>
                ))}
              </div>
            )}
          </div>
        )}

        <button 
          className="btn btn-back"
          onClick={() => setCurrentPage('choice')}
        >
          ← Back
        </button>
      </div>
    </div>
  );

  const AttendancePage = () => (
    <div className="attendance-page">
      <div className="att-container">
        <h1>📋 Attendance Records</h1>

        {loading && <div className="loading">Loading...</div>}
        
        {!loading && (
          <div className="attendance-table">
            {error && <div className="error">{error}</div>}
            {attendance.length === 0 ? (
              <p>No attendance records yet</p>
            ) : (
              <>
                <p className="record-count">Total Records: {attendance.length}</p>
                <table>
                  <thead>
                    <tr>
                      <th>#</th>
                      <th>Name</th>
                      <th>Timestamp</th>
                      <th>Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    {attendance.map((record, index) => (
                      <tr key={index}>
                        <td>{index + 1}</td>
                        <td>{record.name}</td>
                        <td>{new Date(record.timestamp).toLocaleString()}</td>
                        <td><span className="status-present">{record.status || 'Present'}</span></td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </>
            )}
          </div>
        )}

        <button 
          className="btn btn-back"
          onClick={() => setCurrentPage('choice')}
        >
          ← Back
        </button>
      </div>
    </div>
  );

  const AbsenteesPage = () => {
    const absentees = getAbsentees();
    const todayAttendance = getTodayAttendance();

    return (
      <div className="absentees-page">
        <div className="absentees-container">
          <h1>⏸ Absentees List</h1>
          <p className="date-info">Today's Date: {new Date().toLocaleDateString()}</p>

          <div className="summary-stats">
            <div className="summary-box">
              <span>Total Registered:</span>
              <span className="summary-number">{registeredFaces.length}</span>
            </div>
            <div className="summary-box">
              <span>Present:</span>
              <span className="summary-number" style={{color: '#4caf50'}}>{todayAttendance.length}</span>
            </div>
            <div className="summary-box">
              <span>Absent:</span>
              <span className="summary-number" style={{color: '#f44336'}}>{absentees.length}</span>
            </div>
          </div>

          {absentees.length === 0 ? (
            <div className="no-absentees">
              <div className="no-absentees-icon">🎉</div>
              <h3>Everyone is Present!</h3>
              <p>All registered members have marked their attendance today.</p>
            </div>
          ) : (
            <div className="absentees-table">
              <table>
                <thead>
                  <tr>
                    <th>#</th>
                    <th>Name</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  {absentees.map((name, index) => (
                    <tr key={index}>
                      <td>{index + 1}</td>
                      <td className="absent-name">{name}</td>
                      <td><span className="status-absent">⏸ Absent</span></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

          <button 
            className="btn btn-back"
            onClick={() => setCurrentPage('choice')}
          >
            ← Back
          </button>
        </div>
      </div>
    );
  };

  return (
    <div className="App">
      {currentPage === 'home' && <HomePage />}
      {currentPage === 'choice' && <ChoicePage />}
      {currentPage === 'register' && <RegistrationPage />}
      {currentPage === 'detect' && <DetectionPage />}
      {currentPage === 'attendance' && <AttendancePage />}
      {currentPage === 'absentees' && <AbsenteesPage />}
    </div>
  );
}

export default App;
