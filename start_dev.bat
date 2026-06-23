@echo off
cd /d "%~dp0"
echo Starting backend API...
start "Job Hunt API" python backend\app.py
cd frontend
echo Starting frontend dev server...
start "Job Hunt Frontend" npx vite
echo.
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
pause
