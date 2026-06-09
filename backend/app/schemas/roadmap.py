from pydantic import BaseModel


class CompleteRoadmapStepRequest(BaseModel):
    step_id: str