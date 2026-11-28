@echo off
setlocal
cd /d "%~dp0"
title UniEra - starting

echo.
echo   UniEra - starting everything
echo   ----------------------------
echo.

where python >nul 2>&1
if errorlevel 1 (
  echo   Python was not found on PATH.
  echo   Install Python 3, or open a terminal where "python" works and run this again.
  pause
  exit /b 1
)

where node >nul 2>&1
if errorlevel 1 (
  echo   Node.js was not found on PATH.
  echo   Install Node, or open a terminal where "node" works and run this again.
  pause
  exit /b 1
)

echo   [1/5] Backend dependencies...
pushd uniera-backend
pip install -q -r requirements.txt
popd

echo   [2/5] Checking database and setup...
python preflight.py
if errorlevel 1 (
  echo.
  echo   Setup is not ready - see the list above. Nothing has been started.
  echo   The most common cause is MySQL not running in XAMPP.
  pause
  exit /b 1
)

echo   [3/5] Starting the backend on port 5000...
pushd uniera-backend
start "UniEra backend (leave this open)" cmd /k python app.py
popd

echo   [4/5] Starting the frontend on port 5173...
pushd uniera-frontend
if not exist node_modules (
  echo        installing frontend packages, this takes a minute the first time...
  call npm install
)
start "UniEra frontend (leave this open)" cmd /k npm run dev
popd

echo   [5/5] Waiting for the servers, then opening both demo windows...
timeout /t 12 /nobreak >nul

start "" http://localhost:5173/portal
timeout /t 2 /nobreak >nul
start "" http://localhost:5173/admin

echo.
echo   Done. Two browser windows should be open:
echo     left  - student portal   http://localhost:5173/portal
echo     right - counsellor desk  http://localhost:5173/admin
echo.
echo   Put them side by side. Check BOTH show a green "Live" dot at the top right.
echo.
echo   Leave the two server windows open for the whole demo.
echo   To stop everything afterwards, just close them.
echo.
pause
