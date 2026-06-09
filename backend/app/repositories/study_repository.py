from app.db.firestore import db


class StudyRepository:

    COLLECTION = "study_sessions"

    @classmethod
    def create(
        cls,
        session_id: str,
        data: dict,
    ):
        db.collection(
            cls.COLLECTION
        ).document(
            session_id
        ).set(data)

    @classmethod
    def get(
        cls,
        session_id: str,
    ):
        doc = (
            db.collection(
                cls.COLLECTION
            )
            .document(
                session_id
            )
            .get()
        )

        if not doc.exists:
            return None

        return doc.to_dict()

    @classmethod
    def update(
        cls,
        session_id: str,
        data: dict,
    ):
        db.collection(
            cls.COLLECTION
        ).document(
            session_id
        ).update(data)