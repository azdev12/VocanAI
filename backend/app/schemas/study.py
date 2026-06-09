from pydantic import BaseModel


class StudyStartRequest(BaseModel):
    skill: str
    weak_topics: list[str]


class StudyChatRequest(BaseModel):
    session_id: str
    message: str


class StudyRequizRequest(BaseModel):
    session_id: str