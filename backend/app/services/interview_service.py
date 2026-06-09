import uuid

from datetime import datetime

from app.services.gemini_service import (
    generate_json
)

from app.repositories.interview_repository import (
    InterviewRepository
)

class InterviewService:

    @staticmethod
    def start(
        uid: str,
        career: str,
        skill: str,
    ):

        interview_id = (
            f"int_{uuid.uuid4().hex[:12]}"
        )

        opening = (
            "Introduce yourself."
        )

        state = {

            "interview_id":
                interview_id,

            "uid":
                uid,

            "career":
                career,

            "skill":
                skill,

            "phase":
                "start",

            "history": [],

            "stats": {
                "communication": 50,
                "confidence": 50,
                "technical": 50,
                "problem_solving": 50,
                "strengths": [],
                "improvements": [],
            },

            "interview": [
                {
                    "role": "ai",
                    "text": opening,
                    "transcript": opening,
                }
            ],

            "created_at":
                datetime.utcnow()
                .isoformat(),
        }

        InterviewRepository.create_session(
            interview_id,
            state,
        )

        return {
            "interview_id":
                interview_id,

            "text":
                opening,

            "transcript":
                opening,

            "phase":
                "start",
        }
    
    @staticmethod
    def answer(
        uid: str,
        interview_id: str,
        transcript: str,
    ):

        state = (
            InterviewRepository
            .get_session(
                interview_id
            )
        )

        if not state:
            raise ValueError(
                "Interview not found"
            )

        if state["uid"] != uid:
            raise PermissionError(
                "Access denied"
            )

        state["interview"].append(
            {
                "role":"user",
                "text":"",
                "transcript":
                    transcript,
            }
        )

        result = generate_json(
            f"""
    You are an AI interviewer.

    Career:
    {state["career"]}

    Skill:
    {state["skill"]}

    Current Stats:
    {state["stats"]}

    Conversation:
    {state["interview"]}

    Return:

    {{
    "text":"",
    "transcript":"",
    "phase":"technical",

    "stats": {{
        "communication":72,
        "confidence":68,
        "technical":80,
        "problem_solving":75,

        "strengths":[],
        "improvements":[]
    }}
    }}
    """
        )

        state["interview"].append(
            {
                "role":"ai",
                "text":
                    result["text"],

                "transcript":
                    result["transcript"],
            }
        )

        state["phase"] = (
            result["phase"]
        )

        state["stats"] = (
            result["stats"]
        )

        InterviewRepository.update_session(
            interview_id,
            {
                "interview":
                    state["interview"],

                "phase":
                    state["phase"],

                "stats":
                    state["stats"],
            }
        )

        return result
    
    @staticmethod
    def end(
        uid: str,
        interview_id: str,
    ):

        state = (
            InterviewRepository
            .get_session(
                interview_id
            )
        )

        if not state:
            raise ValueError(
                "Interview not found"
            )

        if state["uid"] != uid:
            raise PermissionError(
                "Access denied"
            )

        stats = state["stats"]

        score = round(
            (
                stats["communication"]
                + stats["confidence"]
                + stats["technical"]
                + stats["problem_solving"]
            ) / 4
        )

        report_id = (
            f"report_{uuid.uuid4().hex[:12]}"
        )

        report = {

            "uid":
                uid,

            "career":
                state["career"],

            "score":
                score,

            "communication":
                stats["communication"],

            "confidence":
                stats["confidence"],

            "technical":
                stats["technical"],

            "problem_solving":
                stats["problem_solving"],

            "strengths":
                stats["strengths"],

            "improvements":
                stats["improvements"],

            "interview":
                state["interview"],

            "created_at":
                datetime.utcnow()
                .isoformat(),
        }

        InterviewRepository.end(
            interview_id,
            report,
        )
        return {
            "score":
                score,

            "strengths":
                stats["strengths"],

            "improvements":
                stats["improvements"],

            "stats":
                stats,
        }


    @staticmethod
    def get_session(
        uid: str,
        interview_id: str,
    ):

        session = (
            InterviewRepository
            .get_session(
                interview_id
            )
        )

        if session:

            if session["uid"] != uid:
                raise PermissionError(
                    "Access denied"
                )

            return session

        report = (
            InterviewRepository
            .get_report(
                interview_id
            )
        )

        if report:

            if report["uid"] != uid:
                raise PermissionError(
                    "Access denied"
                )

            return {
                "status": "completed",
                "report_available": True,
            }

        raise ValueError(
            "Interview not found"
        )

    @staticmethod
    def get_report(
        uid: str,
        interview_id: str,
    ):

        report = (
            InterviewRepository
            .get_report(
                interview_id
            )
        )

        if not report:
            raise ValueError(
                "Interview report not found"
            )

        if report["uid"] != uid:
            raise PermissionError(
                "Access denied"
            )

        return report