const API_URL = 'http://localhost:5000/api';

// Video streams
let registerStream = null;
let recognizeStream = null;

// Registration variables
let registrationName = '';
let registrationCaptures = 0;
let registrationInterval = null; // Add this for automatic capture

// Recognition variables
let recognitionInterval = null;

// DOM Elements
const navBtns = document.querySelectorAll('.nav-btn');
const viewSections = document.querySelectorAll('.view-section');

// Register view elements
const registerVideo = document.getElementById('registerVideo');
const registerCanvas = document.getElementById('registerCanvas');
const regName = document.getElementById('regName');
const startRegisterBtn = document.getElementById('startRegisterBtn');
const stopRegisterBtn = document.getElementById('stopRegisterBtn');
const captureRegButton = document.getElementById('captureRegButton');
const registerSubmitBtn = document.getElementById('registerSubmitBtn');
const regProgress = document.getElementById('regProgress');
const regProgressBar = document.getElementById('regProgressBar');

// Recognize view elements
const recognizeVideo = document.getElementById('recognizeVideo');
const recognizeCanvas = document.getElementById('recognizeCanvas');
const startRecognizeBtn = document.getElementById('startRecognizeBtn');
const stopRecognizeBtn = document.getElementById('stopRecognizeBtn');
const autoCapture = document.getElementById('autoCapture');
const recognizeStatus = document.getElementById('recognizeStatus');
const recognizeResult = document.getElementById('recognizeResult');

// View Switching
navBtns.forEach(btn => {
  btn.addEventListener('click', () => {
    const viewName = btn.dataset.view;
    switchView(viewName);
  });
});

function switchView(viewName) {
  console.log('Switching to view:', viewName);
  
  // Hide all views
  viewSections.forEach(section => section.classList.remove('active'));
  navBtns.forEach(btn => btn.classList.remove('active'));

  // Show selected view
  const viewDiv = document.getElementById(viewName);
  const navBtn = document.querySelector(`[data-view="${viewName}"]`);
  
  console.log('View div found:', viewDiv !== null);
  console.log('Nav btn found:', navBtn !== null);
  
  viewDiv?.classList.add('active');
  navBtn?.classList.add('active');

  // Stop any active video streams
  stopRegisterStream();
  stopRecognizeStream();

  // Load data for specific views
  if (viewName === 'dashboard') {
    console.log('Loading dashboard');
    updateDashboard();
  } else if (viewName === 'present') {
    console.log('Loading present list');
    loadPresentList();
  } else if (viewName === 'absent') {
    console.log('Loading absent list');
    loadAbsentList();
  } else if (viewName === 'all') {
    console.log('Loading all records');
    loadAllRecords();
  } else if (viewName === 'register') {
    console.log('Loading registered list');
    loadRegisteredList();
  }
}

// ==================== REGISTRATION ====================

startRegisterBtn.addEventListener('click', startRegisterStream);
stopRegisterBtn.addEventListener('click', stopRegisterStream);
registerSubmitBtn.addEventListener('click', completeRegistration);

regName.addEventListener('change', () => {
  registrationName = regName.value.trim();
  if (registrationName && registerVideo.srcObject) {
    startAutoRegistration();
  } else if (registrationName) {
    regProgress.textContent = 'Enter your name and start camera to begin automatic registration';
  }
});

async function startRegisterStream() {
  try {
    registerStream = await navigator.mediaDevices.getUserMedia({
      video: { width: { ideal: 640 }, height: { ideal: 480 } }
    });
    registerVideo.srcObject = registerStream;
    startRegisterBtn.style.display = 'none';
    stopRegisterBtn.style.display = 'inline-block';

    if (registrationName) {
      startAutoRegistration();
    } else {
      regProgress.textContent = 'Enter your name to start automatic registration';
    }
  } catch (error) {
    alert('❌ Could not access camera: ' + error.message);
  }
}

function stopRegisterStream() {
  if (registerStream) {
    registerStream.getTracks().forEach(track => track.stop());
    registerStream = null;
    registerVideo.srcObject = null;
  }
  stopAutoRegistration();
  startRegisterBtn.style.display = 'inline-block';
  stopRegisterBtn.style.display = 'none';
  captureRegButton.style.display = 'none';
  registerSubmitBtn.style.display = 'none';
  regProgress.textContent = 'Camera stopped. Enter name and start camera to begin.';
}

