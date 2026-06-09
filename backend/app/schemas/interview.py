from pydantic import BaseModel


class InterviewStartRequest(BaseModel):
    career: str
    skill: str


class InterviewAnswerRequest(BaseModel):
    interview_id: str
    text: str | None = None
    transcript: str


class InterviewEndRequest(BaseModel):
    interview_id: str