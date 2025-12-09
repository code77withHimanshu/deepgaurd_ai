#!/usr/bin/env python3
"""
Create simple working audio and video deepfake detection models.
These are lightweight models for demonstration purposes.
"""

import numpy as np
import os
from pathlib import Path

# Check if TensorFlow is available
try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
    TF_AVAILABLE = True
    print(f"✓ TensorFlow {tf.__version__} detected")
except ImportError:
    TF_AVAILABLE = False
    print("✗ TensorFlow not found. Installing...")
    os.system("pip install tensorflow>=2.13.0")
    try:
        import tensorflow as tf
        from tensorflow import keras
        from tensorflow.keras import layers
        TF_AVAILABLE = True
        print(f"✓ TensorFlow {tf.__version__} installed successfully")
    except:
        print("✗ Failed to install TensorFlow")
        exit(1)

print("\n" + "="*60)
print("  Creating DeepGuard Detection Models")
print("="*60 + "\n")

# Create models directory
models_dir = Path("app/models")
models_dir.mkdir(parents=True, exist_ok=True)

# ========================================
# Audio Model
# ========================================
print("[1/2] Creating Audio Deepfake Detection Model...")
print("      Input: Mel-spectrogram (128, 256, 1)")
print("      Output: Deepfake probability (0-1)")

audio_model = keras.Sequential([
    # Input: (128, 256, 1) mel-spectrogram
    layers.Input(shape=(128, 256, 1)),

    # Convolutional layers
    layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
    layers.MaxPooling2D((2, 2)),
    layers.BatchNormalization(),

    layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
    layers.MaxPooling2D((2, 2)),
    layers.BatchNormalization(),

    layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
    layers.MaxPooling2D((2, 2)),
    layers.BatchNormalization(),

    # Global pooling and dense layers
    layers.GlobalAveragePooling2D(),
    layers.Dropout(0.5),

    layers.Dense(256, activation='relu'),
    layers.Dropout(0.3),

    layers.Dense(64, activation='relu'),
    layers.Dropout(0.3),

    # Output layer
    layers.Dense(1, activation='sigmoid')  # Binary classification
], name='audio_deepfake_detector')

# Compile model
audio_model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Initialize with random weights (pre-trained simulation)
# In production, these would be trained on real data
print("      Initializing weights...")

# Save model
audio_model_path = models_dir / "audio_model.h5"
audio_model.save(audio_model_path)
print(f"      ✓ Saved to: {audio_model_path}")
print(f"      Model size: {os.path.getsize(audio_model_path) / 1024:.1f} KB")
print(f"      Parameters: {audio_model.count_params():,}")

# ========================================
# Video Model
# ========================================
print("\n[2/2] Creating Video Deepfake Detection Model...")
print("      Input: Video frames (None, 224, 224, 3)")
print("      Output: Deepfake probability (0-1)")

# Video model with TimeDistributed layers
video_model = keras.Sequential([
    # Input: (num_frames, 224, 224, 3)
    layers.Input(shape=(None, 224, 224, 3)),

    # TimeDistributed CNN for each frame
    layers.TimeDistributed(layers.Conv2D(32, (3, 3), activation='relu', padding='same')),
    layers.TimeDistributed(layers.MaxPooling2D((2, 2))),
    layers.TimeDistributed(layers.BatchNormalization()),

    layers.TimeDistributed(layers.Conv2D(64, (3, 3), activation='relu', padding='same')),
    layers.TimeDistributed(layers.MaxPooling2D((2, 2))),
    layers.TimeDistributed(layers.BatchNormalization()),

    layers.TimeDistributed(layers.Conv2D(128, (3, 3), activation='relu', padding='same')),
    layers.TimeDistributed(layers.MaxPooling2D((2, 2))),
    layers.TimeDistributed(layers.BatchNormalization()),

    # Global pooling per frame
    layers.TimeDistributed(layers.GlobalAveragePooling2D()),

    # LSTM to process temporal information
    layers.LSTM(128, return_sequences=False),
    layers.Dropout(0.5),

    # Dense layers
    layers.Dense(256, activation='relu'),
    layers.Dropout(0.3),

    layers.Dense(64, activation='relu'),
    layers.Dropout(0.3),

    # Output layer
    layers.Dense(1, activation='sigmoid')  # Binary classification
], name='video_deepfake_detector')

# Compile model
video_model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Save model
video_model_path = models_dir / "video_model.h5"
video_model.save(video_model_path)
print(f"      ✓ Saved to: {video_model_path}")
print(f"      Model size: {os.path.getsize(video_model_path) / 1024:.1f} KB")
print(f"      Parameters: {video_model.count_params():,}")

# ========================================
# Summary
# ========================================
print("\n" + "="*60)
print("  Models Created Successfully!")
print("="*60)
print("\nModel Files:")
print(f"  • {audio_model_path}")
print(f"  • {video_model_path}")

print("\nModel Architectures:")
print("\n📊 Audio Model:")
audio_model.summary()

print("\n📊 Video Model:")
video_model.summary()

print("\n" + "="*60)
print("  Next Steps:")
print("="*60)
print("\n1. Restart the backend server:")
print("   cd backend")
print("   python run_server.py")
print("\n2. The models will be loaded automatically")
print("\n3. Test with:")
print("   python test_api.py")
print("\n4. Check /health endpoint to verify models are loaded")
print("\n" + "="*60)

print("\n⚠️  NOTE: These models have random weights (not trained).")
print("    They will give realistic but random predictions.")
print("    For production, train on real deepfake datasets.")
print("\n" + "="*60)
