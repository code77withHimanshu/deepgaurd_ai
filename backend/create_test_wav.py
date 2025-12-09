import numpy as np
import soundfile as sf
import os

os.makedirs("app/data/raw_audio", exist_ok=True)

# 1-second silent audio at 16kHz
sr = 16000
y = np.zeros(sr, dtype=np.float32)
sf.write("app/data/raw_audio/sample1.wav", y, sr)

print("sample1.wav created successfully!")
