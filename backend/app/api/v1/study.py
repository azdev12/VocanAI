from fastapi import APIRouter
from fastapi import Depends

from app.dependencies.auth import (
    get_current_user
)

from app.schemas.study import (
    StudyStartRequest,
    StudyChatRequest,
    StudyRequizRequest,
)

from app.services.study_service import (
    StudyService
)

router = APIRouter(
    prefix="/study",
    tags=["Study"],
)

@router.post("/start")
async def start_study(
    payload: StudyStartRequest,
    uid=Depends(
        get_current_user
    ),
):

    return (
        StudyService.start_session(
            uid,
            payload.skill,
            payload.weak_topics,
        )
    )

@router.post("/chat")
async def chat(
    payload: StudyChatRequest,
    uid=Depends(
        get_current_user
    ),
):

    return (
        StudyService.chat(
            uid,
            payload.session_id,
            payload.message,
        )
    )

@router.post("/requiz")
async def requiz(
    payload: StudyRequizRequest,
    uid=Depends(
        get_current_user
    ),
):

    return (
        StudyService.requiz(
            uid,
            payload.session_id,
        )
    )

