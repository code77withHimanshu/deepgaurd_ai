# 🚀 DeepGuard Quick Start Guide

Get DeepGuard up and running in 5 minutes!

## Prerequisites

Choose ONE of the following:

### Option A: Python (Recommended for development)
- Python 3.10+
- pip

### Option B: Docker (Recommended for deployment)
- Docker
- Docker Compose (optional)

## 🏃 Quick Start with Python

### Step 1: Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Setup Project

```bash
python setup_project.py
```

This will:
- Create necessary directories
- Generate sample audio and video files
- Check that all dependencies are installed

### Step 3: Start the Server

```bash
python run_server.py
```

The API will be available at:
- http://localhost:8000
- Swagger docs: http://localhost:8000/docs

### Step 4: Test the API

In a new terminal:

```bash
cd backend
python test_api.py
```

### Step 5: Open the Frontend

**Option 1: Using Python's built-in server**

```bash
cd frontend
python -m http.server 3000
```

**Option 2: Using Node.js (if installed)**

```bash
cd frontend
npx http-server -p 3000
```

**Option 3: Direct file access**

Simply open `frontend/index.html` in your browser.

Frontend will be available at: http://localhost:3000

## 🐳 Quick Start with Docker

### Option 1: Docker Run

```bash
# Build image
docker build -t deepguard:latest .

# Run container
docker run -p 8000:8000 deepguard:latest
```

Access API at: http://localhost:8000

### Option 2: Docker Compose (Full Stack)

```bash
# Start both backend and frontend
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

Access:
- Backend API: http://localhost:8000
- Frontend: http://localhost:3000

## ✅ Verify Installation

### Test Health Endpoint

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

### Test Audio Prediction

```bash
curl -X POST http://localhost:8000/predict/audio \
     -F "file=@backend/app/data/raw_audio/speech_like.wav"
```

Expected response:
```json
{
  "deepfake_prob": 0.15
}
```

### Test Video Prediction

```bash
curl -X POST http://localhost:8000/predict/video \
     -F "file=@backend/app/data/raw_video/face_like.mp4"
```

Expected response:
```json
{
  "deepfake_prob": 0.42
}
```

## 📁 File Locations

After setup, you'll have:

```
deepguard/
├── backend/
│   ├── app/
│   │   ├── data/
│   │   │   ├── raw_audio/          ← Sample WAV files
│   │   │   └── raw_video/          ← Sample MP4 files
│   │   └── models/                 ← Place trained models here
│   ├── run_server.py               ← Start server
│   ├── test_api.py                 ← Test API
│   └── setup_project.py            ← Initial setup
└── frontend/
    ├── index.html                  ← Web interface
    ├── style.css
    └── script.js
```

## 🎯 Common Tasks

### Generate More Sample Files

```bash
cd backend
python generate_sample_audio.py
python generate_sample_video.py
```

### Preprocess Audio Files

```bash
cd backend
python app/audio_pipeline.py \
    --input_dir app/data/raw_audio \
    --output_dir app/data/processed_audio
```

### Preprocess Video Files

```bash
cd backend
python app/preprocess_video.py \
    --input_dir app/data/raw_video \
    --output_dir app/data/processed_video \
    --max_frames 30
```

### View API Documentation

Open in browser: http://localhost:8000/docs

## 🔧 Troubleshooting

### "ModuleNotFoundError: No module named 'librosa'"

```bash
pip install -r backend/requirements.txt
```

### "Could not connect to API server"

Make sure the server is running:
```bash
cd backend
python run_server.py
```

### "File not found" errors in test_api.py

Generate sample files first:
```bash
cd backend
python generate_sample_audio.py
python generate_sample_video.py
```

### Frontend can't connect to backend

Check that:
1. Backend is running on port 8000
2. Frontend uses `http://localhost:8000` (not `127.0.0.1`)
3. No firewall blocking the ports

### Video processing fails on Linux

Install system dependencies:
```bash
sudo apt-get update
sudo apt-get install libsndfile1 ffmpeg libsm6 libxext6
```

## 📚 Next Steps

1. **Explore the API**: Visit http://localhost:8000/docs
2. **Try the Frontend**: Upload your own audio/video files
3. **Train Models**: Check `notebooks/` for training examples
4. **Deploy**: Use Docker for production deployment

## 🆘 Need Help?

- Check the full [README.md](README.md)
- Review API docs at http://localhost:8000/docs
- Test the system with `python test_api.py`

---

**Happy Detecting! 🛡️**
