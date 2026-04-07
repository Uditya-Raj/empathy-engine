const API_BASE = "http://localhost:8000";

const textInput = document.getElementById("text-input");
const charCount = document.getElementById("char-count");
const generateBtn = document.getElementById("generate-btn");
const resultSection = document.getElementById("result-section");
const emotionDot = document.getElementById("emotion-dot");
const emotionLabel = document.getElementById("emotion-label");
const intensityFill = document.getElementById("intensity-fill");
const intensityValue = document.getElementById("intensity-value");
const voiceParams = document.getElementById("voice-params");
const audioPlayer = document.getElementById("audio-player");
const errorMessage = document.getElementById("error-message");

const EMOTION_COLORS = {
  happy: "var(--happy)",
  frustrated: "var(--frustrated)",
  neutral: "var(--neutral)",
};

textInput.addEventListener("input", () => {
  charCount.textContent = textInput.value.length;
});

generateBtn.addEventListener("click", handleGenerate);

textInput.addEventListener("keydown", (e) => {
  if (e.ctrlKey && e.key === "Enter") handleGenerate();
});

async function handleGenerate() {
  const text = textInput.value.trim();
  if (!text) {
    showError("Please enter some text first.");
    return;
  }

  hideError();
  setLoading(true);

  try {
    const res = await fetch(`${API_BASE}/speak`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });

    if (!res.ok) {
      const detail = await res.json().catch(() => null);
      throw new Error(detail?.detail || `Server error (${res.status})`);
    }

    const data = await res.json();
    renderResult(data);
  } catch (err) {
    showError(err.message || "Something went wrong. Is the backend running?");
    resultSection.classList.add("hidden");
  } finally {
    setLoading(false);
  }
}

function renderResult(data) {
  const { emotion, intensity, voice_config, audio_url } = data;

  emotionDot.className = `emotion-dot ${emotion}`;
  emotionLabel.textContent = emotion;

  const pct = Math.round(intensity * 100);
  intensityFill.style.width = `${pct}%`;
  intensityFill.style.background = EMOTION_COLORS[emotion];
  intensityValue.textContent = intensity.toFixed(2);

  voiceParams.innerHTML = [
    chip("Rate", `${voice_config.rate} wpm`),
    chip("Volume", `${(voice_config.volume * 100).toFixed(0)}%`),
    chip("Pitch", `${voice_config.pitch_shift > 0 ? "+" : ""}${voice_config.pitch_shift.toFixed(0)}%`),
  ].join("");

  const fullUrl = `${API_BASE}${audio_url}`;
  audioPlayer.src = fullUrl;
  audioPlayer.load();
  audioPlayer.play().catch(() => {});

  resultSection.classList.remove("hidden");
}

function chip(label, value) {
  return `<span class="param-chip"><strong>${label}:</strong> ${value}</span>`;
}

function setLoading(on) {
  generateBtn.disabled = on;
  generateBtn.innerHTML = on
    ? '<span class="spinner"></span>Generating...'
    : "Generate Voice";
}

function showError(msg) {
  errorMessage.textContent = msg;
  errorMessage.classList.remove("hidden");
}

function hideError() {
  errorMessage.classList.add("hidden");
}
