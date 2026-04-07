# Empathy Engine

A full-stack application that converts text into emotionally expressive speech. It detects the emotional tone of your input using VADER sentiment analysis and generates audio with pitch, rate, and volume modulated to match the detected emotion.

## Features

- **Emotion Detection** -- VADER-based sentiment analysis classifies input as *happy*, *frustrated*, or *neutral* with a continuous intensity score.
- **Expressive TTS** -- pyttsx3 generates `.wav` audio with rate, volume, and approximate pitch adjustments driven by the detected emotion.
- **Modern Web UI** -- Dark-themed single-page interface with real-time emotion indicators, intensity bar, voice parameter chips, and embedded audio playback.
- **Fully Offline** -- No paid APIs or cloud services required.

## Emotion-to-Voice Mapping

| Emotion     | Rate (wpm)            | Pitch Shift | Volume |
|-------------|-----------------------|-------------|--------|
| Happy       | 180 + intensity × 40  | +20 %       | 1.0    |
| Frustrated  | 120 − intensity × 20  | −20 %       | 0.8    |
| Neutral     | 150                   | 0 %         | 0.9    |

**Emotion classification thresholds** (VADER compound score):

| Compound Score | Emotion     |
|----------------|-------------|
| >= 0.5         | Happy       |
| <= -0.5        | Frustrated  |
| else           | Neutral     |

Intensity is the absolute value of the compound score (0--1).

## Project Structure

```
empathy-engine/
├── backend/
│   ├── __init__.py
│   ├── main.py          # FastAPI server
│   ├── emotion.py        # VADER emotion detector
│   ├── tts_engine.py     # pyttsx3 wrapper
│   ├── models.py         # Pydantic schemas
│   └── utils.py          # Voice config mapping
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── script.js
├── audio/                # Generated .wav files (auto-created)
├── requirements.txt
└── README.md
```

## Setup

### Prerequisites

- Python 3.9+
- A working audio subsystem (Windows SAPI5 / Linux espeak / macOS NSSpeechSynthesizer)

### Install Dependencies

```bash
pip install -r requirements.txt
```

NLTK's VADER lexicon is downloaded automatically on first run.

## Running

### 1. Start the Backend

From the project root directory:

```bash
uvicorn backend.main:app --reload
```

The API will be available at **http://localhost:8000**.

### 2. Open the Frontend

Open `frontend/index.html` directly in your browser, or serve it with any static file server.

## API Reference

### `POST /speak`

Generate emotionally expressive speech from text.

**Request:**

```json
{
  "text": "I'm so excited about this project!"
}
```

**Response:**

```json
{
  "text": "I'm so excited about this project!",
  "emotion": "happy",
  "intensity": 0.6996,
  "voice_config": {
    "rate": 207,
    "volume": 1.0,
    "pitch_shift": 20.0
  },
  "audio_url": "/audio/abc123.wav"
}
```

### `GET /audio/{filename}`

Stream a generated `.wav` file.

### `GET /health`

Health check -- returns `{"status": "ok"}`.

## License

MIT
