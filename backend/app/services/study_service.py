import uuid

from datetime import datetime

from app.services.gemini_service import (
    generate_json
)

from app.repositories.study_repository import (
    StudyRepository
)

from app.services.quiz_service import (
    QuizService
)

class StudyService:

    @staticmethod
    def start_session(
        uid: str,
        skill: str,
        weak_topics: list[str],
    ):

        session_id = (
            f"study_{uuid.uuid4().hex[:12]}"
        )

        result = generate_json(
            f"""
You are a study tutor.

Skill:
{skill}

Weak Topics:
{weak_topics}

Return JSON:

{{
  "text":"teaching content",
  "svg":"svg learning diagram"
}}
"""
        )

        StudyRepository.create(
            session_id,
            {
                "session_id":
                    session_id,

                "user_id":
                    uid,

                "skill":
                    skill,

                "weak_topics":
                    weak_topics,

                "messages": [
                    {
                        "role":
                            "assistant",

                        "content":
                            result["text"]
                    }
                ],

                "created_at":
                    datetime.utcnow()
                    .isoformat()
            }
        )

        return {
            "session_id":
                session_id,

            "text":
                result["text"],

            "svg":
                result["svg"],
        }
    @staticmethod
    def chat(
        uid: str,
        session_id: str,
        message: str,
    ):

        session = (
            StudyRepository.get(
                session_id
            )
        )

        if not session:
            raise ValueError(
                "Session not found"
            )

        if session["user_id"] != uid:
            raise PermissionError(
                "Access denied"
            )

        result = generate_json(
            f"""
    You are a study tutor.

    Skill:
    {session["skill"]}

    Weak Topics:
    {session["weak_topics"]}

    Conversation:
    {session["messages"]}

    User:
    {message}

    Return:

    {{
    "text":"",
    "svg":""
    }}
    """
        )

        messages = (
            session["messages"]
        )

        messages.append(
            {
                "role": "user",
                "content": message,
            }
        )

        messages.append(
            {
                "role": "assistant",
                "content":
                    result["text"],
            }
        )

        StudyRepository.update(
            session_id,
            {
                "messages":
                    messages
            }
        )

        return result

    @staticmethod
    def requiz(
        uid: str,
        session_id: str,
    ):

        session = (
            StudyRepository.get(
                session_id
            )
        )

        if not session:
            raise ValueError(
                "Session not found"
            )

        if session["user_id"] != uid:
            raise PermissionError(
                "Access denied"
            )

        quiz_id = (
            QuizService
            .generate_requiz(
                uid=uid,
                skill=session["skill"],
                weak_topics=
                    session["weak_topics"],
            )
        )

        quiz = (
            QuizService.get_raw_quiz(
                quiz_id
            )
        )

        return {
            "quiz_id":
                quiz_id,

            "questions": [
                {
                    "id":
                        q["id"],

                    "question":
                        q["question"],

                    "options":
                        q["options"],
                }
                for q in
                quiz["questions"]
            ]
        }