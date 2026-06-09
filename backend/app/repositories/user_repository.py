from app.db.firestore import db
from google.cloud.firestore import FieldFilter


class UserRepository:

    COLLECTION = "users"

    @classmethod
    def get_by_email(
        cls,
        email: str,
    ):
        docs = (
            db.collection(cls.COLLECTION)
            .where(filter=FieldFilter("email", "==", email))
            .limit(1)
            .stream()
        )

        return next(docs, None)

    @classmethod
    def create_user(
        cls,
        data: dict,
    ):
        db.collection(
            cls.COLLECTION
        ).document(
            data["uid"]
        ).set(data)