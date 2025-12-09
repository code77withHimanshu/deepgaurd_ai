# DeepGuard Project Structure

Complete file structure and description of all components.

## 📁 Directory Tree

```
deepguard-python/
│
├── backend/                                # Backend API and processing
│   ├── app/                               # Main application package
│   │   ├── main.py                        # FastAPI application with all endpoints
│   │   ├── audio_pipeline.py              # Audio preprocessing (WAV → mel-spectrogram)
│   │   ├── preprocess_video.py            # Video preprocessing (MP4 → frames)
│   │   ├── __init__.py                    # Package initialization
│   │   │
│   │   ├── models/                        # ML models directory
│   │   │   ├── .gitkeep                   # Keep directory in git
│   │   │   ├── audio_model.h5             # (Optional) Trained audio model
│   │   │   └── video_model.h5             # (Optional) Trained video model
│   │   │
│   │   └── data/                          # Data storage
│   │       ├── raw_audio/                 # Input WAV files
│   │       │   └── .gitkeep
│   │       ├── raw_video/                 # Input MP4/AVI files
│   │       │   └── .gitkeep
│   │       ├── processed_audio/           # Processed mel-spectrograms (.npy)
│   │       │   └── .gitkeep
│   │       └── processed_video/           # Processed video frames (.npy)
│   │           └── .gitkeep
│   │
│   ├── generate_sample_audio.py           # Generate test WAV files
│   ├── generate_sample_video.py           # Generate test MP4 files
│   ├── test_api.py                        # API testing script
│   ├── run_server.py                      # Server runner script
│   ├── setup_project.py                   # Project setup script
│   └── requirements.txt                   # Python dependencies
│
├── frontend/                              # Web interface
│   ├── index.html                         # Main HTML page
│   ├── style.css                          # Styling
│   └── script.js                          # JavaScript logic
│
├── notebooks/                             # Jupyter notebooks (for training)
│   ├── train_audio_model.ipynb            # Audio model training
│   ├── train_video_model.ipynb            # Video model training
│   └── data_preprocessing.ipynb           # Data exploration
│
├── Dockerfile                             # Docker image configuration
├── docker-compose.yml                     # Multi-container Docker setup
├── .gitignore                             # Git ignore patterns
├── README.md                              # Main documentation
├── QUICKSTART.md                          # Quick start guide
└── PROJECT_STRUCTURE.md                   # This file
```

## 📄 File Descriptions

### Backend Core Files

#### `backend/app/main.py`
- FastAPI application with CORS middleware
- Three main endpoints: `/health`, `/predict/audio`, `/predict/video`
- Preprocessing functions for audio and video
- Dummy prediction logic (replaceable with real models)
- Graceful handling of missing dependencies

#### `backend/app/audio_pipeline.py`
- Batch audio preprocessing script
- Converts WAV files to mel-spectrograms
- Saves as `.npy` files for training/inference
- Configurable parameters (sample rate, mel bands, etc.)

#### `backend/app/preprocess_video.py`
- Batch video preprocessing script
- Extracts frames from videos
- Resizes to 224x224 for CNN input
- Saves as `.npy` files

### Sample Generation Scripts

#### `backend/generate_sample_audio.py`
- Creates 7 different test audio files:
  - Silence (1s, 3s)
  - Pure tones (440Hz, 880Hz)
  - White noise
  - Chirp (frequency sweep)
  - Speech-like signal
- All files saved as 16kHz WAV

#### `backend/generate_sample_video.py`
- Creates 7 different test video files:
  - Solid colors (red, green, blue)
  - Moving gradient
  - Moving square
  - Random noise
  - Face-like pattern
- All files 640x480, 30fps, MP4 format

### Utility Scripts

#### `backend/test_api.py`
- Comprehensive API testing
- Tests health endpoint
- Tests audio prediction with all sample files
- Tests video prediction with all sample files
- Formatted output with results

#### `backend/run_server.py`
- Convenience script to start server
- Displays helpful information (URLs, docs)
- Handles Ctrl+C gracefully

#### `backend/setup_project.py`
- One-command project setup
- Creates all necessary directories
- Checks dependencies
- Generates sample data
- Provides next steps

### Frontend Files

#### `frontend/index.html`
- Beautiful, modern web interface
- System status display
- Audio upload and analysis section
- Video upload and analysis section
- Results visualization with probability bars
- Responsive design

#### `frontend/style.css`
- Gradient purple theme
- Responsive layout
- Smooth animations
- Probability bar styling
- Mobile-friendly

#### `frontend/script.js`
- API communication
- File upload handling
- Dynamic results display
- Error handling
- Health check on load

