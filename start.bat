@echo off
echo ========================================================
echo Starting AI Customer Complaint Management System...
echo ========================================================

echo 1. Installing Backend Python Dependencies...
cd /d "%~dp0backend"
pip install -r requirements.txt

echo 2. Installing Frontend Node Dependencies...
cd /d "%~dp0frontend"
if not exist "node_modules\" (
    npm install --legacy-peer-deps
)

echo 3. Seeding Database...
cd /d "%~dp0backend"
python -m app.seed

echo 4. Launching FastAPI Backend Server (Port 8000)...
start "FastAPI Backend" cmd /k "cd /d %~dp0backend && uvicorn app.main:app --reload --port 8000"

echo 5. Launching React Frontend Server (Port 5173)...
start "React Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

echo ========================================================
echo Application is launching!
echo Frontend UI:  http://localhost:5173
echo Backend API:  http://localhost:8000/docs
echo ========================================================
pause
