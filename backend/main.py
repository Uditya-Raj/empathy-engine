from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from backend.emotion import EmotionDetector
from backend.models import SpeakRequest, SpeakResponse
from backend.tts_engine import TTSEngine, AUDIO_DIR
from backend.utils import get_voice_config

app = FastAPI(
    title="Empathy Engine",
    description="Convert text into emotionally expressive speech",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

emotion_detector = EmotionDetector()
tts = TTSEngine()


@app.post("/speak", response_model=SpeakResponse)
def speak(request: SpeakRequest):
    """Analyse emotion, generate expressive TTS audio, and return metadata.

    This is a sync endpoint so FastAPI runs it in a threadpool,
    preventing pyttsx3's blocking runAndWait() from stalling the loop.
    """
    result = emotion_detector.detect(request.text)
    voice_config = get_voice_config(result.emotion, result.intensity)

    try:
        filename = tts.synthesize(request.text, voice_config)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"TTS synthesis failed: {exc}")

    return SpeakResponse(
        text=request.text,
        emotion=result.emotion,
        intensity=result.intensity,
        voice_config=voice_config,
        audio_url=f"/audio/{filename}",
    )


@app.get("/audio/{filename}")
def get_audio(filename: str):
    """Serve a generated .wav file."""
    filepath = AUDIO_DIR / filename
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="Audio file not found")
    return FileResponse(str(filepath), media_type="audio/wav", filename=filename)


@app.get("/health")
def health():
    return {"status": "ok"}
