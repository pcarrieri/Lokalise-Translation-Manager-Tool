@echo off

:: === Navigate to project root (bin's parent directory) ===
cd /d %~dp0..

:: === Cleanup function ===
setlocal EnableDelayedExpansion
set "FLASK_PID_FILE=%TEMP%\flask_server.pid"
set "VITE_PID_FILE=%TEMP%\vite_server.pid"

:: === Python version check ===
echo Checking Python version...
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
  echo ❌ Python not found. Install Python >= 3.8 from https://www.python.org/downloads/
  pause
  exit /b
)

:: === Create venv if not exists ===
IF NOT EXIST venv (
  echo ⚙️  Creating virtual environment...
  python -m venv venv
)

:: === Activate venv ===
call venv\Scripts\activate.bat
IF %ERRORLEVEL% NEQ 0 (
  echo ❌ Error during virtualenv activation
  pause
  exit /b
)

echo ✅ Virtual environment activated.

:: === Install main dependencies ===
echo 📦 Installing dependencies...
pip install -r requirements.txt -q

:: ============================================================
:: STEP 1: Run the main translation tool
:: ============================================================
echo.
echo 🚀 Launching Lokalise Translation Manager Tool...
python run.py

:: ============================================================
:: STEP 2: Start web servers AFTER tool execution completes
:: ============================================================
echo.
echo 📊 Starting Web UI to view generated reports...

:: === Kill port 5050 if used ===
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :5050') do taskkill /F /PID %%a >nul 2>&1

:: === Kill port 5173 if used ===
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :5173') do taskkill /F /PID %%a >nul 2>&1

:: === Start Flask backend ===
echo 🚀 Starting Flask backend...
cd webapp\backend
pip install -r requirements.txt -q
start /min cmd /c "python app.py"

:: === Start React frontend ===
echo ⚛️ Starting React frontend...
cd ..\frontend
call npm install --silent
start /min cmd /c "npm run dev"

cd ..\..

:: === Wait for servers to start ===
echo ⏳ Waiting for servers to start...
timeout /t 5 /nobreak >nul

:: === Open browser automatically ===
echo 🌐 Opening browser at http://localhost:5173 ...
start http://localhost:5173

echo.
echo ✅ Web UI is running. Press any key to close servers and exit.
pause >nul

:: === Cleanup ===
:cleanup
if exist !FLASK_PID_FILE! (
  for /f "usebackq" %%p in (!FLASK_PID_FILE!) do taskkill /F /PID %%p >nul 2>&1
  del /f /q !FLASK_PID_FILE! >nul 2>&1
)
if exist !VITE_PID_FILE! (
  for /f "usebackq" %%p in (!VITE_PID_FILE!) do taskkill /F /PID %%p >nul 2>&1
  del /f /q !VITE_PID_FILE! >nul 2>&1
)

:: Kill any remaining processes on the ports
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :5050') do taskkill /F /PID %%a >nul 2>&1
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :5173') do taskkill /F /PID %%a >nul 2>&1
