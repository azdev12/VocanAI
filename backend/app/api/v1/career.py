from fastapi import APIRouter
from fastapi import Depends

from app.dependencies.auth import (
    get_current_user,
)

from app.schemas.career import (
    AssessmentStartRequest,
    AssessmentSubmitRequest,
)

from app.services.career_service import (
    CareerService,
)

router = APIRouter(
    prefix="/career",
    tags=["Career"],
)


from fastapi import HTTPException


@router.get("/profile")
async def get_profile(
    uid: str = Depends(
        get_current_user
    ),
):

    profile = CareerService.get_profile(
        uid
    )

    if not profile:
        raise HTTPException(
            404,
            "Career profile not found",
        )

    return profile

@router.post("/assessment/start")
async def start_assessment(
    payload: AssessmentStartRequest,
    uid: str = Depends(
        get_current_user
    ),
):

    return CareerService.start_assessment(
        payload.prompt
    )


@router.post("/assessment/submit")
async def submit_assessment(
    payload: AssessmentSubmitRequest,
    uid: str = Depends(
        get_current_user
    ),
):

    return CareerService.submit_assessment(
        uid=uid,
        assessment_id=payload.assessment_id,
        answers=payload.answers,
    )