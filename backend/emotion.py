import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

from backend.models import Emotion, EmotionResult

nltk.download("vader_lexicon", quiet=True)


class EmotionDetector:
    """Detects emotion from text using VADER sentiment analysis."""

    HAPPY_THRESHOLD = 0.5
    FRUSTRATED_THRESHOLD = -0.5

    def __init__(self) -> None:
        self._analyzer = SentimentIntensityAnalyzer()

    def detect(self, text: str) -> EmotionResult:
        scores = self._analyzer.polarity_scores(text)
        compound = scores["compound"]

        if compound >= self.HAPPY_THRESHOLD:
            emotion = Emotion.HAPPY
        elif compound <= self.FRUSTRATED_THRESHOLD:
            emotion = Emotion.FRUSTRATED
        else:
            emotion = Emotion.NEUTRAL

        return EmotionResult(
            emotion=emotion,
            intensity=round(abs(compound), 4),
            compound_score=round(compound, 4),
        )
