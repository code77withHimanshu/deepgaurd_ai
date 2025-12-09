// Configuration
const API_BASE_URL = 'http://localhost:8000';

// Global state
let selectedAudioFile = null;
let selectedVideoFile = null;

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    checkHealth();
});

// Health Check Function
async function checkHealth() {
    const statusBox = document.getElementById('healthStatus');
    statusBox.innerHTML = '<p>Checking system status...</p>';

    try {
        const response = await fetch(`${API_BASE_URL}/health`);

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();

        let statusHTML = `
            <div class="status-item">
                <span class="status-label">API Status:</span>
                <span class="status-value status-ok">${data.status.toUpperCase()}</span>
            </div>
            <div class="status-item">
                <span class="status-label">Audio Model:</span>
                <span class="status-value ${data.audio_model_loaded ? 'status-ok' : 'status-error'}">
                    ${data.audio_model_loaded ? 'Loaded' : 'Not Loaded (Using Dummy)'}
                </span>
            </div>
            <div class="status-item">
                <span class="status-label">Video Model:</span>
                <span class="status-value ${data.video_model_loaded ? 'status-ok' : 'status-error'}">
                    ${data.video_model_loaded ? 'Loaded' : 'Not Loaded (Using Dummy)'}
                </span>
            </div>
            <div class="status-item">
                <span class="status-label">Librosa (Audio Processing):</span>
                <span class="status-value ${data.librosa_available ? 'status-ok' : 'status-error'}">
                    ${data.librosa_available ? 'Available' : 'Not Available'}
                </span>
            </div>
            <div class="status-item">
                <span class="status-label">OpenCV (Video Processing):</span>
                <span class="status-value ${data.cv2_available ? 'status-ok' : 'status-error'}">
                    ${data.cv2_available ? 'Available' : 'Not Available'}
                </span>
            </div>
        `;

        statusBox.innerHTML = statusHTML;

    } catch (error) {
        statusBox.innerHTML = `
            <p style="color: #dc3545;">
                ❌ Error: Could not connect to API server.<br>
                Make sure the backend is running on ${API_BASE_URL}
            </p>
        `;
        console.error('Health check failed:', error);
    }
}

function handleAudioFileSelect(event) {
    const file = event.target.files[0];
    const fileNameDisplay = document.getElementById('audioFileName');

    if (file) {
        selectedAudioFile = file;
        fileNameDisplay.textContent = file.name;
        document.getElementById('audioResult').classList.add('hidden');
        document.getElementById('audioError').classList.add('hidden');
    }
}

function handleVideoFileSelect(event) {
    const file = event.target.files[0];
    const fileNameDisplay = document.getElementById('videoFileName');

    if (file) {
        selectedVideoFile = file;
        fileNameDisplay.textContent = file.name;
        document.getElementById('videoResult').classList.add('hidden');
        document.getElementById('videoError').classList.add('hidden');
    }
}

async function predictAudio() {
    if (!selectedAudioFile) {
        showError('audioError', 'Please select an audio file first');
        return;
    }

    document.getElementById('audioResult').classList.add('hidden');
    document.getElementById('audioError').classList.add('hidden');

    const btn = document.getElementById('audioBtn');
    const originalText = btn.textContent;
    btn.disabled = true;
    btn.innerHTML = '<span class="loading"></span> Analyzing...';

    try {
        const formData = new FormData();
        formData.append('file', selectedAudioFile);

        const response = await fetch(`${API_BASE_URL}/predict/audio`, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        displayAudioResult(data.deepfake_prob);

    } catch (error) {
        showError('audioError', error.message);
        console.error('Audio prediction failed:', error);
    } finally {
        btn.disabled = false;
        btn.textContent = originalText;
    }
}

async function predictVideo() {
    if (!selectedVideoFile) {
        showError('videoError', 'Please select a video file first');
        return;
    }

    document.getElementById('videoResult').classList.add('hidden');
    document.getElementById('videoError').classList.add('hidden');

    const btn = document.getElementById('videoBtn');
    const originalText = btn.textContent;
    btn.disabled = true;
    btn.innerHTML = '<span class="loading"></span> Analyzing...';

    try {
        const formData = new FormData();
        formData.append('file', selectedVideoFile);

        const response = await fetch(`${API_BASE_URL}/predict/video`, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        displayVideoResult(data.deepfake_prob);

    } catch (error) {
        showError('videoError', error.message);
        console.error('Video prediction failed:', error);
    } finally {
        btn.disabled = false;
        btn.textContent = originalText;
    }
}

function displayAudioResult(probability) {
    const resultBox = document.getElementById('audioResult');
    const probBar = document.getElementById('audioProbBar');
    const probValue = document.getElementById('audioProbValue');
    const verdict = document.getElementById('audioVerdict');

    const percentage = (probability * 100).toFixed(2);
    probBar.style.width = `${percentage}%`;
    probValue.textContent = `${percentage}%`;

    let verdictText, verdictClass;
    if (probability < 0.3) {
        verdictText = '✅ Likely REAL';
        verdictClass = 'verdict-real';
    } else if (probability < 0.7) {
        verdictText = '⚠️ UNCERTAIN - Further analysis recommended';
        verdictClass = 'verdict-uncertain';
    } else {
        verdictText = '🚨 Likely DEEPFAKE';
        verdictClass = 'verdict-fake';
    }

    verdict.textContent = verdictText;
    verdict.className = `verdict ${verdictClass}`;
    resultBox.classList.remove('hidden');
}

function displayVideoResult(probability) {
    const resultBox = document.getElementById('videoResult');
    const probBar = document.getElementById('videoProbBar');
    const probValue = document.getElementById('videoProbValue');
    const verdict = document.getElementById('videoVerdict');

    const percentage = (probability * 100).toFixed(2);
    probBar.style.width = `${percentage}%`;
    probValue.textContent = `${percentage}%`;

    let verdictText, verdictClass;
    if (probability < 0.3) {
        verdictText = '✅ Likely REAL';
        verdictClass = 'verdict-real';
    } else if (probability < 0.7) {
        verdictText = '⚠️ UNCERTAIN - Further analysis recommended';
        verdictClass = 'verdict-uncertain';
    } else {
        verdictText = '🚨 Likely DEEPFAKE';
        verdictClass = 'verdict-fake';
    }

    verdict.textContent = verdictText;
    verdict.className = `verdict ${verdictClass}`;
    resultBox.classList.remove('hidden');
}

function showError(elementId, message) {
    const errorBox = document.getElementById(elementId);
    errorBox.innerHTML = `<strong>Error:</strong> ${message}`;
    errorBox.classList.remove('hidden');
}
