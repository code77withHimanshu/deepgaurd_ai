"""
DeepGuard FastAPI Backend
Detects audio and video deepfakes using dummy models (can be replaced with real models)
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np
import io
import tempfile
import os
from pathlib import Path

# Import preprocessing functions
try:
    import librosa
    LIBROSA_AVAILABLE = True
except ImportError:
    LIBROSA_AVAILABLE = False
    print("Warning: librosa not available. Audio processing will be limited.")

try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False
    print("Warning: opencv not available. Video processing will be limited.")

# Optional TensorFlow/PyTorch imports
try:
    import tensorflow as tf
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False
    print("Info: TensorFlow not available. Using dummy predictions.")

try:
    import torch
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False
    print("Info: PyTorch not available. Using dummy predictions.")

# Initialize FastAPI app
app = FastAPI(
    title='DeepGuard API',
    description='Audio and Video Deepfake Detection API',
    version='1.0.0'
)

# Add CORS middleware to allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Model paths (try multiple formats)
AUDIO_MODEL_H5 = Path("app/models/audio_model.h5")
AUDIO_MODEL_PKL = Path("app/models/audio_model.pkl")
VIDEO_MODEL_H5 = Path("app/models/video_model.h5")
VIDEO_MODEL_PKL = Path("app/models/video_model.pkl")

# Load models (if available)
audio_model = None
video_model = None

# Try loading audio model (TensorFlow .h5 first, then pickle .pkl)
if TF_AVAILABLE and AUDIO_MODEL_H5.exists():
    try:
        audio_model = tf.keras.models.load_model(AUDIO_MODEL_H5)
        print(f"✓ Audio model loaded from {AUDIO_MODEL_H5}")
    except Exception as e:
        print(f"Failed to load audio .h5 model: {e}")

if audio_model is None and AUDIO_MODEL_PKL.exists():
    try:
        import pickle
        with open(AUDIO_MODEL_PKL, 'rb') as f:
            audio_model = pickle.load(f)
        print(f"✓ Audio model loaded from {AUDIO_MODEL_PKL}")
    except Exception as e:
        print(f"Failed to load audio .pkl model: {e}")

# Try loading video model (TensorFlow .h5 first, then pickle .pkl)
if TF_AVAILABLE and VIDEO_MODEL_H5.exists():
    try:
        video_model = tf.keras.models.load_model(VIDEO_MODEL_H5)
        print(f"✓ Video model loaded from {VIDEO_MODEL_H5}")
    except Exception as e:
        print(f"Failed to load video .h5 model: {e}")

if video_model is None and VIDEO_MODEL_PKL.exists():
    try:
        import pickle
        with open(VIDEO_MODEL_PKL, 'rb') as f:
            video_model = pickle.load(f)
        print(f"✓ Video model loaded from {VIDEO_MODEL_PKL}")
    except Exception as e:
        print(f"Failed to load video .pkl model: {e}")

# Print model status
if audio_model is None:
    print("⚠ No audio model found - using dummy predictions")
if video_model is None:
    print("⚠ No video model found - using dummy predictions")

# Response models
class PredictResponse(BaseModel):
    deepfake_prob: float

class HealthResponse(BaseModel):
    status: str
    audio_model_loaded: bool
    video_model_loaded: bool
    librosa_available: bool
    cv2_available: bool


# Audio preprocessing function
def preprocess_audio(file_bytes):
    """
    Convert audio bytes to mel-spectrogram
    Returns: numpy array of shape (128, 256, 1) suitable for CNN input
    """
    if not LIBROSA_AVAILABLE:
        raise HTTPException(status_code=500, detail="librosa not available")

    try:
        # Load audio from bytes
        y, sr = librosa.load(io.BytesIO(file_bytes), sr=16000)

        # Trim silence
        y, _ = librosa.effects.trim(y, top_db=30)

        # Extract mel-spectrogram
        mel = librosa.feature.melspectrogram(
            y=y,
            sr=sr,
            n_mels=128,
            n_fft=1024,
            hop_length=256
        )
        mel_db = librosa.power_to_db(mel, ref=np.max)

        # Pad or truncate to fixed length (256 frames)
        if mel_db.shape[1] < 256:
            pad = 256 - mel_db.shape[1]
            mel_db = np.pad(mel_db, ((0, 0), (0, pad)), mode='constant')
        else:
            mel_db = mel_db[:, :256]

        # Add channel dimension for CNN (128, 256, 1)
        mel_db = mel_db[..., None]

        return mel_db
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Audio preprocessing failed: {str(e)}")


# Video preprocessing function
def preprocess_video(file_bytes):
    """
    Extract and preprocess frames from video
    Returns: numpy array of shape (num_frames, 224, 224, 3)
    """
    if not CV2_AVAILABLE:
        raise HTTPException(status_code=500, detail="opencv not available")

    try:
        # Save bytes to temporary file
        with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp:
            tmp.write(file_bytes)
            tmp_path = tmp.name

        # Open video
        cap = cv2.VideoCapture(tmp_path)
        frames = []
        frame_count = 0
        max_frames = 30  # Extract max 30 frames

        while cap.isOpened() and frame_count < max_frames:
            ret, frame = cap.read()
            if not ret:
                break

            # Resize to 224x224
            frame = cv2.resize(frame, (224, 224))
            # Convert BGR to RGB
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            # Normalize to [0, 1]
            frame = frame.astype(np.float32) / 255.0

            frames.append(frame)
            frame_count += 1

        cap.release()

        # Clean up temp file
        try:
            os.unlink(tmp_path)
        except:
            pass

        if len(frames) == 0:
            raise HTTPException(status_code=400, detail="No frames extracted from video")

        return np.array(frames)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Video preprocessing failed: {str(e)}")


# Dummy prediction functions
def dummy_audio_prediction(mel_spectrogram):
    """
    Dummy audio prediction logic
    Returns a fixed probability for demonstration
    """
    # Simple logic: use mean of spectrogram to generate pseudo-random score
    mean_val = np.mean(np.abs(mel_spectrogram))
    # Map to 0-1 range, bias toward low probability (most audio is real)
    prob = min(0.95, max(0.05, float(mean_val / 100.0)))
    return prob


def dummy_video_prediction(frames):
    """
    Dummy video prediction logic
    Returns probability based on number of frames (just for demo)
    """
    num_frames = len(frames)
    # Simple logic: fewer frames = higher deepfake probability (arbitrary)
    prob = max(0.05, min(0.95, 1.0 - (num_frames / 50.0)))
    return prob


# API Endpoints

@app.get("/health", response_model=HealthResponse)
async def health():
    """
    Health check endpoint
    Returns status and information about loaded models and dependencies
    """
    return {
        "status": "ok",
        "audio_model_loaded": audio_model is not None,
        "video_model_loaded": video_model is not None,
        "librosa_available": LIBROSA_AVAILABLE,
        "cv2_available": CV2_AVAILABLE
    }


@app.post("/predict/audio", response_model=PredictResponse)
async def predict_audio(file: UploadFile = File(...)):
    """
    Audio deepfake prediction endpoint
    Accepts: WAV file
    Returns: {"deepfake_prob": <float between 0 and 1>}
    """
    # Validate file type
    if not file.filename.endswith(('.wav', '.WAV')):
        raise HTTPException(status_code=400, detail="Only WAV files are supported")

    try:
        # Read file contents
        content = await file.read()

        # Preprocess audio
        mel = preprocess_audio(content)

        # Make prediction
        if audio_model is not None:
            # Use real model if available
            mel_batch = np.expand_dims(mel, axis=0)  # Add batch dimension
            pred = float(audio_model.predict(mel_batch)[0, 0])
        else:
            # Use dummy prediction
            pred = dummy_audio_prediction(mel)

        return {"deepfake_prob": pred}

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


@app.post("/predict/video", response_model=PredictResponse)
async def predict_video(file: UploadFile = File(...)):
    """
    Video deepfake prediction endpoint
    Accepts: MP4 file
    Returns: {"deepfake_prob": <float between 0 and 1>}
    """
    # Validate file type
    if not file.filename.endswith(('.mp4', '.MP4', '.avi', '.AVI')):
        raise HTTPException(status_code=400, detail="Only MP4/AVI files are supported")

    try:
        # Read file contents
        content = await file.read()

        # Preprocess video
        frames = preprocess_video(content)

        # Make prediction
        if video_model is not None:
            # Use real model if available
            frames_batch = np.expand_dims(frames, axis=0)  # Add batch dimension
            pred = float(video_model.predict(frames_batch)[0, 0])
        else:
            # Use dummy prediction
            pred = dummy_video_prediction(frames)

        return {"deepfake_prob": pred}

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


# Root endpoint
@app.get("/")
async def root():
    """
    Root endpoint with API information
    """
    return {
        "message": "Welcome to DeepGuard API",
        "version": "1.0.0",
        "endpoints": {
            "/health": "GET - Health check",
            "/predict/audio": "POST - Audio deepfake detection",
            "/predict/video": "POST - Video deepfake detection"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
