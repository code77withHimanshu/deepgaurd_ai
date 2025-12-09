#!/usr/bin/env python3
"""
Generate sample WAV files for testing DeepGuard audio detection.
Creates multiple test audio files with different characteristics.
"""

import numpy as np
import soundfile as sf
import os
from pathlib import Path

# Configuration
SAMPLE_RATE = 16000  # 16 kHz (standard for speech)
OUTPUT_DIR = "app/data/raw_audio"

def generate_silence(duration_sec=1.0, sample_rate=SAMPLE_RATE):
    """Generate silent audio"""
    num_samples = int(duration_sec * sample_rate)
    return np.zeros(num_samples, dtype=np.float32)

def generate_sine_wave(duration_sec=1.0, frequency=440.0, sample_rate=SAMPLE_RATE):
    """Generate sine wave audio (pure tone)"""
    num_samples = int(duration_sec * sample_rate)
    t = np.linspace(0, duration_sec, num_samples, dtype=np.float32)
    audio = np.sin(2 * np.pi * frequency * t).astype(np.float32)
    return audio * 0.5  # Reduce amplitude to 50%

def generate_white_noise(duration_sec=1.0, sample_rate=SAMPLE_RATE):
    """Generate white noise"""
    num_samples = int(duration_sec * sample_rate)
    audio = np.random.uniform(-1.0, 1.0, num_samples).astype(np.float32)
    return audio * 0.3  # Reduce amplitude

def generate_chirp(duration_sec=2.0, freq_start=200, freq_end=2000, sample_rate=SAMPLE_RATE):
    """Generate chirp signal (frequency sweep)"""
    num_samples = int(duration_sec * sample_rate)
    t = np.linspace(0, duration_sec, num_samples, dtype=np.float32)

    # Linear frequency sweep
    freq = np.linspace(freq_start, freq_end, num_samples)
    phase = 2 * np.pi * np.cumsum(freq) / sample_rate

    audio = np.sin(phase).astype(np.float32)
    return audio * 0.5

def generate_speech_like(duration_sec=2.0, sample_rate=SAMPLE_RATE):
    """
    Generate speech-like audio using multiple frequency components
    This mimics some characteristics of human speech
    """
    num_samples = int(duration_sec * sample_rate)
    t = np.linspace(0, duration_sec, num_samples, dtype=np.float32)

    # Fundamental frequency (pitch) varying around 150 Hz
    f0 = 150 + 20 * np.sin(2 * np.pi * 3 * t)

    # Add harmonics (typical for human voice)
    audio = np.zeros(num_samples, dtype=np.float32)
    for harmonic in range(1, 6):
        amplitude = 1.0 / harmonic  # Decrease amplitude for higher harmonics
        audio += amplitude * np.sin(2 * np.pi * harmonic * f0 * t)

    # Add some noise (breath, etc.)
    noise = np.random.uniform(-0.05, 0.05, num_samples).astype(np.float32)
    audio += noise

    # Normalize
    audio = audio / np.max(np.abs(audio))
    return audio * 0.6

def main():
    """Generate all test audio files"""
    # Create output directory
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)

    print(f"Generating sample audio files in: {OUTPUT_DIR}")
    print(f"Sample rate: {SAMPLE_RATE} Hz")
    print("-" * 60)

    # Test cases
    test_cases = [
        ("silence_1sec.wav", generate_silence(1.0)),
        ("silence_3sec.wav", generate_silence(3.0)),
        ("tone_440hz.wav", generate_sine_wave(2.0, 440.0)),
        ("tone_880hz.wav", generate_sine_wave(2.0, 880.0)),
        ("white_noise.wav", generate_white_noise(2.0)),
        ("chirp.wav", generate_chirp(3.0)),
        ("speech_like.wav", generate_speech_like(3.0)),
    ]

    for filename, audio_data in test_cases:
        filepath = os.path.join(OUTPUT_DIR, filename)

        # Save audio file
        sf.write(filepath, audio_data, SAMPLE_RATE)

        # Get file info
        duration = len(audio_data) / SAMPLE_RATE
        size_kb = os.path.getsize(filepath) / 1024

        print(f"✓ Created: {filename}")
        print(f"  Duration: {duration:.2f}s | Size: {size_kb:.1f} KB")

    print("-" * 60)
    print(f"Successfully created {len(test_cases)} test audio files!")
    print(f"\nYou can test these files with the API:")
    print(f"  curl -X POST http://localhost:8000/predict/audio \\")
    print(f"       -F \"file=@{OUTPUT_DIR}/speech_like.wav\"")

if __name__ == "__main__":
    main()
