@echo off
REM Smart Attendance System - Health Check
REM Verifies all components are installed and accessible

echo.
echo ========================================
echo  SMART ATTENDANCE SYSTEM - HEALTH CHECK
echo ========================================
echo.

REM Check Node.js
echo [Checking] Node.js...
node --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [✓] Node.js installed
    node --version
) else (
    echo [✗] Node.js NOT installed - Visit https://nodejs.org/
)

REM Check npm
echo.
echo [Checking] npm...
npm --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [✓] npm installed
    npm --version
) else (
    echo [✗] npm NOT installed
)

REM Check Python
echo.
echo [Checking] Python...
python --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [✓] Python installed
    python --version
) else (
    echo [✗] Python NOT installed - Visit https://python.org/
)

REM Check server files
echo.
echo [Checking] Server files...
if exist "server\server.js" (
    echo [✓] Backend server.js found
) else (
    echo [✗] Backend server.js NOT found
)

if exist "server\package.json" (
    echo [✓] Backend package.json found
) else (
    echo [✗] Backend package.json NOT found
)

REM Check client files
echo.
echo [Checking] Client files...
if exist "client\package.json" (
    echo [✓] Frontend package.json found
) else (
    echo [✗] Frontend package.json NOT found
)

REM Check face recognition files
echo.
echo [Checking] Face Recognition files...
if exist "face_recognition\detect.py" (
    echo [✓] Face detection script found
) else (
    echo [✗] Face detection script NOT found
)

if exist "face_recognition\requirements.txt" (
    echo [✓] Requirements.txt found
) else (
    echo [✗] Requirements.txt NOT found
)

REM Check ports
echo.
echo [Checking] Port availability...
netstat -ano | findstr :5000 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [!] Port 5000 is in use
) else (
    echo [✓] Port 5000 is available
)

netstat -ano | findstr :3000 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [!] Port 3000 is in use
) else (
    echo [✓] Port 3000 is available
)

REM Check node_modules
echo.
echo [Checking] Dependencies...
if exist "server\node_modules" (
    echo [✓] Backend dependencies installed
) else (
    echo [!] Backend dependencies NOT installed - Run: cd server && npm install
)

if exist "client\node_modules" (
    echo [✓] Frontend dependencies installed
) else (
    echo [!] Frontend dependencies NOT installed - Run: cd client && npm install
)

REM Summary
echo.
echo ========================================
echo  HEALTH CHECK COMPLETE
echo ========================================
echo.
echo Next steps:
echo 1. If Node.js is missing, install from https://nodejs.org/
echo 2. If Python is missing, install from https://python.org/
echo 3. Run: start_all.bat
echo.
pause
