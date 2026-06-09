from pydantic import BaseModel


class AssessmentStartRequest(BaseModel):
    prompt: str


class AssessmentSubmitRequest(BaseModel):
    assessment_id: str
    answers: dict[str, str]