from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional


class Emotion(str, Enum):
    HAPPY = "happy"
    FRUSTRATED = "frustrated"
    NEUTRAL = "neutral"


class SpeakRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000, description="Text to convert to speech")


class EmotionResult(BaseModel):
    emotion: Emotion
    intensity: float = Field(..., ge=0.0, le=1.0)
    compound_score: float


class VoiceConfig(BaseModel):
    rate: int
    volume: float = Field(..., ge=0.0, le=1.0)
    pitch_shift: float


class SpeakResponse(BaseModel):
    text: str
    emotion: Emotion
    intensity: float
    voice_config: VoiceConfig
    audio_url: str
