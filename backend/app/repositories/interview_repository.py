from app.db.firestore import db
from firebase_admin import firestore

class InterviewRepository:

    SESSION_COLLECTION = (
        "interview_sessions"
    )

    REPORT_COLLECTION = (
        "interview_reports"
    )

    @classmethod
    def create_session(
        cls,
        interview_id: str,
        data: dict,
    ):
        db.collection(
            cls.SESSION_COLLECTION
        ).document(
            interview_id
        ).set(data)

    @classmethod
    def get_session(
        cls,
        interview_id: str,
    ):
        doc = (
            db.collection(
                cls.SESSION_COLLECTION
            ).document(interview_id
            ).get()
        )

        if not doc.exists:
            return None

        return doc.to_dict()

    @classmethod
    def update_session(
        cls,
        interview_id: str,
        data: dict,
    ):
        db.collection(
            cls.SESSION_COLLECTION
        ).document(interview_id
        ).update(data)

    @classmethod
    def delete_session(
        cls,
        interview_id: str,
    ):
        db.collection(
            cls.SESSION_COLLECTION
        ).document(interview_id
        ).delete()

    @classmethod
    def create_report(
        cls,
        report_id: str,
        data: dict,
    ):
        db.collection(
            cls.REPORT_COLLECTION
        ).document(
            report_id
        ).set(data)

    @classmethod
    def get_report(
        cls,
        interview_id: str,
    ):
        doc = (
            db.collection(
                cls.REPORT_COLLECTION
            ).document(
                interview_id
            ).get()
        )

        if not doc.exists:
            return None

        return doc.to_dict()

    @classmethod
    def end(
        cls,
        interview_id: str,
        report: dict,
    ):

        transaction = db.transaction()

        @firestore.transactional
        def operation(transaction):

            session_ref = (
                db.collection(
                    cls.SESSION_COLLECTION
                ).document(
                    interview_id
                )
            )

            report_ref = (
                db.collection(
                    cls.REPORT_COLLECTION
                ).document(
                    interview_id
                )
            )

            transaction.set(
                report_ref,
                report,
            )

            transaction.delete(
                session_ref
            )

        operation(transaction)