### Configuration Files

#### `backend/requirements.txt`
- All Python dependencies with versions
- Optional TensorFlow/PyTorch (commented)
- Required: FastAPI, librosa, opencv, numpy
- Optional: matplotlib, pandas, scikit-learn

#### `Dockerfile`
- Multi-stage Python 3.10 image
- System dependencies (ffmpeg, libsndfile)
- Python package installation
- Health check configuration
- Runs uvicorn server

#### `docker-compose.yml`
- Backend service (port 8000)
- Frontend service (nginx, port 3000)
- Volume mounts for models and data
- Health checks
- Auto-restart

#### `.gitignore`
- Python cache files
- Virtual environments
- IDE files
- Model files (*.h5, *.pt)
- Data files (*.wav, *.mp4, *.npy)
- Logs and temporary files

### Documentation Files

#### `README.md`
- Complete project documentation
- Installation instructions
- API documentation
- Usage examples
- Troubleshooting guide
- Development guidelines

#### `QUICKSTART.md`
- 5-minute setup guide
- Python and Docker options
- Verification steps
- Common tasks
- Troubleshooting

#### `PROJECT_STRUCTURE.md`
- This file
- Complete file tree
- File descriptions
- Component relationships

## 🔄 Data Flow

### Audio Deepfake Detection

```
User uploads WAV
    ↓
FastAPI receives file
    ↓
preprocess_audio() → mel-spectrogram (128, 256, 1)
    ↓
Model prediction (or dummy)
    ↓
Return probability (0-1)
    ↓
Frontend displays result
```

### Video Deepfake Detection

```
User uploads MP4
    ↓
FastAPI receives file
    ↓
preprocess_video() → frames (N, 224, 224, 3)
    ↓
Model prediction (or dummy)
    ↓
Return probability (0-1)
    ↓
Frontend displays result
```

## 🔌 API Endpoints

| Endpoint | Method | Input | Output |
|----------|--------|-------|--------|
| `/` | GET | None | API info |
| `/health` | GET | None | System status |
| `/predict/audio` | POST | WAV file | `{"deepfake_prob": float}` |
| `/predict/video` | POST | MP4/AVI file | `{"deepfake_prob": float}` |

## 🛠️ Development Workflow

1. **Setup**
   ```bash
   cd backend
   python setup_project.py
   ```

2. **Develop**
   - Edit `backend/app/main.py` for API changes
   - Edit `frontend/` files for UI changes
   - Use `run_server.py` for hot-reload

3. **Test**
   ```bash
   python test_api.py
   ```

4. **Deploy**
   ```bash
   docker-compose up -d
   ```

## 📊 Component Dependencies

```
FastAPI Application (main.py)
    ├── Depends on: librosa (audio)
    ├── Depends on: opencv (video)
    ├── Depends on: numpy (arrays)
    └── Optional: tensorflow/torch (models)

Frontend (script.js)
    └── Depends on: Backend API

Preprocessing Scripts
    ├── audio_pipeline.py → librosa, numpy
    └── preprocess_video.py → opencv, numpy

Sample Generation
    ├── generate_sample_audio.py → soundfile, numpy
    └── generate_sample_video.py → opencv, numpy

Docker
    ├── Dockerfile → Python 3.10, system libs
    └── docker-compose.yml → Backend + Frontend
```

## 🎯 Extension Points

### Adding New Model Formats

Edit `backend/app/main.py`:
- Add model loading logic for PyTorch/ONNX
- Modify prediction functions
- Update health check

### Adding New Endpoints

Edit `backend/app/main.py`:
```python
@app.post("/your-endpoint")
async def your_function():
    # Implementation
    return {"result": "data"}
```

### Adding New Preprocessing

Create new file in `backend/app/`:
- Follow existing script structure
- Use argparse for CLI
- Save outputs as `.npy`

### Customizing Frontend

- Edit `frontend/index.html` for layout
- Edit `frontend/style.css` for styling
- Edit `frontend/script.js` for logic

## 📦 Deployment Options

### Development
```bash
python backend/run_server.py
```

### Production (Docker)
```bash
docker-compose up -d
```

### Production (Manual)
```bash
cd backend
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

## 🔐 Security Considerations

- File upload size limits (FastAPI default: 16MB)
- File type validation (WAV, MP4, AVI only)
- CORS enabled (restrict in production)
- No authentication (add for production)
- Input sanitization in preprocessing

## 📈 Performance

- Audio processing: ~0.5-2s per file
- Video processing: ~2-10s per file
- Model inference: Depends on model
- Dummy predictions: <100ms

---

**For questions or contributions, please refer to the main README.md**
