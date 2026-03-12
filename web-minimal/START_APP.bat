@echo off
echo Starting Smart Attendance System...
echo.

REM Check if Node.js and Python are running
tasklist /FI "IMAGENAME eq node.exe" 2>NUL | find /I /N "node.exe">NUL
if "%ERRORLEVEL%"=="1" (
    echo [1/2] Starting Node.js server...
    start cmd /k "npm start"
    timeout /t 3 /nobreak
) else (
    echo [1/2] Node.js server already running
)

tasklist /FI "IMAGENAME eq python.exe" 2>NUL | find /I /N "python.exe">NUL
if "%ERRORLEVEL%"=="1" (
    echo [2/2] Starting Python Face API...
    start cmd /k "python face_api.py"
    timeout /t 3 /nobreak
) else (
    echo [2/2] Python Face API already running
)

echo.
echo All servers are starting...
echo Opening web interface in 3 seconds...
timeout /t 3 /nobreak

REM Open the web interface
start http://localhost:5000

echo.
echo Smart Attendance System is ready!
echo Open your browser to: http://localhost:5000
echo.
