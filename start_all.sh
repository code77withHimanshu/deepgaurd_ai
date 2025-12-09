#!/bin/bash
# DeepGuard - Start All Services (Linux/Mac)
# This script starts Backend, Frontend, and Jupyter Notebooks

echo "========================================"
echo "  DeepGuard - Starting All Services"
echo "========================================"
echo ""

# Check if setup has been run
if [ ! -d "backend/app/data/raw_audio" ]; then
    echo "Running initial setup..."
    cd backend
    python setup_project.py
    cd ..
    echo ""
fi

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "========================================"
    echo "  Stopping all services..."
    echo "========================================"
    kill $(jobs -p) 2>/dev/null
    exit 0
}

trap cleanup EXIT INT TERM

echo "Starting services..."
echo ""

# Start Backend
echo "[1/3] Starting Backend API on http://localhost:8000"
cd backend
python run_server.py &
BACKEND_PID=$!
cd ..
sleep 3

# Start Frontend
echo "[2/3] Starting Frontend on http://localhost:3000"
cd frontend
python -m http.server 3000 &
FRONTEND_PID=$!
cd ..
sleep 2

# Start Jupyter
echo "[3/3] Starting Jupyter Notebooks"
cd notebooks
jupyter notebook &
JUPYTER_PID=$!
cd ..
sleep 2

echo ""
echo "========================================"
echo "  All Services Started!"
echo "========================================"
echo ""
echo "  Backend:   http://localhost:8000"
echo "  Frontend:  http://localhost:3000"
echo "  Jupyter:   (opens in browser)"
echo ""
echo "  API Docs:  http://localhost:8000/docs"
echo ""
echo "  Press Ctrl+C to stop all services"
echo "========================================"
echo ""

# Wait for user interrupt
wait
