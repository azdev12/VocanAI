from firebase_admin import firestore

from app.db.firestore import db

from app.repositories.roadmap_repository import (
    RoadmapRepository,
)

from app.services.quiz_service import (
    QuizService,
)


class RoadmapService:

    @staticmethod
    def complete_step(
        uid: str,
        step_id: str,
    ):

        transaction = db.transaction()

        @firestore.transactional
        def operation(transaction):

            roadmap_ref = (
                db.collection("roadmaps")
                .document(uid)
            )

            roadmap_doc = (
                roadmap_ref.get(
                    transaction=transaction
                )
            )

            if not roadmap_doc.exists:
                raise ValueError(
                    "Roadmap not found"
                )

            roadmap = roadmap_doc.to_dict()

            target_step = None

            for step in roadmap["steps"]:

                if step["id"] == step_id:

                    target_step = step
                    break

            if not target_step:
                raise ValueError(
                    "Step not found"
                )

            if (
                target_step["status"]
                == "verified"
            ):
                raise ValueError(
                    "Already verified"
                )

            target_step["status"] = (
                "completed"
            )

            transaction.update(
                roadmap_ref,
                {
                    "steps":
                        roadmap["steps"]
                }
            )

        operation(transaction)

        quiz_id = (
            QuizService
            .generate_verification_quiz(
                uid,
                step_id,
            )
        )

        return {
            "verification_required":
                True,
            "quiz_id":
                quiz_id,
        }