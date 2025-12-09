#!/usr/bin/env python3
"""
Preprocess audio files into mel-spectrograms for DeepGuard.
Saves .npy files that can be used for model training or inference.
"""

import os
import argparse
import glob
import numpy as np
import librosa
from pathlib import Path

SR = 16000      # target sample rate
N_MELS = 128    # number of mel bands
N_FFT = 1024
HOP = 256
MAX_FRAMES = 256  # time frames

def save_mel(path_in, path_out):
    y, _ = librosa.load(path_in, sr=SR)
    y, _ = librosa.effects.trim(y, top_db=30)
    mel = librosa.feature.melspectrogram(y, sr=SR, n_mels=N_MELS, n_fft=N_FFT, hop_length=HOP)
    mel_db = librosa.power_to_db(mel, ref=np.max)

    # pad or truncate to MAX_FRAMES
    if mel_db.shape[1] < MAX_FRAMES:
        pad = MAX_FRAMES - mel_db.shape[1]
        mel_db = np.pad(mel_db, ((0,0),(0,pad)), mode='constant')
    else:
        mel_db = mel_db[:, :MAX_FRAMES]

    np.save(path_out, mel_db.astype(np.float32))
    print(f"Saved {path_out}")

def main(input_dir, output_dir):
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    for f in glob.glob(os.path.join(input_dir, "*.wav")):
        name = os.path.splitext(os.path.basename(f))[0]
        out_path = os.path.join(output_dir, f"{name}.npy")
        save_mel(f, out_path)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input_dir", required=True, help="Folder with .wav files")
    parser.add_argument("--output_dir", required=True, help="Folder to save .npy files")
    args = parser.parse_args()
    main(args.input_dir, args.output_dir)
