import uuid

from app.services.gemini_service import generate_json

from datetime import datetime

from app.repositories.career_repository import (
    CareerRepository,
)

from app.repositories.roadmap_repository import (
    RoadmapRepository,
)


class CareerService:

    @staticmethod
    def get_profile(uid: str):

        profile = CareerRepository.get(
            uid
        )

        if not profile:
            return None

        return profile

    @staticmethod
    def start_assessment(prompt: str):

        gemini_prompt = f"""
You are a career assessment generator.

User Prompt:
{prompt}

Generate exactly 10 multiple choice career assessment questions.

Response JSON:

{{
  "questions": [
    {{
      "id": "q1",
      "question": "...",
      "options": ["...", "...", "...", "..."]
    }}
  ]
}}
"""

        result = generate_json(
            gemini_prompt
        )

        return {
            "assessment_id": f"assessment_{uuid.uuid4().hex[:8]}",
            "questions": result["questions"],
        }

    @staticmethod
    def submit_assessment(
        uid: str,
        assessment_id: str,
        answers: dict[str, str],
    ):

        gemini_prompt = f"""
You are a career guidance AI.

Assessment ID:
{assessment_id}

Answers:
{answers}

Return JSON ONLY.

{{
  "career": {{
    "name": "",
    "thumbnail": "",
    "suitability": 0,
    "why": [],
    "qualifications": [],
    "salary_range": "",
    "scope": ""
  }},
  "roadmap": {{
    "steps": [
      {{
        "id": "",
        "title": "",
        "status": ""
      }}
    ]
  }}
}}
"""
        result = generate_json(
            gemini_prompt
        )

        career = result["career"]
        roadmap = result["roadmap"]

        CareerRepository.save(
            uid,
            {
                "career_name": career["name"],
                "thumbnail": career["thumbnail"],
                "suitability": career["suitability"],
                "why": career["why"],
                "updated_at": datetime.utcnow().isoformat(),
            }
        )

        RoadmapRepository.save(
            uid,
            {
                "career_name": career["name"],
                "steps": roadmap["steps"],
                "updated_at": datetime.utcnow().isoformat(),
            }
        )

        return result