function startAutoRegistration() {
  stopAutoRegistration(); // Clear any existing interval
  registrationCaptures = 0;
  regProgressBar.style.width = '0%';
  regProgress.textContent = '🔍 Detecting face... Keep your face in the camera';

  registrationInterval = setInterval(async () => {
    if (registerVideo.srcObject && registrationName) {
      await captureRegFace();
    }
  }, 1500); // Capture every 1.5 seconds
}

function stopAutoRegistration() {
  if (registrationInterval) {
    clearInterval(registrationInterval);
    registrationInterval = null;
  }
}

async function captureRegFace() {
  if (!registerVideo.srcObject) {
    return; // Don't alert during automatic capture
  }

  // Capture frame
  registerCanvas.width = registerVideo.videoWidth;
  registerCanvas.height = registerVideo.videoHeight;
  const ctx = registerCanvas.getContext('2d');
  ctx.drawImage(registerVideo, 0, 0);
  const frameData = registerCanvas.toDataURL('image/jpeg');

  try {
    const response = await fetch(`${API_URL}/face/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name: registrationName,
        frame: frameData
      })
    });

    const data = await response.json();

    if (data.success) {
      registrationCaptures = data.captures;
      const progress = (registrationCaptures / 3) * 100;
      regProgressBar.style.width = progress + '%';

      if (registrationCaptures >= 3) {
        regProgress.textContent = '✅ ' + data.message + ' - Registration complete!';
        stopAutoRegistration();
        registerSubmitBtn.style.display = 'block';
      } else {
        regProgress.textContent = `📸 Captured ${registrationCaptures}/3 faces...`;
      }
    } else {
      // Don't show error during automatic capture, just continue
      console.log('Face capture failed:', data.error);
    }
  } catch (error) {
    console.log('Capture error:', error.message);
  }
}

async function completeRegistration() {
  const email = document.getElementById('regEmail').value.trim();
  const id = document.getElementById('regId').value.trim();

  // Store registered person
  const registered = JSON.parse(localStorage.getItem('registered') || '[]');
  registered.push({
    id: Math.random(),
    name: registrationName,
    email: email || 'N/A',
    id: id || 'N/A',
    date: new Date().toLocaleDateString()
  });
  localStorage.setItem('registered', JSON.stringify(registered));

  // Reset form
  regName.value = '';
  document.getElementById('regEmail').value = '';
  document.getElementById('regId').value = '';
  registrationName = '';
  registrationCaptures = 0;
  regProgressBar.style.width = '0%';
  regProgress.textContent = 'Enter name and start camera to begin';
  registerSubmitBtn.style.display = 'none';

  alert('✅ Registration completed for ' + registrationName);
  loadRegisteredList();
}

// ==================== RECOGNITION ====================

startRecognizeBtn.addEventListener('click', startRecognizeStream);
stopRecognizeBtn.addEventListener('click', stopRecognizeStream);

autoCapture.addEventListener('change', () => {
  if (autoCapture.checked && recognizeVideo.srcObject) {
    startAutoRecognition();
  } else {
    stopAutoRecognition();
  }
});

async function startRecognizeStream() {
  try {
    recognizeStream = await navigator.mediaDevices.getUserMedia({ 
      video: { width: { ideal: 640 }, height: { ideal: 480 } }
    });
    recognizeVideo.srcObject = recognizeStream;
    startRecognizeBtn.style.display = 'none';
    stopRecognizeBtn.style.display = 'inline-block';
    recognizeStatus.textContent = '📷 Camera is running...';

    if (autoCapture.checked) {
      startAutoRecognition();
    }
  } catch (error) {
    alert('❌ Could not access camera: ' + error.message);
  }
}

function stopRecognizeStream() {
  if (recognizeStream) {
    recognizeStream.getTracks().forEach(track => track.stop());
    recognizeStream = null;
    recognizeVideo.srcObject = null;
  }
  stopAutoRecognition();
  startRecognizeBtn.style.display = 'inline-block';
  stopRecognizeBtn.style.display = 'none';
  recognizeStatus.textContent = '📷 Camera is off. Start camera to begin.';
  recognizeResult.style.display = 'none';
}

function startAutoRecognition() {
  stopAutoRecognition();
  recognitionInterval = setInterval(async () => {
    if (recognizeVideo.srcObject && autoCapture.checked) {
      await captureAndRecognize();
    }
  }, 2000); // Every 2 seconds
}

function stopAutoRecognition() {
  if (recognitionInterval) {
    clearInterval(recognitionInterval);
    recognitionInterval = null;
  }
}

async function captureAndRecognize() {
  if (!recognizeVideo.srcObject) return;

  try {
    // Capture frame
    recognizeCanvas.width = recognizeVideo.videoWidth;
    recognizeCanvas.height = recognizeVideo.videoHeight;
    const ctx = recognizeCanvas.getContext('2d');
    ctx.drawImage(recognizeVideo, 0, 0);
    const frameData = recognizeCanvas.toDataURL('image/jpeg');

    const response = await fetch(`${API_URL}/face/recognize`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ frame: frameData })
    });

    const data = await response.json();

    if (data.success) {
      recognizeStatus.textContent = '✅ Recognition Successful!';
      recognizeResult.style.display = 'block';
      document.getElementById('resultName').textContent = `👤 ${data.name}`;
      document.getElementById('resultConfidence').textContent = `Confidence: ${data.confidence}%`;
      
      // Update dashboard
      updateDashboard();
    } else {
      recognizeStatus.textContent = '⏳ scanning...';
      recognizeResult.style.display = 'none';
    }
  } catch (error) {
    recognizeStatus.textContent = '⚠️ Error: ' + error.message;
  }
}

// ==================== ATTENDANCE OPERATIONS ====================

async function getAttendance() {
  try {
    console.log('Fetching attendance from:', `${API_URL}/attendance`);
    const response = await fetch(`${API_URL}/attendance`);
    const data = await response.json();
    console.log('Attendance data received:', data);
    return data;
  } catch (error) {
    console.error('Error fetching attendance:', error);
    return [];
  }
}

async function deleteAttendance(id) {
  try {
    const response = await fetch(`${API_URL}/attendance/${id}`, { method: 'DELETE' });
    if (response.ok) {
      return true;
    }
  } catch (error) {
    console.error('Error deleting attendance:', error);
  }
  return false;
}

// ==================== DASHBOARD ====================

async function updateDashboard() {
  const records = await getAttendance();
  const today = new Date().toISOString().split('T')[0];
  const todayRecords = records.filter(r => r.date === today);
  const registered = JSON.parse(localStorage.getItem('registered') || '[]');

  document.getElementById('presentCount').textContent = todayRecords.length;
  document.getElementById('absentCount').textContent = Math.max(0, registered.length - todayRecords.length);
  document.getElementById('totalCount').textContent = records.length;
}

// ==================== PRESENT LIST ====================

async function loadPresentList() {
  try {
    console.log('Loading present list...');
    const records = await getAttendance();
    console.log('All records:', records);
    
    const today = new Date().toISOString().split('T')[0];
    console.log('Today date:', today);
    
    const presentToday = records.filter(r => r.date === today);
    console.log('Present today:', presentToday);
    
    const listDiv = document.getElementById('presentList');

    if (presentToday.length === 0) {
      listDiv.innerHTML = '<p class="empty">No attendance marked for today</p>';
      return;
    }

    listDiv.innerHTML = presentToday
      .reverse()
      .map(record => `
        <div class="attendance-item present-item">
          <div class="attendance-info">
            <div class="attendance-name">✅ ${record.name}</div>
            <div class="attendance-time">${record.date} at ${record.time}</div>
          </div>
          <button class="delete-btn" onclick="deleteAndRefresh(${record.id})">Delete</button>
        </div>
      `)
      .join('');
    console.log('Present list updated successfully');
  } catch (error) {
    console.error('Error loading present list:', error);
    document.getElementById('presentList').innerHTML = '<p class="empty">Error loading data</p>';
  }
}

// ==================== ABSENT LIST ====================

async function loadAbsentList() {
  const records = await getAttendance();
  const today = new Date().toISOString().split('T')[0];
  const presentToday = records.filter(r => r.date === today).map(r => r.name);
  const registered = JSON.parse(localStorage.getItem('registered') || '[]');
  const absent = registered.filter(person => !presentToday.includes(person.name));
  const listDiv = document.getElementById('absentList');

  if (absent.length === 0) {
    listDiv.innerHTML = '<p class="empty">Everyone is present! 🎉</p>';
    return;
  }

  listDiv.innerHTML = absent
    .map(person => `
      <div class="attendance-item absent-item">
        <div class="attendance-info">
          <div class="attendance-name">❌ ${person.name}</div>
          <div class="attendance-time">ID: ${person.id} | Registered: ${person.date}</div>
        </div>
      </div>
    `)
    .join('');
}

// ==================== ALL RECORDS ====================

async function loadAllRecords() {
  const records = await getAttendance();
  const listDiv = document.getElementById('allList');

  if (records.length === 0) {
    listDiv.innerHTML = '<p class="empty">No attendance records found</p>';
    return;
  }

  listDiv.innerHTML = records
    .reverse()
    .map(record => `
      <div class="attendance-item">
        <div class="attendance-info">
          <div class="attendance-name">✓ ${record.name}</div>
          <div class="attendance-time">${record.date} at ${record.time}</div>
        </div>
        <button class="delete-btn" onclick="deleteAndRefresh(${record.id})">Delete</button>
      </div>
    `)
    .join('');
}

// ==================== REGISTERED LIST ====================

function loadRegisteredList() {
  const registered = JSON.parse(localStorage.getItem('registered') || '[]');
  const listDiv = document.getElementById('registeredList');

  if (registered.length === 0) {
    listDiv.innerHTML = '';
    return;
  }

  listDiv.innerHTML = '<h3>✅ Registered Persons</h3>' +
    registered
      .map(person => `
        <div class="registered-item">
          <div class="registered-item-info">
            <div class="registered-item-name">${person.name}</div>
            <div class="registered-item-meta">ID: ${person.id} | Email: ${person.email} | Date: ${person.date}</div>
          </div>
        </div>
      `)
      .join('');
}

// ==================== HELPER FUNCTIONS ====================

async function deleteAndRefresh(id) {
  if (confirm('Are you sure you want to delete this record?')) {
    await deleteAttendance(id);
    const currentView = document.querySelector('.view-section.active').id;
    switchView(currentView);
  }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
  updateDashboard();
  loadRegisteredList();
  console.log('✅ Attendance System Ready');
});

// Cleanup on page unload
window.addEventListener('beforeunload', () => {
  stopRegisterStream();
  stopRecognizeStream();
});

// ==================== CSV EXPORT FUNCTIONS ====================

async function downloadCSV() {
  try {
    console.log('Downloading CSV...');
    const response = await fetch(`${API_URL}/attendance/export/csv`);
    
    if (!response.ok) {
      alert('Error downloading CSV: ' + response.status);
      return;
    }
    
    const blob = await response.blob();
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'attendance_' + new Date().toISOString().split('T')[0] + '.csv';
    document.body.appendChild(a);
    a.click();
    window.URL.revokeObjectURL(url);
    document.body.removeChild(a);
    
    console.log('CSV downloaded successfully');
  } catch (error) {
    console.error('Error downloading CSV:', error);
    alert('Error downloading CSV: ' + error.message);
  }
}

async function viewAsCSV() {
  try {
    console.log('Fetching CSV content...');
    const response = await fetch(`${API_URL}/attendance/export/csv`);
    const csvContent = await response.text();
    
    // Open in new window
    const newWindow = window.open();
    newWindow.document.write('<pre style="font-family: monospace; white-space: pre-wrap; word-wrap: break-word; padding: 20px;">' + 
                             csvContent.replace(/</g, '&lt;').replace(/>/g, '&gt;') + 
                             '</pre>');
    newWindow.document.title = 'Attendance CSV - ' + new Date().toLocaleDateString();
    
    console.log('CSV opened in new window');
  } catch (error) {
    console.error('Error viewing CSV:', error);
    alert('Error viewing CSV: ' + error.message);
  }
}

// Confirm app.js is loaded
console.log('app.js loaded and executed!');
console.log('API URL:', API_URL);
console.log('Navigation buttons found:', document.querySelectorAll('.nav-btn').length);
console.log('View sections found:', document.querySelectorAll('.view-section').length);
