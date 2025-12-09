#!/usr/bin/env python3
"""
Generate sample MP4 video files for testing DeepGuard video detection.
Creates simple test videos with different patterns.
"""

import numpy as np
import cv2
import os
from pathlib import Path

# Configuration
OUTPUT_DIR = "app/data/raw_video"
WIDTH = 640
HEIGHT = 480
FPS = 30

def create_video_writer(filepath, fps=FPS, width=WIDTH, height=HEIGHT):
    """Create video writer object"""
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    return cv2.VideoWriter(filepath, fourcc, fps, (width, height))

def generate_color_video(duration_sec=2.0, color=(255, 0, 0), fps=FPS, width=WIDTH, height=HEIGHT):
    """Generate video with solid color"""
    num_frames = int(duration_sec * fps)
    frames = []

    for i in range(num_frames):
        frame = np.full((height, width, 3), color, dtype=np.uint8)
        frames.append(frame)

    return frames

def generate_gradient_video(duration_sec=2.0, fps=FPS, width=WIDTH, height=HEIGHT):
    """Generate video with moving gradient"""
    num_frames = int(duration_sec * fps)
    frames = []

    for i in range(num_frames):
        frame = np.zeros((height, width, 3), dtype=np.uint8)

        # Create horizontal gradient that shifts
        offset = int((i / num_frames) * width)
        for x in range(width):
            color_value = int(((x + offset) % width) / width * 255)
            frame[:, x] = [color_value, 255 - color_value, 128]

        frames.append(frame)

    return frames

def generate_moving_square(duration_sec=2.0, fps=FPS, width=WIDTH, height=HEIGHT):
    """Generate video with moving square"""
    num_frames = int(duration_sec * fps)
    frames = []
    square_size = 100

    for i in range(num_frames):
        # Black background
        frame = np.zeros((height, width, 3), dtype=np.uint8)

        # Calculate square position (moves left to right)
        x_pos = int((i / num_frames) * (width - square_size))
        y_pos = (height - square_size) // 2

        # Draw white square
        frame[y_pos:y_pos+square_size, x_pos:x_pos+square_size] = [255, 255, 255]

        frames.append(frame)

    return frames

def generate_noise_video(duration_sec=2.0, fps=FPS, width=WIDTH, height=HEIGHT):
    """Generate video with random noise"""
    num_frames = int(duration_sec * fps)
    frames = []

    for i in range(num_frames):
        frame = np.random.randint(0, 256, (height, width, 3), dtype=np.uint8)
        frames.append(frame)

    return frames

def generate_face_like_video(duration_sec=2.0, fps=FPS, width=WIDTH, height=HEIGHT):
    """Generate video with simple face-like pattern"""
    num_frames = int(duration_sec * fps)
    frames = []

    for i in range(num_frames):
        # Skin-tone background
        frame = np.full((height, width, 3), (200, 180, 160), dtype=np.uint8)

        # Simple face features (circles for eyes, mouth)
        center_x = width // 2
        center_y = height // 2

        # Left eye
        cv2.circle(frame, (center_x - 80, center_y - 40), 20, (50, 50, 50), -1)

        # Right eye
        cv2.circle(frame, (center_x + 80, center_y - 40), 20, (50, 50, 50), -1)

        # Mouth (changes slightly each frame for "talking" effect)
        mouth_width = 100 + int(20 * np.sin(i * 0.5))
        cv2.ellipse(frame, (center_x, center_y + 60), (mouth_width, 20), 0, 0, 180, (100, 50, 50), -1)

        frames.append(frame)

    return frames

def save_video(filepath, frames, fps=FPS):
    """Save frames as video file"""
    if len(frames) == 0:
        raise ValueError("No frames to save")

    height, width = frames[0].shape[:2]
    writer = create_video_writer(filepath, fps, width, height)

    for frame in frames:
        writer.write(frame)

    writer.release()

def main():
    """Generate all test video files"""
    # Create output directory
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)

    print(f"Generating sample video files in: {OUTPUT_DIR}")
    print(f"Resolution: {WIDTH}x{HEIGHT} | FPS: {FPS}")
    print("-" * 60)

    # Test cases
    test_cases = [
        ("red_solid.mp4", generate_color_video(2.0, color=(255, 0, 0))),
        ("green_solid.mp4", generate_color_video(2.0, color=(0, 255, 0))),
        ("blue_solid.mp4", generate_color_video(2.0, color=(0, 0, 255))),
        ("gradient.mp4", generate_gradient_video(3.0)),
        ("moving_square.mp4", generate_moving_square(3.0)),
        ("noise.mp4", generate_noise_video(2.0)),
        ("face_like.mp4", generate_face_like_video(3.0)),
    ]

    for filename, frames in test_cases:
        filepath = os.path.join(OUTPUT_DIR, filename)

        # Save video file
        save_video(filepath, frames)

        # Get file info
        duration = len(frames) / FPS
        size_kb = os.path.getsize(filepath) / 1024

        print(f"✓ Created: {filename}")
        print(f"  Frames: {len(frames)} | Duration: {duration:.2f}s | Size: {size_kb:.1f} KB")

    print("-" * 60)
    print(f"Successfully created {len(test_cases)} test video files!")
    print(f"\nYou can test these files with the API:")
    print(f"  curl -X POST http://localhost:8000/predict/video \\")
    print(f"       -F \"file=@{OUTPUT_DIR}/face_like.mp4\"")

if __name__ == "__main__":
    main()
