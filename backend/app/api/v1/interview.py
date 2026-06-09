from fastapi import APIRouter, Depends, HTTPException

from app.dependencies.auth import (
    get_current_user
)

from app.schemas.interview import (
    InterviewStartRequest,
    InterviewAnswerRequest,
    InterviewEndRequest,
)

from app.services.interview_service import (
    InterviewService
)

router = APIRouter(
    prefix="/interview",
    tags=["Interview"],
)

@router.post("/start")
async def start_interview(
    payload:
        InterviewStartRequest,

    uid=Depends(
        get_current_user
    ),
):

    return InterviewService.start(
        uid,
        payload.career,
        payload.skill,
    )

@router.post("/answer")
async def answer(
    payload:
        InterviewAnswerRequest,

    uid=Depends(
        get_current_user
    ),
):

    return InterviewService.answer(
        uid,
        payload.interview_id,
        payload.transcript,
    )

@router.post("/end")
async def end(
    payload:
        InterviewEndRequest,

    uid=Depends(
        get_current_user
    ),
):

    return InterviewService.end(
        uid,
        payload.interview_id,
    )


@router.get(
    "/sessions/{interview_id}"
)
async def get_session(
    interview_id: str,
    uid=Depends(
        get_current_user
    ),
):

    try:

        return (
            InterviewService
            .get_session(
                uid,
                interview_id,
            )
        )

    except PermissionError as e:

        raise HTTPException(
            status_code=403,
            detail=str(e),
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e),
        )

@router.get(
    "/reports/{interview_id}"
)
async def get_report(
    interview_id: str,
    uid=Depends(
        get_current_user
    ),
):

    try:

        return (
            InterviewService
            .get_report(
                uid,
                interview_id,
            )
        )

    except PermissionError as e:

        raise HTTPException(
            status_code=403,
            detail=str(e),
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e),
        )