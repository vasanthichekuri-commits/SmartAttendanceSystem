.\start_all.bat
# or, if you prefer Python runner
python run_all.py#!/usr/bin/env python3
"""
Photo Capture Service with Face Detection
Provides single photo capture on endpoint
"""

import cv2
import threading
import time
from flask import Flask, jsonify, send_file
from flask_cors import CORS
import os
import sys
import numpy as np
from pathlib import Path
import io
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

# Initialize Flask app first
app = Flask(__name__)
CORS(app)

# ========== FACE RECOGNITION FUNCTIONS ==========
def load_embeddings():
    """Load all embeddings from embeddings directory"""
    embeddings = {}
    embeddings_dir = "embeddings"
    try:
        if os.path.exists(embeddings_dir):
            for file in os.listdir(embeddings_dir):
                if file.endswith(".npy"):
                    name = os.path.splitext(file)[0]
                    try:
                        embeddings[name] = np.load(os.path.join(embeddings_dir, file))
                    except:
                        pass
            print(f"[OK] Loaded {len(embeddings)} face embeddings")
    except Exception as e:
        print(f"[WARN] Could not load embeddings: {e}")
    return embeddings

def get_embedding(face_roi):
    """Extract embedding from face image"""
    try:
        from deepface import DeepFace
        emb = DeepFace.represent(img_path=face_roi, model_name='Facenet', enforce_detection=False)
        if emb and len(emb) > 0:
            return np.array(emb[0]["embedding"])
    except:
        pass
    return None

def match_face(embedding, known_embeddings, threshold=0.6):
    """Match face embedding against known embeddings"""
    if not known_embeddings or embedding is None:
        return "Unknown", 0
    
    best_match = ("Unknown", 1.0)
    
    try:
        for name, known_embedding in known_embeddings.items():
            norm_embedding = embedding / np.linalg.norm(embedding)
            norm_known = known_embedding / np.linalg.norm(known_embedding)
            similarity = np.dot(norm_embedding, norm_known)
            distance = 1 - similarity
            
            if distance < threshold and distance < best_match[1]:
                best_match = (name, 1 - distance)
    except:
        pass
    
    return best_match

# ========== CAMERA CLASS ==========
class SimpleCamera:
    def __init__(self):
        self.cap = None
        self.last_frame = None
        self.lock = threading.Lock()
        self.embeddings = load_embeddings()
        self.running = True
        self.open_camera()
        self.thread = threading.Thread(target=self.update_loop, daemon=True)
        self.thread.start()

    def open_camera(self):
        """Open camera"""
        try:
            # Try DirectShow first on Windows
            if sys.platform.startswith('win') and hasattr(cv2, 'CAP_DSHOW'):
                self.cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            else:
                self.cap = cv2.VideoCapture(0)
            
            if self.cap and self.cap.isOpened():
                self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                self.cap.set(cv2.CAP_PROP_FPS, 30)
                print("[OK] Camera opened")
                return True
        except Exception as e:
            print(f"[WARN] Failed to open camera: {e}")
        
        # Placeholder
        self.last_frame = np.zeros((480, 640, 3), dtype=np.uint8)
        cv2.putText(self.last_frame, 'No Camera', (150, 240), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 2)
        return False

    def update_loop(self):
        """Continuously capture frames"""
        while self.running:
            try:
                if self.cap and self.cap.isOpened():
                    ret, frame = self.cap.read()
                    if ret and frame is not None:
                        frame = cv2.flip(frame, 1)
                        with self.lock:
                            self.last_frame = frame
                    else:
                        time.sleep(0.1)
                else:
                    time.sleep(1)
                    self.open_camera()
            except Exception as e:
                print(f"[WARN] Frame update error: {e}")
                time.sleep(0.5)

    def get_frame(self):
        """Get current frame"""
        with self.lock:
            if self.last_frame is not None:
                return self.last_frame.copy()
        return None

    def close(self):
        """Close camera"""
        self.running = False
        if self.cap:
            self.cap.release()

# Initialize camera
camera = SimpleCamera()

# ========== FLASK ROUTES ==========
@app.route('/capture')
def capture():
    """Capture and return photo"""
    frame = camera.get_frame()
    if frame is not None:
        _, buffer = cv2.imencode('.jpg', frame)
        return send_file(io.BytesIO(buffer.tobytes()), mimetype='image/jpeg')
    return jsonify({"error": "No frame"}), 500

@app.route('/detect')
def detect():
    """Detect faces"""
    frame = camera.get_frame()
    if frame is None:
        return jsonify({"status": "error", "faces_detected": 0, "faces": []})
    
    detected = []
    try:
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(30, 30))
        
        if len(faces) == 0:
            faces = face_cascade.detectMultiScale(gray, 1.05, 4, minSize=(40, 40))
        
        for (x, y, w, h) in faces:
            if w < 20 or h < 20:
                continue
            
            face_roi = frame[y:y+h, x:x+w]
            result = {
                "face_found": True,
                "x": int(x),
                "y": int(y),
                "width": int(w),
                "height": int(h),
                "name": "Unknown",
                "confidence": 0
            }
            
            if camera.embeddings and len(camera.embeddings) > 0:
                try:
                    emb = get_embedding(face_roi)
                    if emb is not None:
                        name, conf = match_face(emb, camera.embeddings, threshold=0.6)
                        result["name"] = name if name else "Unknown"
                        result["confidence"] = float(conf) if conf else 0
                except:
                    pass
            
            detected.append(result)
    except Exception as e:
        print(f"[ERROR] Detection error: {e}")
    
    return jsonify({
        "status": "success",
        "faces_detected": len(detected),
        "faces": detected,
        "timestamp": datetime.now().isoformat()
    })

@app.route('/health')
def health():
    """Health check"""
    return jsonify({"status": "ok"})

@app.route('/')
def index():
    """Info"""
    return jsonify({
        "service": "Photo Capture",
        "endpoints": ["/capture", "/detect", "/health"]
    })

if __name__ == '__main__':
    try:
        print("[INFO] Starting Photo Capture Service on port 5001")
        app.run(host='0.0.0.0', port=5001, debug=False, threaded=True)
    except Exception as e:
        print(f"[ERROR] {e}")
        camera.close()
