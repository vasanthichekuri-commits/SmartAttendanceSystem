from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
import os
import json
from datetime import datetime
import base64

# Simplified face recognition without external dependencies
print("Initializing Face API...")

# Paths
EMBEDDINGS_DIR = 'embeddings'
ATTENDANCE_FILE = 'attendance.csv'

os.makedirs(EMBEDDINGS_DIR, exist_ok=True)

app = Flask(__name__)
CORS(app)

# Load face detector once
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Temporary storage for registration frames
registration_frames = {}

print("Face API Ready!")

# ==================== HELPERS ====================

def detect_face(frame):
    """Detect face in frame using OpenCV with improved parameters"""
    try:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # Use multiple scales and parameters for better detection
        faces = face_cascade.detectMultiScale(
            gray, 
            scaleFactor=1.1,  # Smaller scale factor for more detection
            minNeighbors=3,   # Fewer neighbors for more sensitivity
            minSize=(30, 30)  # Minimum face size
        )
        if len(faces) > 0:
            # Return the largest face
            largest_face = max(faces, key=lambda f: f[2] * f[3])
            return largest_face
        return None
    except Exception as e:
        print(f"Error detecting face: {e}")
        return None

def extract_embedding(frame):
    """Extract face features using improved method"""
    try:
        face_rect = detect_face(frame)
        if face_rect is None:
            return None

        x, y, w, h = face_rect
        face_region = frame[y:y+h, x:x+w]

        # Resize to fixed size
        face_resized = cv2.resize(face_region, (100, 100))

        # Convert to grayscale
        gray = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)

        # Apply histogram equalization for better contrast
        gray = cv2.equalizeHist(gray)

        # Extract multiple features for better recognition

        # 1. Raw pixel features (normalized)
        pixels = gray.flatten().astype(np.float32) / 255.0

        # 2. Edge features using Canny
        edges = cv2.Canny(gray, 100, 200)
        edge_features = edges.flatten().astype(np.float32) / 255.0

        # 3. Histogram features (color histogram of face region)
        hist_b = cv2.calcHist([face_resized], [0], None, [32], [0, 256]).flatten()
        hist_g = cv2.calcHist([face_resized], [1], None, [32], [0, 256]).flatten()
        hist_r = cv2.calcHist([face_resized], [2], None, [32], [0, 256]).flatten()
        hist_features = np.concatenate([hist_b, hist_g, hist_r]).astype(np.float32)
        hist_features = hist_features / np.sum(hist_features)  # Normalize

        # Combine all features
        combined_features = np.concatenate([pixels, edge_features, hist_features])

        return combined_features

    except Exception as e:
        print(f"Error extracting embedding: {e}")
        return None

def match_face(embedding, known_faces):
    """Match embedding against known faces using cosine similarity"""
    if not known_faces or embedding is None:
        return None

    try:
        best_match = None
        best_similarity = 0

        for name, known_embedding in known_faces.items():
            # Cosine similarity (better for high-dimensional features)
            dot_product = np.dot(embedding, known_embedding)
            norm_a = np.linalg.norm(embedding)
            norm_b = np.linalg.norm(known_embedding)

            if norm_a == 0 or norm_b == 0:
                similarity = 0
            else:
                similarity = dot_product / (norm_a * norm_b)

            if similarity > best_similarity:
                best_similarity = similarity
                best_match = name

        # Threshold: cosine similarity should be high for a match
        if best_similarity > 0.7:  # Adjusted threshold for cosine similarity
            confidence = int(best_similarity * 100)
            return {'name': best_match, 'similarity': best_similarity, 'confidence': confidence}

        return None

    except Exception as e:
        print(f"Error matching face: {e}")
        return None
    except Exception as e:
        print(f"Error matching face: {e}")
        return None

def load_known_embeddings():
    """Load all registered face embeddings"""
    known_faces = {}
    try:
        if os.path.exists(EMBEDDINGS_DIR):
            for filename in os.listdir(EMBEDDINGS_DIR):
                if filename.endswith('.npy'):
                    name = filename[:-4]
                    embedding_path = os.path.join(EMBEDDINGS_DIR, filename)
                    embedding = np.load(embedding_path)
                    known_faces[name] = embedding
    except Exception as e:
        print(f"Error loading embeddings: {e}")
    
    return known_faces
def log_attendance(name):
    """Log attendance to CSV"""
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    
    try:
        file_exists = os.path.exists(ATTENDANCE_FILE)
        with open(ATTENDANCE_FILE, "a") as f:
            if not file_exists:
                f.write("Name,Date,Time\n")
            f.write(f"{name},{date_str},{time_str}\n")
        print(f"✓ Attendance logged for {name}")
    except Exception as e:
        print(f"Error logging attendance: {e}")

# ==================== API ENDPOINTS ====================

