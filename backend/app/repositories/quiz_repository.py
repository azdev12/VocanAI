from app.db.firestore import db


class QuizRepository:

    COLLECTION = "quizzes"

    @classmethod
    def create(
        cls,
        quiz_id: str,
        data: dict,
    ):
        db.collection(
            cls.COLLECTION
        ).document(
            quiz_id
        ).set(data)

    @classmethod
    def get(
        cls,
        quiz_id: str,
    ):
        doc = (
            db.collection(
                cls.COLLECTION
            )
            .document(
                quiz_id
            )
            .get()
        )

        if not doc.exists:
            return None

        return doc.to_dict()

    @classmethod
    def update(
        cls,
        quiz_id: str,
        data: dict,
    ):
        db.collection(
            cls.COLLECTION
        ).document(
            quiz_id
        ).update(data)