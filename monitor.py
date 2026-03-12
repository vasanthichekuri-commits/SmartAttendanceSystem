#!/usr/bin/env python3
"""
Smart Attendance System - Real-time Monitor
Shows status of all running services
"""

import subprocess
import socket
import time
import sys
import platform
from pathlib import Path

class SystemMonitor:
    def __init__(self):
        self.running = True
        self.os = platform.system()
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if self.os == 'Windows' else 'clear')
    
    def check_port(self, port):
        """Check if port is accessible"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex(('localhost', port))
            sock.close()
            return result == 0
        except:
            return False
    
    def get_csv_info(self):
        """Get attendance CSV info"""
        csv_file = Path("face_recognition/attendance.csv")
        if csv_file.exists():
            size = csv_file.stat().st_size
            lines = len(csv_file.read_text().strip().split('\n'))
            return f"✓ {lines} records ({size} bytes)"
        return "✗ Not found"
    
    def display_status(self):
        """Display system status"""
        print("\n" + "="*60)
        print("🔍 SMART ATTENDANCE SYSTEM - LIVE MONITOR")
        print("="*60 + "\n")
        
        # Backend status
        backend_ok = self.check_port(5000)
        print(f"{'✓' if backend_ok else '✗'} Backend Server (Port 5000): {'Running' if backend_ok else 'Stopped'}")
        
        # Frontend status
        frontend_ok = self.check_port(3000)
        print(f"{'✓' if frontend_ok else '✗'} Frontend (Port 3000): {'Running' if frontend_ok else 'Stopped'}")
        
        # CSV status
        print(f"📄 Attendance CSV: {self.get_csv_info()}")
        
        # System info
        print(f"\n🖥️  System: {self.os}")
        print(f"⏰ Time: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        print("\n" + "="*60)
        print("💻 Dashboard: http://localhost:3000")
        print("🔧 API: http://localhost:5000/api/attendance")
        print("="*60)
        
        if backend_ok and frontend_ok:
            print("\n✅ ALL SYSTEMS OPERATIONAL")
        else:
            print("\n⚠️  Some services not running")
            print("   Start with: start_all.bat (Windows) or run_all.py")
        
        print("\nPress Ctrl+C to exit, refreshing every 5 seconds...")
    
    def run(self):
        """Run continuous monitoring"""
        try:
            while self.running:
                self.display_status()
                time.sleep(5)
        except KeyboardInterrupt:
            print("\n\n👋 Monitor stopped")
            sys.exit(0)

if __name__ == "__main__":
    import os
    monitor = SystemMonitor()
    monitor.run()
