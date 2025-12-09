#!/usr/bin/env python3
"""
Setup script for DeepGuard project
Creates necessary directories and generates sample data
"""

import os
from pathlib import Path
import subprocess
import sys

def create_directories():
    """Create necessary project directories"""
    print("Creating project directories...")

    directories = [
        "app/models",
        "app/data/raw_audio",
        "app/data/raw_video",
        "app/data/processed_audio",
        "app/data/processed_video",
    ]

    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"  ✓ Created: {directory}")

def generate_sample_data():
    """Generate sample audio and video files"""
    print("\nGenerating sample data...")

    # Generate audio samples
    print("\n  Generating sample audio files...")
    try:
        result = subprocess.run(
            [sys.executable, "generate_sample_audio.py"],
            capture_output=True,
            text=True,
            check=True
        )
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"  ✗ Error generating audio samples: {e}")
        print(e.stderr)

    # Generate video samples
    print("\n  Generating sample video files...")
    try:
        result = subprocess.run(
            [sys.executable, "generate_sample_video.py"],
            capture_output=True,
            text=True,
            check=True
        )
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"  ✗ Error generating video samples: {e}")
        print(e.stderr)

def check_dependencies():
    """Check if required dependencies are installed"""
    print("\nChecking dependencies...")

    required_packages = [
        "fastapi",
        "uvicorn",
        "numpy",
        "librosa",
        "soundfile",
        "cv2"
    ]

    missing = []

    for package in required_packages:
        try:
            if package == "cv2":
                __import__("cv2")
            else:
                __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} (missing)")
            missing.append(package)

    if missing:
        print(f"\n  Missing packages: {', '.join(missing)}")
        print(f"  Install with: pip install -r requirements.txt")
        return False

    return True

def main():
    """Main setup function"""
    print("=" * 60)
    print("  DeepGuard Project Setup")
    print("=" * 60)
    print()

    # Create directories
    create_directories()

    # Check dependencies
    deps_ok = check_dependencies()

    if not deps_ok:
        print("\n" + "=" * 60)
        print("  Setup incomplete - missing dependencies")
        print("=" * 60)
        return

    # Generate sample data
    generate_sample_data()

    print("\n" + "=" * 60)
    print("  Setup Complete!")
    print("=" * 60)
    print("\n  Next steps:")
    print("  1. Run the server: python run_server.py")
    print("  2. Test the API: python test_api.py")
    print("  3. Open frontend: Open frontend/index.html in a browser")
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
