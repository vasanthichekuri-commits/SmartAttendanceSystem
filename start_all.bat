@echo off
REM Smart Attendance System - Start All Services
REM This script starts Backend, Frontend, and Face Recognition together

echo.
echo ========================================
echo  SMART ATTENDANCE SYSTEM
echo  Starting all services...
echo ========================================
echo.

REM Set Node.js to PATH
set PATH=%PATH%;C:\Program Files\nodejs

REM Get directory paths
cd /d "%~dp0"
set SCRIPT_DIR=%CD%

REM Start Backend in new window
echo [1] Starting Backend Server...
start "Smart Attendance - Backend" cmd /k "cd /d "%SCRIPT_DIR%\server" && node server.js"
timeout /t 5 /nobreak

REM Start Frontend in new window
echo [2] Starting Frontend (React)...
start "Smart Attendance - Frontend" cmd /k "cd /d "%SCRIPT_DIR%\client" && npm start"
timeout /t 5 /nobreak

REM Start Face Recognition in new window
echo [3] Starting Face Recognition...
start "Smart Attendance - Face Detection" cmd /k "cd /d "%SCRIPT_DIR%\face_recognition" && python detect.py"

echo.
echo ========================================
echo  ALL SYSTEMS RUNNING!
echo ========================================
echo.
echo 📊 Web Dashboard: http://localhost:3000
echo 🔧 Backend API: http://localhost:5000
echo 📸 Face Recognition: ACTIVE
echo.
echo Press any key to exit...
pause
