from fastapi import APIRouter

from app.api.v1.health import router as health_router
from app.api.v1.career import router as career_router
from app.api.v1.auth import router as auth_router
from app.api.v1.roadmap import router as roadmap_router
from app.api.v1.quiz import router as quiz_router
from app.api.v1.study import router as study_router
from app.api.v1.interview import router as interview_router
from app.api.v1.speech import router as speech_router


api_router = APIRouter(prefix="/api/v1")

api_router.include_router(health_router)
api_router.include_router(career_router)
api_router.include_router(auth_router)
api_router.include_router(roadmap_router)
api_router.include_router(quiz_router)
api_router.include_router(study_router)
api_router.include_router(interview_router)
api_router.include_router(speech_router)