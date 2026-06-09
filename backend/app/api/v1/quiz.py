from fastapi import Depends
from fastapi.routing import APIRouter

from app.dependencies.auth import get_current_user
from app.schemas.quiz import SubmitQuizRequest
from app.services.quiz_service import QuizService

router = APIRouter(
    prefix="/quiz",
    tags=["Quiz"],
)

@router.get("/{quiz_id}")
async def get_quiz(
    quiz_id: str,
    uid=Depends(get_current_user),):

    return QuizService.get_quiz(
        uid,
        quiz_id,
    )

@router.post("/submit")
async def submit_quiz(
    payload: SubmitQuizRequest,
    uid=Depends(
        get_current_user
    ),
):

    return (
        QuizService.submit_quiz(
            uid,
            payload.quiz_id,
            payload.answers,
        )
    )