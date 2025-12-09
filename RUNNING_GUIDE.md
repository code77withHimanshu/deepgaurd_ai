# 🚀 DeepGuard - Running Guide

Complete guide to running backend, frontend, and notebooks.

## 📋 Prerequisites

Make sure you have:
```bash
# Python 3.10+
python --version

# Install dependencies
cd backend
pip install -r requirements.txt

# Install Jupyter (for notebooks)
pip install jupyter notebook ipykernel
```

---

## 🎯 Method 1: Manual Start (Recommended for Development)

### **Step 1: Initial Setup (First Time Only)**
```bash
cd backend
python setup_project.py
```

This creates directories and generates sample files.

### **Step 2: Start Backend**
Open **Terminal 1:**
```bash
cd backend
python run_server.py
```

✅ Backend running at: **http://localhost:8000**
✅ API Docs at: **http://localhost:8000/docs**

### **Step 3: Start Frontend**
Open **Terminal 2:**
```bash
cd frontend
python -m http.server 3000
```

✅ Frontend running at: **http://localhost:3000**

### **Step 4: Start Jupyter Notebooks**
Open **Terminal 3:**
```bash
cd notebooks
jupyter notebook
```

✅ Jupyter opens automatically in your browser

---

## ⚡ Method 2: One-Click Start

### **Windows:**
Double-click: **`start_all.bat`**

Or from command line:
```cmd
start_all.bat
```

### **Linux/Mac:**
```bash
chmod +x start_all.sh
./start_all.sh
```

This starts all three services automatically!

---

## 🐳 Method 3: Docker (Backend + Frontend)

```bash
# Start backend and frontend with Docker
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

**Note:** Notebooks run separately (see Method 1, Step 4)

---

## 🧪 Method 4: Individual Commands

### **Backend Only:**
```bash
cd backend

# Option A: Using run_server.py
python run_server.py

# Option B: Direct uvicorn
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Option C: From app directory
cd app
python main.py
```

### **Frontend Only:**
```bash
cd frontend

# Option A: Python built-in server
python -m http.server 3000

# Option B: Python 2 (if needed)
python -m SimpleHTTPServer 3000

# Option C: Node.js (if installed)
npx http-server -p 3000

# Option D: PHP (if installed)
php -S localhost:3000

# Option E: Direct file
# Just open index.html in browser
```

### **Notebooks Only:**
```bash
cd notebooks

# Option A: Jupyter Notebook
jupyter notebook

# Option B: Jupyter Lab (more features)
jupyter lab

# Option C: VS Code
# Open folder in VS Code and use Jupyter extension
```

---

## ✅ Verify Everything is Running

### **Check Backend:**
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "ok",
  "audio_model_loaded": false,
  "video_model_loaded": false,
  "librosa_available": true,
  "cv2_available": true
}
```

### **Check Frontend:**
Open browser: **http://localhost:3000**

You should see the DeepGuard interface.

### **Check Notebooks:**
Jupyter should open automatically in your browser at **http://localhost:8888**

---

## 🎯 Access Points

| Service | URL | Description |
|---------|-----|-------------|
| **Frontend** | http://localhost:3000 | Web interface |
| **Backend API** | http://localhost:8000 | REST API |
| **API Docs (Swagger)** | http://localhost:8000/docs | Interactive API docs |
| **API Docs (ReDoc)** | http://localhost:8000/redoc | Alternative API docs |
| **Jupyter Notebook** | http://localhost:8888 | Notebook interface |

---

## 📝 Common Tasks

### **Test the API:**
```bash
cd backend
python test_api.py
```

### **Generate Sample Files:**
```bash
cd backend
python generate_sample_audio.py
python generate_sample_video.py
```

### **Preprocess Data:**
```bash
cd backend

# Audio
python app/audio_pipeline.py \
    --input_dir app/data/raw_audio \
    --output_dir app/data/processed_audio

# Video
python app/preprocess_video.py \
    --input_dir app/data/raw_video \
    --output_dir app/data/processed_video
```

