from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from app.dependencies.auth import (
    get_current_user,
)

from app.repositories.roadmap_repository import (
    RoadmapRepository,
)
from app.schemas.roadmap import (
    CompleteRoadmapStepRequest,
)
from app.services.roadmap_service import (
    RoadmapService
)

router = APIRouter(
    prefix="/roadmap",
    tags=["Roadmap"],
)


@router.get("")
async def get_roadmap(
    uid: str = Depends(
        get_current_user
    ),
):

    roadmap = RoadmapRepository.get(
        uid
    )

    if not roadmap:
        raise HTTPException(
            404,
            "Roadmap not found",
        )

    return roadmap



@router.post("/complete")
async def complete_step(
    payload:
        CompleteRoadmapStepRequest,

    uid=Depends(
        get_current_user
    ),
):

    return (
        RoadmapService.complete_step(
            uid,
            payload.step_id,
        )
    )