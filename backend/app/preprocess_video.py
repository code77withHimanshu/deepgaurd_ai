#!/usr/bin/env python3
"""
Preprocess video files into frame arrays for DeepGuard.
Extracts frames, resizes to 224x224, and saves as .npy files.
"""

import os
import argparse
import glob
import numpy as np
import cv2
from pathlib import Path

TARGET_SIZE = (224, 224)  # Standard size for many CNN models
MAX_FRAMES = 30  # Maximum frames to extract per video
FPS_SAMPLE = None  # If None, sample all frames; otherwise sample at this FPS

def extract_frames(video_path, max_frames=MAX_FRAMES, target_size=TARGET_SIZE):
    """
    Extract frames from video file

    Args:
        video_path: Path to video file
        max_frames: Maximum number of frames to extract
        target_size: Tuple (width, height) to resize frames to

    Returns:
        numpy array of shape (num_frames, height, width, 3)
    """
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError(f"Could not open video file: {video_path}")

    frames = []
    frame_count = 0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    # Calculate frame skip for even sampling
    if total_frames > max_frames:
        frame_skip = total_frames // max_frames
    else:
        frame_skip = 1

    current_frame = 0

    while cap.isOpened() and frame_count < max_frames:
        ret, frame = cap.read()

        if not ret:
            break

        # Sample frames evenly
        if current_frame % frame_skip == 0:
            # Resize frame
            frame = cv2.resize(frame, target_size)

            # Convert BGR to RGB (cv2 uses BGR by default)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Normalize to [0, 1] range
            frame = frame.astype(np.float32) / 255.0

            frames.append(frame)
            frame_count += 1

        current_frame += 1

    cap.release()

    if len(frames) == 0:
        raise ValueError(f"No frames extracted from video: {video_path}")

    return np.array(frames)


def save_video_frames(video_path, output_path, max_frames=MAX_FRAMES):
    """
    Extract frames from video and save as .npy file

    Args:
        video_path: Path to input video file
        output_path: Path to output .npy file
        max_frames: Maximum number of frames to extract
    """
    print(f"Processing: {video_path}")

    frames = extract_frames(video_path, max_frames=max_frames)

    print(f"  Extracted {len(frames)} frames with shape {frames.shape}")

    # Save as numpy array
    np.save(output_path, frames)

    print(f"  Saved to: {output_path}")


def main(input_dir, output_dir, max_frames=MAX_FRAMES):
    """
    Process all video files in input directory

    Args:
        input_dir: Directory containing video files
        output_dir: Directory to save .npy files
        max_frames: Maximum frames to extract per video
    """
    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    # Supported video formats
    video_extensions = ['*.mp4', '*.MP4', '*.avi', '*.AVI', '*.mov', '*.MOV']

    video_files = []
    for ext in video_extensions:
        video_files.extend(glob.glob(os.path.join(input_dir, ext)))

    if len(video_files) == 0:
        print(f"No video files found in {input_dir}")
        return

    print(f"Found {len(video_files)} video files")
    print(f"Output directory: {output_dir}")
    print(f"Max frames per video: {max_frames}")
    print("-" * 60)

    for video_path in video_files:
        try:
            # Generate output filename
            base_name = os.path.splitext(os.path.basename(video_path))[0]
            output_path = os.path.join(output_dir, f"{base_name}.npy")

            # Process video
            save_video_frames(video_path, output_path, max_frames=max_frames)

        except Exception as e:
            print(f"  ERROR processing {video_path}: {str(e)}")
            continue

    print("-" * 60)
    print("Processing complete!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Preprocess video files for DeepGuard deepfake detection"
    )
    parser.add_argument(
        "--input_dir",
        required=True,
        help="Directory containing video files (.mp4, .avi, .mov)"
    )
    parser.add_argument(
        "--output_dir",
        required=True,
        help="Directory to save processed .npy files"
    )
    parser.add_argument(
        "--max_frames",
        type=int,
        default=MAX_FRAMES,
        help=f"Maximum frames to extract per video (default: {MAX_FRAMES})"
    )

    args = parser.parse_args()

    main(args.input_dir, args.output_dir, args.max_frames)
