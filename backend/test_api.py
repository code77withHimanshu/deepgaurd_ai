#!/usr/bin/env python3
"""
Test script for DeepGuard API
Tests all endpoints with sample data
"""

import requests
import os
from pathlib import Path

# Configuration
API_BASE_URL = "http://localhost:8000"
AUDIO_DIR = "app/data/raw_audio"
VIDEO_DIR = "app/data/raw_video"

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def print_result(text, status="INFO"):
    """Print formatted result"""
    symbols = {
        "SUCCESS": "✓",
        "ERROR": "✗",
        "INFO": "ℹ"
    }
    print(f"{symbols.get(status, 'ℹ')} {text}")

def test_health():
    """Test health endpoint"""
    print_header("Testing Health Endpoint")

    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)

        if response.status_code == 200:
            data = response.json()
            print_result(f"Status: {data['status']}", "SUCCESS")
            print_result(f"Audio Model Loaded: {data['audio_model_loaded']}", "INFO")
            print_result(f"Video Model Loaded: {data['video_model_loaded']}", "INFO")
            print_result(f"Librosa Available: {data['librosa_available']}", "INFO")
            print_result(f"OpenCV Available: {data['cv2_available']}", "INFO")
            return True
        else:
            print_result(f"Health check failed: {response.status_code}", "ERROR")
            return False

    except requests.exceptions.ConnectionError:
        print_result("Could not connect to API server", "ERROR")
        print_result(f"Make sure the server is running on {API_BASE_URL}", "INFO")
        return False
    except Exception as e:
        print_result(f"Error: {str(e)}", "ERROR")
        return False

def test_audio_prediction(audio_file):
    """Test audio prediction endpoint"""
    print_header(f"Testing Audio Prediction: {os.path.basename(audio_file)}")

    if not os.path.exists(audio_file):
        print_result(f"File not found: {audio_file}", "ERROR")
        return False

    try:
        with open(audio_file, 'rb') as f:
            files = {'file': (os.path.basename(audio_file), f, 'audio/wav')}
            response = requests.post(
                f"{API_BASE_URL}/predict/audio",
                files=files,
                timeout=30
            )

        if response.status_code == 200:
            data = response.json()
            prob = data['deepfake_prob']
            print_result(f"Deepfake Probability: {prob:.4f} ({prob*100:.2f}%)", "SUCCESS")

            # Verdict
            if prob < 0.3:
                verdict = "Likely REAL"
            elif prob < 0.7:
                verdict = "UNCERTAIN"
            else:
                verdict = "Likely DEEPFAKE"

            print_result(f"Verdict: {verdict}", "INFO")
            return True
        else:
            print_result(f"Prediction failed: {response.status_code}", "ERROR")
            print_result(f"Response: {response.text}", "ERROR")
            return False

    except Exception as e:
        print_result(f"Error: {str(e)}", "ERROR")
        return False

def test_video_prediction(video_file):
    """Test video prediction endpoint"""
    print_header(f"Testing Video Prediction: {os.path.basename(video_file)}")

    if not os.path.exists(video_file):
        print_result(f"File not found: {video_file}", "ERROR")
        return False

    try:
        with open(video_file, 'rb') as f:
            files = {'file': (os.path.basename(video_file), f, 'video/mp4')}
            response = requests.post(
                f"{API_BASE_URL}/predict/video",
                files=files,
                timeout=60
            )

        if response.status_code == 200:
            data = response.json()
            prob = data['deepfake_prob']
            print_result(f"Deepfake Probability: {prob:.4f} ({prob*100:.2f}%)", "SUCCESS")

            # Verdict
            if prob < 0.3:
                verdict = "Likely REAL"
            elif prob < 0.7:
                verdict = "UNCERTAIN"
            else:
                verdict = "Likely DEEPFAKE"

            print_result(f"Verdict: {verdict}", "INFO")
            return True
        else:
            print_result(f"Prediction failed: {response.status_code}", "ERROR")
            print_result(f"Response: {response.text}", "ERROR")
            return False

    except Exception as e:
        print_result(f"Error: {str(e)}", "ERROR")
        return False

def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("  DeepGuard API Test Suite")
    print("=" * 60)

    # Test health
    if not test_health():
        print_result("\nAPI server is not responding. Exiting.", "ERROR")
        return

    # Test audio predictions
    audio_files = list(Path(AUDIO_DIR).glob("*.wav"))
    if audio_files:
        print_result(f"\nFound {len(audio_files)} audio file(s)", "INFO")
        for audio_file in audio_files[:3]:  # Test first 3 files
            test_audio_prediction(str(audio_file))
    else:
        print_result(f"\nNo audio files found in {AUDIO_DIR}", "INFO")
        print_result("Run generate_sample_audio.py to create test files", "INFO")

    # Test video predictions
    video_files = list(Path(VIDEO_DIR).glob("*.mp4"))
    if video_files:
        print_result(f"\nFound {len(video_files)} video file(s)", "INFO")
        for video_file in video_files[:2]:  # Test first 2 files
            test_video_prediction(str(video_file))
    else:
        print_result(f"\nNo video files found in {VIDEO_DIR}", "INFO")
        print_result("Run generate_sample_video.py to create test files", "INFO")

    print_header("Test Suite Complete")

if __name__ == "__main__":
    main()
