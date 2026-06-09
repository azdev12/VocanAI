import uuid
import base64

from app.providers.whisper_provider import (
    WhisperProvider,
)

from app.providers.kokoro_provider import (
    KokoroProvider,
)

from app.services.confidence_service import (
    ConfidenceService,
)

class SpeechService:

    tts_provider = (
        KokoroProvider()
    )

    stt_provider = (
        WhisperProvider()
    )

    @classmethod
    def tts(
        cls,
        transcript: str,
        voice: str | None,
    ):

        task_id = (
            f"tts_{uuid.uuid4().hex[:12]}"
        )

        try:

            audio_bytes = (
                cls.tts_provider
                .synthesize(
                    transcript,
                    voice,
                )
            )

            return {
                "status": 200,
                "task_id": task_id,
                "audio":
                    base64.b64encode(
                        audio_bytes
                    ).decode(),
            }

        except Exception as e:

            return {
                "status": 500,
                "task_id": task_id,
                "error": str(e),
            }
        
    @classmethod
    def stt(
        cls,
        audio: str,
    ):

        task_id = (
            f"stt_{uuid.uuid4().hex[:12]}"
        )

        try:

            audio_bytes = (
                base64.b64decode(audio)
            )

            result = (
                cls.stt_provider
                .transcribe(
                    audio_bytes
                )
            )

            transcript = (
                result["transcript"]
            )

            confidence = (
                ConfidenceService
                .score(
                    transcript
                )
            )

            return {
                "status": 200,
                "task_id": task_id,
                "transcript":
                    transcript,

                "confidence":
                    confidence,
            }

        except Exception as e:

            msg = str(e)

            if (
                "quota" in msg.lower()
                or
                "rate limit" in msg.lower()
            ):
                msg = (
                    "Change HF API key Immediately."
                )

            return {
                "status": 500,
                "task_id": task_id,
                "error": msg,
            }