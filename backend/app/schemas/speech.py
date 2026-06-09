from pydantic import BaseModel


class TTSRequest(BaseModel):
    transcript: str
    voice: str | None = None


class STTRequest(BaseModel):
    audio: str