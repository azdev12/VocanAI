import requests

from app.core.config import settings

from app.providers.stt_provider import (
    STTProvider,
)


class WhisperProvider(
    STTProvider
):

    MODEL = (
        "openai/whisper-large-v3-turbo"
    )

    URL = (
        "https://api-inference.huggingface.co/models/"
        + MODEL
    )

    def transcribe(
        self,
        audio_bytes: bytes,
    ):

        response = requests.post(
            self.URL,
            headers={
                "Authorization":
                    f"Bearer {settings.HUGGING_FACE_API_KEY}"
            },
            data=audio_bytes,
            timeout=120,
        )

        if response.status_code == 429:
            raise RuntimeError(
                "Change HF API key Immediately."
            )

        if response.status_code >= 400:
            raise RuntimeError(
                response.text
            )

        result = response.json()

        return {
            "transcript":
                result["text"]
        }