from app.db.firestore import db


class RoadmapRepository:

    COLLECTION = "roadmaps"

    @classmethod
    def save(
        cls,
        uid: str,
        roadmap: dict,
    ):
        db.collection(
            cls.COLLECTION
        ).document(
            uid
        ).set(
            roadmap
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