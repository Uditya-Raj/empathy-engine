import uuid
import threading
from pathlib import Path

import pyttsx3

from backend.models import VoiceConfig

AUDIO_DIR = Path(__file__).resolve().parent.parent / "audio"
AUDIO_DIR.mkdir(exist_ok=True)

_lock = threading.Lock()


class TTSEngine:
    """Wrapper around pyttsx3 that applies emotional voice configs.

    pyttsx3 relies on COM (SAPI5) on Windows which requires each call
    to initialise and tear down its own engine instance from the same
    thread.  We serialise access with a module-level lock to avoid
    concurrent COM conflicts.
    """

    def synthesize(self, text: str, config: VoiceConfig) -> str:
        """Generate a .wav file with the given voice configuration.

        Returns the filename (not the full path) so the API can build
        a proper URL for the client.
        """
        filename = f"{uuid.uuid4().hex}.wav"
        filepath = str(AUDIO_DIR / filename)

        with _lock:
            engine = pyttsx3.init()

            engine.setProperty("rate", config.rate)
            engine.setProperty("volume", config.volume)

            # pyttsx3's SAPI5 driver on Windows does not expose a pitch
            # property directly. We approximate a pitch shift by nudging
            # the rate slightly in the direction of the desired shift.
            if config.pitch_shift != 0:
                rate_nudge = int(config.pitch_shift * 0.3)
                current_rate = engine.getProperty("rate")
                engine.setProperty("rate", current_rate + rate_nudge)

            engine.save_to_file(text, filepath)
            engine.runAndWait()
            engine.stop()

        return filename
