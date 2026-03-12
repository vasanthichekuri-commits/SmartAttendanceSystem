@echo off
REM Smart Attendance System - Launcher
REM Launches both Node.js and Python servers in background and opens browser

echo.
echo ========================================
echo  SMART ATTENDANCE SYSTEM
echo  Launching Systems...
echo ========================================
echo.

REM Get directory
cd /d "%~dp0"

REM Kill any existing processes on ports 5000 and 5001
echo Checking for existing processes...
taskkill /IM python.exe /F >nul 2>&1
taskkill /IM node.exe /F >nul 2>&1
timeout /t 2 /nobreak

REM Start Python Face API in background
echo [1/2] Starting Face Recognition API...
start "" /B cmd /c "cd server && node server.js"
timeout /t 3 /nobreak

REM Start Node.js server in background (connects to Python API)
echo [2/2] Starting Web Server...
start "" /B cmd /c "python face_recognition\face_api.py"
timeout /t 3 /nobreak

REM Open browser
echo.
echo ========================================
echo  ALL SYSTEMS READY!
echo ========================================
echo.
echo Opening web application...
start "" http://localhost:5000

echo.
echo The app is running at: http://localhost:5000
echo Press any key to close this window...
pause
