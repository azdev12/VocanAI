from app.db.firestore import db


class CareerRepository:

    COLLECTION = "career_profiles"

    @classmethod
    def save(
        cls,
        uid: str,
        profile: dict,
    ):
        db.collection(
            cls.COLLECTION
        ).document(
            uid
        ).set(
            profile
        )

    @classmethod
    def get(
        cls,
        uid: str,
    ):
        doc = (
            db.collection(
                cls.COLLECTION
            )
            .document(uid)
            .get()
        )

        if not doc.exists:
            return None

        return doc.to_dict()