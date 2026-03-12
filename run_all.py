#!/usr/bin/env python3
"""
Complete Face Recognition Attendance System Integration
Connects Python face detection with Web Dashboard
"""

import subprocess
import os
import sys
import time
import platform
from pathlib import Path

# Get the project root (script lives in workspace root)
PROJECT_ROOT = Path(__file__).parent
SERVER_DIR = PROJECT_ROOT / "server"
CLIENT_DIR = PROJECT_ROOT / "client"
FACE_RECOGNITION_DIR = PROJECT_ROOT / "face_recognition"

class SmartAttendanceSystem:
    def __init__(self):
        self.system = platform.system()
        self.processes = []
        
    def log(self, message, level="INFO"):
        """Log messages with formatting"""
        symbols = {"INFO": "ℹ️", "SUCCESS": "✅", "ERROR": "❌", "WARNING": "⚠️"}
        print(f"{symbols.get(level, '•')} {message}")
    
    def start_backend_server(self):
        """Start Node.js backend server"""
        self.log("Starting Backend Server...", "INFO")
        
        try:
            if self.system == "Windows":
                # Windows: Use node command directly
                cmd = [
                    "cmd.exe", "/c",
                    "cd /d " + str(SERVER_DIR) + " && node server.js"
                ]
            else:
                cmd = ["node", str(SERVER_DIR / "server.js")]
            
            process = subprocess.Popen(cmd, cwd=str(SERVER_DIR))
            self.processes.append(("Backend Server", process))
            self.log("Backend Server started on http://localhost:5000", "SUCCESS")
            return True
        except Exception as e:
            self.log(f"Failed to start backend: {e}", "ERROR")
            return False
    
    def start_frontend(self):
        """Start React frontend"""
        self.log("Starting Frontend...", "INFO")
        time.sleep(3)  # Wait for backend to be ready
        
        try:
            if self.system == "Windows":
                # Windows: Use npm command directly
                cmd = ["cmd.exe", "/c", "cd /d " + str(CLIENT_DIR) + " && npm start"]
            else:
                cmd = ["npm", "start"]
            
            process = subprocess.Popen(cmd, cwd=str(CLIENT_DIR))
            self.processes.append(("Frontend", process))
            self.log("Frontend started on http://localhost:3000", "SUCCESS")
            return True
        except Exception as e:
            self.log(f"Failed to start frontend: {e}", "ERROR")
            return False
    
    def start_face_detection(self):
        """Start Python face recognition and detection"""
        self.log("Starting Face Recognition System...", "INFO")
        time.sleep(2)  # Wait for server to be ready
        
        try:
            if self.system == "Windows":
                cmd = ["cmd.exe", "/c", "cd /d " + str(FACE_RECOGNITION_DIR) + " && python detect.py"]
            else:
                cmd = ["python3", str(FACE_RECOGNITION_DIR / "detect.py")]
            
            process = subprocess.Popen(cmd, cwd=str(FACE_RECOGNITION_DIR))
            self.processes.append(("Face Detection", process))
            self.log("Face Recognition System started", "SUCCESS")
            return True
        except Exception as e:
            self.log(f"Failed to start face detection: {e}", "ERROR")
            return False
    
    def display_startup_info(self):
        """Display startup information"""
        print("\n" + "="*60)
        print("🎓 SMART ATTENDANCE SYSTEM - ALL SYSTEMS ONLINE")
        print("="*60)
        print("📊 Web Dashboard: http://localhost:3000")
        print("🔧 Backend API: http://localhost:5000")
        print("📸 Face Recognition: ACTIVE")
        print("\n📁 Attendance Records: CSV file updated in real-time")
        print("🔄 Data Flow: Face Detection → CSV → Backend → Dashboard")
        print("="*60 + "\n")
    
    def run_all(self):
        """Start all services"""
        try:
            self.log("Initializing Smart Attendance System...", "INFO")
            
            # Start backend first
            if not self.start_backend_server():
                raise Exception("Backend failed to start")
            
            time.sleep(5)  # Wait for backend to stabilize
            
            # Start frontend
            if not self.start_frontend():
                raise Exception("Frontend failed to start")
            
            time.sleep(3)  # Wait for frontend to stabilize
            
            # Start face detection
            if not self.start_face_detection():
                raise Exception("Face detection failed to start")
            
            self.display_startup_info()
            self.log("All systems running! Press Ctrl+C to stop", "SUCCESS")
            
            # Keep running
            while True:
                time.sleep(1)
        
        except KeyboardInterrupt:
            self.log("Shutdown signal received...", "WARNING")
            self.stop_all()
        except Exception as e:
            self.log(f"System error: {e}", "ERROR")
            self.stop_all()
    
    def stop_all(self):
        """Stop all running processes"""
        self.log("Stopping all services...", "INFO")
        
        for name, process in self.processes:
            try:
                process.terminate()
                process.wait(timeout=5)
                self.log(f"Stopped {name}", "SUCCESS")
            except Exception as e:
                process.kill()
                self.log(f"Force killed {name}", "WARNING")
        
        self.log("All services stopped", "SUCCESS")

if __name__ == "__main__":
    system = SmartAttendanceSystem()
    system.run_all()
