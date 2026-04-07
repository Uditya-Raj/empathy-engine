from backend.models import Emotion, VoiceConfig


def get_voice_config(emotion: Emotion, intensity: float) -> VoiceConfig:
    """Map an emotion and its intensity to TTS voice parameters.

    Pitch shift is expressed as a percentage offset from the engine default.
    pyttsx3 does not expose a direct pitch property on all drivers, so
    the caller may need to approximate the shift via rate/volume tricks.
    """
    if emotion == Emotion.HAPPY:
        return VoiceConfig(
            rate=int(180 + intensity * 40),
            volume=1.0,
            pitch_shift=20.0,
        )

    if emotion == Emotion.FRUSTRATED:
        return VoiceConfig(
            rate=int(120 - intensity * 20),
            volume=0.8,
            pitch_shift=-20.0,
        )

    # Neutral
    return VoiceConfig(
        rate=150,
        volume=0.9,
        pitch_shift=0.0,
    )
