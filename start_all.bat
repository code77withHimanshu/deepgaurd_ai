@echo off
REM DeepGuard - Start All Services (Windows)
REM This script starts Backend, Frontend, and Jupyter Notebooks

echo ========================================
echo  DeepGuard - Starting All Services
echo ========================================
echo.

REM Check if setup has been run
if not exist "backend\app\data\raw_audio" (
    echo Running initial setup...
    cd backend
    python setup_project.py
    cd ..
    echo.
)

echo Starting services...
echo.

REM Start Backend
echo [1/3] Starting Backend API on http://localhost:8000
start "DeepGuard Backend" cmd /k "cd backend && python run_server.py"
timeout /t 3 /nobreak >nul

REM Start Frontend
echo [2/3] Starting Frontend on http://localhost:3000
start "DeepGuard Frontend" cmd /k "cd frontend && python -m http.server 3000"
timeout /t 2 /nobreak >nul

REM Start Jupyter
echo [3/3] Starting Jupyter Notebooks
start "DeepGuard Notebooks" cmd /k "cd notebooks && jupyter notebook"
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo  All Services Started!
echo ========================================
echo.
echo  Backend:   http://localhost:8000
echo  Frontend:  http://localhost:3000
echo  Jupyter:   (opens in browser)
echo.
echo  API Docs:  http://localhost:8000/docs
echo.
echo  Press Ctrl+C in each window to stop
echo ========================================
echo.
pause
