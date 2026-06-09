from pydantic import BaseModel


class SubmitQuizRequest(BaseModel):
    quiz_id: str
    answers: dict[str, str]