from fastapi import APIRouter

from app.schemas.speech import (
    TTSRequest,
    STTRequest,
)

from app.services.speech_service import (
    SpeechService,
)

router = APIRouter(
    prefix="/speech",
    tags=["Speech"],
)

@router.post("/tts")
async def tts(
    payload: TTSRequest,
):

    return SpeechService.tts(
        payload.transcript,
        payload.voice,
    )

@router.post("/stt")
async def stt(
    payload: STTRequest,
):

    return SpeechService.stt(
        payload.audio
    )