---

## 🔧 Troubleshooting

### **"Port already in use"**

**Backend (port 8000):**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

**Frontend (port 3000):**
```bash
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:3000 | xargs kill -9
```

### **"Module not found"**
```bash
cd backend
pip install -r requirements.txt
```

### **"Jupyter command not found"**
```bash
pip install jupyter notebook
```

### **Frontend can't connect to backend**
1. Make sure backend is running on port 8000
2. Check `frontend/script.js` - should use `http://localhost:8000`
3. Clear browser cache
4. Check browser console for errors

---

## 🎓 Development Workflow

### **Typical Workflow:**

1. **Start Backend** (Terminal 1)
   ```bash
   cd backend
   python run_server.py  # Auto-reloads on code changes
   ```

2. **Start Frontend** (Terminal 2)
   ```bash
   cd frontend
   python -m http.server 3000
   ```

3. **Work on Code**
   - Edit `backend/app/main.py` for API changes
   - Edit `frontend/*.html/css/js` for UI changes
   - Backend auto-reloads (with `--reload`)
   - Frontend: refresh browser

4. **Test Changes**
   ```bash
   cd backend
   python test_api.py
   ```

### **Using Notebooks:**

1. **Start Jupyter**
   ```bash
   cd notebooks
   jupyter notebook
   ```

2. **Available Notebooks:**
   - `train_audio_model.ipynb` - Train audio models
   - `train_video_model.ipynb` - Train video models
   - `data_preprocessing.ipynb` - Explore data

3. **Create New Notebook:**
   - Click "New" → "Python 3"
   - Import your backend code:
   ```python
   import sys
   sys.path.append('../backend')
   from app.main import preprocess_audio
   ```

---

## 🚦 Service Status

### **Check if services are running:**

```bash
# Backend
curl http://localhost:8000/health

# Frontend
curl http://localhost:3000

# Jupyter (check browser)
```

---

## 🛑 Stopping Services

### **Manual (Ctrl+C in each terminal)**
Press `Ctrl+C` in each terminal window.

### **Windows (kill all):**
```cmd
taskkill /F /IM python.exe
```

### **Linux/Mac (kill specific):**
```bash
# Kill backend
pkill -f "uvicorn"

# Kill frontend
pkill -f "http.server"

# Kill Jupyter
pkill -f "jupyter"
```

### **Docker:**
```bash
docker-compose down
```

---

## 📊 Port Reference

| Service | Default Port | Configurable? |
|---------|--------------|---------------|
| Backend | 8000 | Yes (edit `run_server.py`) |
| Frontend | 3000 | Yes (change in command) |
| Jupyter | 8888 | Yes (auto-increments if busy) |

### **Change Ports:**

**Backend:**
```python
# Edit backend/run_server.py
uvicorn.run(..., port=8080)  # Change to 8080
```

**Frontend:**
```bash
python -m http.server 5000  # Change to 5000
```

**Jupyter:**
```bash
jupyter notebook --port=9999  # Change to 9999
```

---

## 🎯 Quick Reference

```bash
# SETUP (First time)
cd backend && python setup_project.py

# RUN EVERYTHING
# Terminal 1:
cd backend && python run_server.py

# Terminal 2:
cd frontend && python -m http.server 3000

# Terminal 3:
cd notebooks && jupyter notebook

# TEST
cd backend && python test_api.py

# DOCKER
docker-compose up -d
```

---

## 🆘 Need Help?

- Backend not starting? Check [backend/README.md](backend/README.md)
- Frontend issues? Check browser console (F12)
- API errors? Check http://localhost:8000/docs
- Jupyter issues? Run `jupyter --version`

**All documentation:**
- [START_HERE.md](START_HERE.md) - Getting started
- [QUICKSTART.md](QUICKSTART.md) - Quick setup
- [README.md](README.md) - Complete docs
- [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - Code structure

---

**Happy Coding! 🛡️**
