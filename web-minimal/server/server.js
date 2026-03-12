const express = require('express');
const cors = require('cors');
const path = require('path');
const axios = require('axios');

const app = express();
const PORT = 5000;
const FACE_API_URL = 'http://localhost:5001';

// Middleware
app.use(cors());
app.use(express.json({ limit: '50mb' }));
app.use(express.urlencoded({ limit: '50mb' }));
app.use(express.static(path.join(__dirname, '../public')));

// Sample data
let attendanceRecords = [
  { id: 1, name: 'John Doe', date: '2026-03-05', time: '08:30' },
  { id: 2, name: 'Jane Smith', date: '2026-03-05', time: '08:45' },
];

// ==================== ATTENDANCE API ====================
app.get('/api/attendance', async (req, res) => {
  try {
    const response = await axios.get(`${FACE_API_URL}/api/face/attendance`);
    // Add IDs to the records if they don't have them
    const dataWithIds = response.data.map((record, index) => ({
      id: index + 1,
      ...record
    }));
    res.json(dataWithIds);
  } catch (error) {
    console.error('Error fetching attendance from face API:', error.message);
    res.json(attendanceRecords);
  }
});

app.post('/api/attendance', (req, res) => {
  const newRecord = {
    id: attendanceRecords.length + 1,
    ...req.body,
    date: new Date().toISOString().split('T')[0],
    time: new Date().toTimeString().split(' ')[0]
  };
  attendanceRecords.push(newRecord);
  res.json(newRecord);
});

app.get('/api/attendance/:id', (req, res) => {
  const record = attendanceRecords.find(r => r.id === parseInt(req.params.id));
  record ? res.json(record) : res.status(404).json({ message: 'Not found' });
});

app.delete('/api/attendance/:id', (req, res) => {
  attendanceRecords = attendanceRecords.filter(r => r.id !== parseInt(req.params.id));
  res.json({ message: 'Deleted' });
});

// ==================== FACE RECOGNITION API PROXY ====================

// Face Registration
app.post('/api/face/register', async (req, res) => {
  try {
    const response = await axios.post(`${FACE_API_URL}/api/face/register`, req.body);
    res.json(response.data);
  } catch (error) {
    console.error('Face API error:', error.message);
    res.status(error.response?.status || 500).json({ 
      error: error.response?.data?.error || 'Face API error' 
    });
  }
});

// Get Registration Progress
app.get('/api/face/register/progress/:name', async (req, res) => {
  try {
    const response = await axios.get(`${FACE_API_URL}/api/face/register/progress/${req.params.name}`);
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: 'Error getting progress' });
  }
});

// Face Recognition
app.post('/api/face/recognize', async (req, res) => {
  try {
    const response = await axios.post(`${FACE_API_URL}/api/face/recognize`, req.body);
    
    // If recognized, also add to local attendance
    if (response.data.success) {
      const newRecord = {
        id: attendanceRecords.length + 1,
        name: response.data.name,
        date: new Date().toISOString().split('T')[0],
        time: new Date().toTimeString().split(' ')[0]
      };
      attendanceRecords.push(newRecord);
    }
    
    res.json(response.data);
  } catch (error) {
    console.error('Face API error:', error.message);
    res.status(error.response?.status || 500).json({ 
      error: error.response?.data?.error || 'Face API error' 
    });
  }
});

// Get Registered Faces
app.get('/api/face/registered', async (req, res) => {
  try {
    const response = await axios.get(`${FACE_API_URL}/api/face/registered`);
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: 'Error getting registered faces' });
  }
});

// Face API Health Check
app.get('/api/face/health', async (req, res) => {
  try {
    await axios.get(`${FACE_API_URL}/api/face/health`);
    res.json({ status: 'ok', message: 'Face API connected' });
  } catch (error) {
    res.json({ status: 'error', message: 'Face API not running' });
  }
});

// Server Health Check
app.get('/api/health', (req, res) => {
  res.json({ status: 'ok', message: 'Server running' });
});

// Serve HTML
app.get('/', (req, res) => {
  res.sendFile(path.join(__dirname, '../public/index.html'));
});

// ==================== CSV EXPORT ====================

// Download attendance as CSV
app.get('/api/attendance/export/csv', async (req, res) => {
  try {
    const response = await axios.get(`${FACE_API_URL}/api/face/attendance`);
    const records = response.data;
    
    // Build CSV content
    let csv = 'Name,Date,Time\n';
    
    for (const record of records) {
      const name = (record.name || '').replace(/,/g, '');
      const date = record.date || '';
      const time = record.time || '';
      csv += `${name},${date},${time}\n`;
    }
    
    // Set headers for file download
    res.setHeader('Content-Type', 'text/csv');
    res.setHeader('Content-Disposition', 'attachment; filename="attendance.csv"');
    res.send(csv);
  } catch (error) {
    console.error('Error exporting CSV:', error.message);
    res.status(500).json({ error: 'Failed to export CSV' });
  }
});

// Get attendance as JSON (for display in app)
app.get('/api/attendance/export/json', async (req, res) => {
  try {
    const response = await axios.get(`${FACE_API_URL}/api/face/attendance`);
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch data' });
  }
});

app.listen(PORT, () => {
  console.log(`✅ Server running at http://localhost:${PORT}`);
  console.log(`📸 Make sure Face API is running on http://localhost:5001`);
  console.log(`📥 Export attendance: http://localhost:${PORT}/api/attendance/export/csv`);
});
