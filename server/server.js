const express = require('express');
const cors = require('cors');
const fs = require('fs');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Correct path to attendance.csv
const csvPath = path.join(__dirname, '../face_recognition/attendance.csv');

console.log('📁 CSV Path:', csvPath);
console.log('✓ File exists:', fs.existsSync(csvPath));

// Simple CSV parser
function parseCSV(content) {
    const lines = content.trim().split('\n');
    const headers = lines[0].split(',');
    const results = [];
    
    for (let i = 1; i < lines.length; i++) {
        const values = lines[i].split(',');
        const obj = {};
        headers.forEach((header, index) => {
            obj[header.trim()] = values[index] ? values[index].trim() : '';
        });
        results.push(obj);
    }
    
    return results;
}

// API endpoint to fetch attendance data from CSV
app.get('/api/attendance', (req, res) => {
    try {
        console.log('📥 Fetching attendance data...');
        
        // Read CSV file
        const fileContent = fs.readFileSync(csvPath, 'utf8');
        const rows = parseCSV(fileContent);
        
        const results = rows.map(row => {
            let timestamp;
            
            if (row.Date) {
                if (row.Date.includes(' ')) {
                    // Already has time like "2025-05-23 19:29:36"
                    timestamp = new Date(row.Date);
                } else if (row.Time) {
                    // Separate Date and Time columns
                    timestamp = new Date(`${row.Date} ${row.Time}`);
                } else {
                    // Only date
                    timestamp = new Date(row.Date);
                }
            } else {
                timestamp = new Date();
            }
            
            return {
                name: row.Name || 'Unknown',
                timestamp: timestamp.toISOString(),
                status: 'present'
            };
        });
        
        console.log('✓ Loaded ' + results.length + ' attendance records');
        
        // Sort by timestamp descending
        results.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
        
        res.setHeader('Content-Type', 'application/json');
        res.send(JSON.stringify(results));
        console.log('✓ Response sent');
    } catch (err) {
        console.error('❌ Error:', err);
        res.status(500).json({ error: 'Failed to fetch attendance records', details: err.message });
    }
});

// API endpoint to add attendance record
app.post('/api/attendance', (req, res) => {
    try {
        const { name } = req.body;
        if (!name) {
            return res.status(400).json({ error: 'Name is required' });
        }
        
        const date = new Date();
        const dateStr = date.toISOString().split('T')[0];
        const timeStr = date.toTimeString().split(' ')[0];
        
        const newRecord = `${name},${dateStr},${timeStr}\n`;
        fs.appendFileSync(csvPath, newRecord);
        
        console.log('✓ Added attendance record:', name);
        
        res.json({ 
            success: true, 
            data: { name, timestamp: date, status: 'present' } 
        });
    } catch (err) {
        console.error('❌ Error adding attendance:', err);
        res.status(500).json({ error: 'Failed to add attendance record', details: err.message });
    }
});

// Health check endpoint
app.get('/api/health', (req, res) => {
    res.json({ status: 'Server is running', csvExists: fs.existsSync(csvPath) });
});

// Get list of registered faces
app.get('/api/registered-faces', (req, res) => {
    try {
        const embeddingsDir = path.join(__dirname, '../face_recognition/embeddings');
        if (!fs.existsSync(embeddingsDir)) {
            return res.json({ faces: [] });
        }
        
        const files = fs.readdirSync(embeddingsDir);
        const faces = files
            .filter(f => f.endsWith('.npy'))
            .map(f => f.replace('.npy', ''));
        
        res.json({ faces });
    } catch (err) {
        res.status(500).json({ error: 'Failed to fetch registered faces' });
    }
});

// Serve frontend files
app.use(express.static('public'));

// Start server
app.listen(PORT, () => {
    console.log(`✅ Server running at http://localhost:${PORT}`);
    console.log(`📊 API: http://localhost:${PORT}/api/attendance`);
    console.log(`❤️  Health check: http://localhost:${PORT}/api/health`);
});
