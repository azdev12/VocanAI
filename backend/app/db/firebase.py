import firebase_admin

from firebase_admin import credentials, auth

from app.core.config import settings


# NOTE: auth will be exported for use in other mods.

firebase_sdk = firebase_admin
if not firebase_sdk._apps:
    cred = credentials.Certificate(
        settings.GOOGLE_APPLICATION_CREDENTIALS
    )

    firebase_sdk.initialize_app(cred)