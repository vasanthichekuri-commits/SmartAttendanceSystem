#!/usr/bin/env python
"""Test script to verify face capture is working"""

import cv2
import numpy as np
import base64
import json

print("🧪 Testing Face Capture System...\n")

# Test 1: OpenCV Installation
print("1️⃣ Testing OpenCV...")
try:
    print(f"   ✓ OpenCV Version: {cv2.__version__}")
    print("   ✓ OpenCV installed successfully")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 2: Face Cascade Classifier
print("\n2️⃣ Testing Face Detector...")
try:
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    if face_cascade.empty():
        print("   ❌ Could not load face cascade")
    else:
        print("   ✓ Face detector loaded successfully")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 3: Camera Access
print("\n3️⃣ Testing Camera Access...")
try:
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("   ❌ Could not open camera")
    else:
        ret, frame = cap.read()
        if ret:
            print(f"   ✓ Camera working! Frame size: {frame.shape}")
        else:
            print("   ⚠️ Camera opened but could not read frame")
        cap.release()
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 4: Flask
print("\n4️⃣ Testing Flask...")
try:
    from flask import Flask
    print(f"   ✓ Flask imported successfully")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 5: Face Detection on Sample Frame
print("\n5️⃣ Testing Face Detection...")
try:
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        ret, frame = cap.read()
        if ret:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            print(f"   ✓ Test frame analyzed")
            print(f"   → Faces detected: {len(faces)}")
            if len(faces) > 0:
                print(f"   ✓ Face detection is working!")
            else:
                print(f"   ℹ️ No faces in test frame (this is OK - lighting may be needed)")
        cap.release()
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 6: numpy embedding simulation
print("\n6️⃣ Testing Embedding Extraction...")
try:
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        ret, frame = cap.read()
        if ret:
            faces = face_cascade.detectMultiScale(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), 1.3, 5)
            if len(faces) > 0:
                x, y, w, h = faces[0]
                face_region = frame[y:y+h, x:x+w]
                face_resized = cv2.resize(face_region, (100, 100))
                gray = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)
                embedding = gray.flatten().astype(np.float32)
                embedding = embedding / 255.0
                print(f"   ✓ Embedding extracted! Shape: {embedding.shape}")
                print(f"   ✓ Embedding extraction is working!")
            else:
                print(f"   ℹ️ Could not extract embedding (no face detected in frame)")
        cap.release()
except Exception as e:
    print(f"   ❌ Error: {e}")

print("\n" + "="*50)
print("✅ All tests completed!")
print("="*50)
print("\nIf you see green checkmarks above, the system is ready!")
print("\nTo start the system, run in separate terminals:")
print("  Terminal 1: npm start")
print("  Terminal 2: python face_api.py")
print("\nThen open: http://localhost:5000")
