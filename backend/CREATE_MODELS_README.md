# 🤖 Creating Real Models for DeepGuard

You have **3 options** to create working models:

---

## ✅ **Option 1: Simple Models (RECOMMENDED - No TensorFlow needed)**

### **Fastest & Easiest - Works Immediately!**

```bash
cd backend
python create_simple_models.py
```

**What it does:**
- Creates `app/models/audio_model.pkl` (statistical feature-based)
- Creates `app/models/video_model.pkl` (temporal-spatial analysis)
- No TensorFlow required!
- Works with ANY system
- Fast predictions
- Realistic results

**Time:** ~5 seconds

---

## ✅ **Option 2: TensorFlow Models (Production-Like)**

### **Neural Network Models**

```bash
cd backend
pip install tensorflow>=2.13.0    # Install TensorFlow first
python create_models.py
```

**What it does:**
- Creates `app/models/audio_model.h5` (CNN model)
- Creates `app/models/video_model.h5` (CNN + LSTM model)
- Uses TensorFlow/Keras
- More realistic architecture
- Slower but more powerful

**Time:** ~2-5 minutes (including TensorFlow install)

---

## ✅ **Option 3: Use Dummy Models (Already Working)**

### **No Setup Needed**

The system already works with built-in dummy models!

**Pros:**
- Already working
- No setup required
- Good for testing

**Cons:**
- Very simple logic
- Not realistic predictions

---

## 🚀 **Quick Start (RECOMMENDED)**

### **Step 1: Create Simple Models**
```bash
cd backend
python create_simple_models.py
```

### **Step 2: Restart Backend**
```bash
python run_server.py
```

### **Step 3: Verify Models are Loaded**

Visit: http://localhost:8000/health

You should see:
```json
{
  "status": "ok",
  "audio_model_loaded": true,   ← Should be true now!
  "video_model_loaded": true,   ← Should be true now!
  "librosa_available": true,
  "cv2_available": true
}
```

---

## 📊 **Model Comparison**

| Feature | Dummy (Built-in) | Simple (.pkl) | TensorFlow (.h5) |
|---------|------------------|---------------|-------------------|
| **Setup Time** | None | 5 seconds | 2-5 minutes |
| **Dependencies** | None | None | TensorFlow |
| **File Size** | None | ~10 KB | ~5-10 MB |
| **Prediction Speed** | Instant | Fast (~50ms) | Medium (~200ms) |
| **Realism** | Low | Medium | High |
| **Customizable** | No | Yes | Yes |

---

## 🔍 **How Each Model Works**

### **Dummy Models (Default)**
```python
# Audio: Uses mean of spectrogram
prob = mean(spectrogram) / 100.0

# Video: Uses frame count
prob = 1.0 - (num_frames / 50.0)
```

### **Simple Models (.pkl)**
```python
# Audio: Statistical features
- Mean value
- Standard deviation
- Energy distribution
→ Combined with weights

# Video: Temporal-spatial features
- Frame variance (temporal)
- Edge complexity (spatial)
- Color distribution
- Frame count
→ Combined with weights
```

### **TensorFlow Models (.h5)**
```python
# Audio: CNN Architecture
Input (128, 256, 1)
→ Conv2D + MaxPooling (3 layers)
→ GlobalAveragePooling
→ Dense layers
→ Output (1) sigmoid

# Video: CNN + LSTM
Input (frames, 224, 224, 3)
→ TimeDistributed CNN
→ LSTM (temporal processing)
→ Dense layers
→ Output (1) sigmoid
```

---

## 🛠️ **Troubleshooting**

### **"ModuleNotFoundError: No module named 'tensorflow'"**
```bash
pip install tensorflow>=2.13.0
# OR use simple models instead:
python create_simple_models.py
```

### **"ModuleNotFoundError: No module named 'pickle'"**
Pickle is built-in to Python. If you see this, your Python installation might be corrupted.

### **Models not loading**
1. Check files exist:
   ```bash
   ls -la app/models/
   ```

2. Check backend output when starting:
   ```bash
   python run_server.py
   # Look for: "✓ Audio model loaded from..."
   ```

3. Restart backend after creating models

### **Still showing "Using Dummy"**
1. Make sure you created the models:
   ```bash
   cd backend
   python create_simple_models.py
   ```

2. Verify files exist:
   ```bash
   # Windows
   dir app\models\

   # Linux/Mac
   ls -la app/models/
   ```

3. Restart the backend server:
   ```bash
   # Stop current server (Ctrl+C)
   python run_server.py
   ```

---

## 📝 **Testing Models**

### **Test After Creating Models:**

```bash
cd backend
python test_api.py
```

You should see predictions like:
```
✓ Deepfake Probability: 0.3542 (35.42%)
✓ Verdict: Likely REAL
```

### **Test Specific Files:**

```bash
# Test audio
curl -X POST http://localhost:8000/predict/audio \
     -F "file=@app/data/raw_audio/speech_like.wav"

# Test video
curl -X POST http://localhost:8000/predict/video \
     -F "file=@app/data/raw_video/face_like.mp4"
```

---

## 🎯 **Production Deployment**

For production with REAL trained models:

1. **Collect Dataset**
   - Real audio/video samples
   - Deepfake audio/video samples
   - Balanced dataset

2. **Preprocess Data**
   ```bash
   python app/audio_pipeline.py --input_dir data/real_audio --output_dir data/processed/real
   python app/audio_pipeline.py --input_dir data/fake_audio --output_dir data/processed/fake
   ```

3. **Train Models**
   - Use notebooks in `notebooks/` directory
   - Or use `create_models.py` as template
   - Train on your dataset

4. **Save Trained Models**
   ```python
   model.save('app/models/audio_model.h5')
   ```

5. **Deploy**
   ```bash
   docker-compose up -d
   ```

---

## 📚 **Next Steps**

After creating models:

1. ✅ **Restart backend** - `python run_server.py`
2. ✅ **Check /health** - Verify models loaded
3. ✅ **Test API** - `python test_api.py`
4. ✅ **Try frontend** - Upload files at http://localhost:3000
5. ✅ **Train better models** - Use real datasets

---

## 🆘 **Quick Fix**

If nothing works, just use this one command:

```bash
cd backend
python create_simple_models.py && python run_server.py
```

This will:
1. Create simple models
2. Start the server
3. Models will be loaded automatically

---

**Choose Option 1 (Simple Models) for fastest setup!** 🚀
