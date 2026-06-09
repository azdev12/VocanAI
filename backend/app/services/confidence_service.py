from app.services.gemini_service import (
    generate_json
)


class ConfidenceService:

    @staticmethod
    def score(
        transcript: str,
    ):

        result = generate_json(
            f"""
Evaluate STT quality.

Transcript:
{transcript}

Return ONLY:

{{
    "confidence": 0
}}

Rules:

1. Do not fix transcript.
2. Do not rewrite transcript.
3. Only estimate likelihood that
   transcript is accurate.
4. 0-100 integer.
"""
        )

        return int(
            result["confidence"]
        )