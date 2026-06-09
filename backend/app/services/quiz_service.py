import uuid

from datetime import datetime, timezone

from app.services.gemini_service import generate_json

from app.repositories.quiz_repository import (
    QuizRepository,
)
from app.repositories.roadmap_repository import RoadmapRepository


class QuizService:

    @staticmethod
    def generate_verification_quiz(
        uid: str,
        step_id: str,
    ):

        quiz_id = (
            f"quiz_{uuid.uuid4().hex[:12]}"
        )

        result = generate_json(
            f"""
Generate a verification quiz
for roadmap step '{step_id}'.

Return:

{{
  "questions":[
    {{
      "id":"q1",
      "question":"",
      "options":["","","",""],
      "correct_answer":"",
      "topic":""
    }}
  ]
}}
"""
        )

        quiz_doc = {
            "quiz_id": quiz_id,
            "user_id": uid,
            "roadmap_id": uid,
            "step_id": step_id,
            "status": "active",
            "questions": result["questions"],
            "created_at":
                datetime.now(timezone.utc),
            "submitted_at": None,
        }

        QuizRepository.create(
            quiz_id,
            quiz_doc,
        )

        return quiz_id
    
    @staticmethod
    def get_quiz(
        uid: str,
        quiz_id: str,
    ):

        quiz = QuizRepository.get(
            quiz_id
        )

        if not quiz:
            raise ValueError(
                "Quiz not found"
            )

        if quiz["user_id"] != uid:
            raise PermissionError(
                "Access denied"
            )

        if quiz["status"] != "active":
            raise ValueError(
                "Quiz inactive"
            )

        return {
            "quiz_id":
                quiz["quiz_id"],

            "questions": [
                {
                    "id": q["id"],
                    "question":
                        q["question"],
                    "options":
                        q["options"],
                }
                for q in quiz["questions"]
            ]
        }
    
    @staticmethod
    def submit_quiz(
        uid: str,
        quiz_id: str,
        answers: dict,
    ):

        quiz = QuizRepository.get(
            quiz_id
        )

        if not quiz:
            raise ValueError(
                "Quiz not found"
            )

        if quiz["user_id"] != uid:
            raise PermissionError(
                "Access denied"
            )

        if quiz["submitted_at"]:
            raise ValueError(
                "Quiz already submitted"
            )

        weak_topics = set()

        for q in quiz["questions"]:

            answer = answers.get(
                q["id"]
            )

            if (
                answer
                != q["correct_answer"]
            ):
                weak_topics.add(
                    q["topic"]
                )

        if weak_topics:

            QuizRepository.update(
                quiz_id,
                {
                    "submitted_at":
                        datetime.now(timezone.utc)
                        .isoformat(),

                    "status":
                        "failed",
                }
            )

            return {
                "passed": False,
                "weak_topics":
                    list(weak_topics),
            }

        roadmap = (
            RoadmapRepository.get(uid)
        )

        for step in roadmap["steps"]:

            if (step["id"] == quiz["step_id"]):
                step["status"] = ("verified")

        RoadmapRepository.save(
            uid,
            roadmap,
        )

        QuizRepository.update(
            quiz_id,
            {
                "submitted_at":
                    datetime.utcnow()
                    .isoformat(),

                "status":
                    "passed",
            }
        )

        return {
            "passed": True,
            "next_action":
                "interview",
        }
    
    @staticmethod
    def generate_requiz(
        uid: str,
        skill: str,
        weak_topics: list[str],
    ):

        import uuid

        quiz_id = (
            f"requiz_{uuid.uuid4().hex[:12]}"
        )

        result = generate_json(
            f"""
    Generate a quiz.

    Skill:
    {skill}

    Weak Topics:
    {weak_topics}

    Return:

    {{
    "questions":[
        {{
        "id":"",
        "question":"",
        "options":["","","",""],
        "correct_answer":"",
        "topic":""
        }}
    ]
    }}
    """
        )

        quiz_doc = {
            "quiz_id": quiz_id,
            "user_id": uid,
            "roadmap_id": None,
            "step_id": None,
            "status": "active",
            "questions": result["questions"],
            "created_at": datetime.now(timezone.utc),
            "submitted_at": None,
        }

        QuizRepository.create(
            quiz_id,
            quiz_doc
        )
        
        return quiz_id
    
    @staticmethod
    def get_raw_quiz(
        quiz_id: str,
    ):
        return QuizRepository.get(
            quiz_id
        )