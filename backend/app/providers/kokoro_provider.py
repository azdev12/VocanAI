import requests

from app.core.config import settings

from app.providers.tts_provider import (
    TTSProvider,
)


class KokoroProvider(
    TTSProvider
):

    MODEL = (
        "hexgrad/Kokoro-82M"
    )

    URL = (
        "https://api-inference.huggingface.co/models/"
        + MODEL
    )

    def synthesize(
        self,
        text: str,
        voice: str | None,
    ):

        payload = {
            "inputs": text
        }

        if voice:
            payload["voice"] = voice

        response = requests.post(
            self.URL,
            headers={
                "Authorization":
                    f"Bearer {settings.HUGGING_FACE_API_KEY}"
            },
            json=payload,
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

        return response.content