@app.route('/api/face/register', methods=['POST'])
def register_face():
    """Register a new face"""
    data = request.json
    name = data.get('name', '').strip()
    frame_data = data.get('frame')  # Base64 encoded image
    
    if not name:
        return jsonify({'error': 'Name required'}), 400
    
    if not frame_data:
        return jsonify({'error': 'Frame required'}), 400
    
    try:
        # Decode frame
        frame_bytes = base64.b64decode(frame_data.split(',')[1])
        nparr = np.frombuffer(frame_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Extract face embedding
        embedding = extract_embedding(frame)
        
        if embedding is None:
            return jsonify({'error': 'No face detected. Try again.'}), 400
        
        # Count captures for this person
        if name not in registration_frames:
            registration_frames[name] = []
        
        registration_frames[name].append(embedding)
        
        # If we have 3 captures, save (reduced from 5 for easier testing)
        if len(registration_frames[name]) >= 3:
            # Average the embeddings
            avg_embedding = np.mean(registration_frames[name], axis=0)
            
            # Save embedding
            embedding_path = os.path.join(EMBEDDINGS_DIR, f"{name}.npy")
            os.makedirs(EMBEDDINGS_DIR, exist_ok=True)
            np.save(embedding_path, avg_embedding)
            
            del registration_frames[name]
            
            return jsonify({
                'success': True,
                'message': f'{name} registered successfully!',
                'captures': 3
            }), 200
        
        return jsonify({
            'success': True,
            'message': f'Face captured ({len(registration_frames[name])}/3)',
            'captures': len(registration_frames[name])
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/face/register/progress/<name>', methods=['GET'])
def get_registration_progress(name):
    """Get registration progress for a person"""
    count = len(registration_frames.get(name, []))
    return jsonify({'captures': count, 'needed': 3}), 200

# ==================== RECOGNITION ====================
@app.route('/api/face/recognize', methods=['POST'])
def recognize_face():
    """Recognize a face and mark attendance"""
    data = request.json
    frame_data = data.get('frame')
    
    if not frame_data:
        return jsonify({'error': 'Frame required'}), 400
    
    try:
        # Decode frame
        frame_bytes = base64.b64decode(frame_data.split(',')[1])
        nparr = np.frombuffer(frame_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if frame is None:
            return jsonify({'error': 'Invalid frame'}), 400
        
        # Load known faces
        known_faces = load_known_embeddings()
        if not known_faces:
            return jsonify({'error': 'No registered faces'}), 400
        
        # Extract embedding
        embedding = extract_embedding(frame)
        if embedding is None:
            return jsonify({'success': False, 'message': 'No face detected in frame'}), 200
        
        # Match face
        match = match_face(embedding, known_faces)
        
        if match:
            name = match['name']
            confidence = match['confidence']
            
            # Log attendance
            log_attendance(name)
            
            return jsonify({
                'success': True,
                'name': name,
                'confidence': confidence,
                'message': f'{name} recognized! ({confidence}% confidence)'
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Scanning... face not recognized'
            }), 200
            
    except Exception as e:
        print(f"Recognition error: {e}")
        return jsonify({'error': str(e)}), 500

# ==================== ATTENDANCE LOGGING ====================
def log_attendance(name):
    """Log attendance to CSV"""
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    
    attendance_file = 'attendance.csv'
    
    try:
        file_exists = os.path.exists(attendance_file)
        with open(attendance_file, "a") as f:
            if not file_exists:
                f.write("Name,Date,Time\n")
            f.write(f"{name},{date_str},{time_str}\n")
    except Exception as e:
        print(f"Error logging attendance: {e}")

@app.route('/api/face/attendance', methods=['GET'])
def get_attendance():
    """Get all attendance records"""
    try:
        records = []
        if os.path.exists('attendance.csv'):
            with open('attendance.csv', 'r') as f:
                lines = f.readlines()[1:]  # Skip header
                for line in lines:
                    if line.strip():
                        parts = line.strip().split(',')
                        if len(parts) >= 3:
                            records.append({
                                'name': parts[0],
                                'date': parts[1],
                                'time': parts[2]
                            })
        return jsonify(records), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== REGISTERED FACES ====================
@app.route('/api/face/registered', methods=['GET'])
def get_registered_faces():
    """Get list of registered faces"""
    try:
        if not os.path.exists(EMBEDDINGS_DIR):
            return jsonify([]), 200
        
        faces = []
        for file in os.listdir(EMBEDDINGS_DIR):
            if file.endswith('.npy'):
                name = file[:-4]
                faces.append({'name': name})
        
        return jsonify(faces), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== HEALTH CHECK ====================
@app.route('/api/face/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'message': 'Face API running'}), 200

if __name__ == '__main__':
    print("Face Recognition API starting on http://localhost:5001")
    app.run(debug=True, port=5001, use_reloader=False)
