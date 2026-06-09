import uuid

from app.core.config import settings
from app.core.security import (
    hash_password,
    verify_password,
    create_token,
)

from app.repositories.user_repository import (
    UserRepository,
)


class AuthService:

    @staticmethod
    def signup(payload):

        existing = UserRepository.get_by_email(
            payload.email
        )

        if existing:
            raise ValueError(
                "Email already exists"
            )

        role = "user"

        if payload.dev_pass is not None:

            if (
                payload.dev_pass
                != settings.DEV_SIGNUP_SECRET
            ):
                raise PermissionError(
                    "Invalid developer secret"
                )

            role = "developer"

        uid = str(uuid.uuid4())

        UserRepository.create_user(
            {
                "uid": uid,
                "email": payload.email,
                "username": payload.username,
                "full_name": payload.full_name,
                "password_hash": hash_password(
                    payload.password
                ),
                "role": role,
            }
        )

        return create_token(uid)
    @staticmethod
    def login(payload):

        doc = UserRepository.get_by_email(
            payload.email
        )

        if not doc:
            raise ValueError(
                "Invalid credentials"
            )

        user = doc.to_dict()

        if not verify_password(
            payload.password,
            user["password_hash"],
        ):
            raise ValueError(
                "Invalid credentials"
            )

        return create_token(user["uid"])
    
    @staticmethod
    def dev_login(payload):

        doc = UserRepository.get_by_email(
            payload.email
        )

        if not doc:
            raise ValueError(
                "Invalid credentials"
            )

        user = doc.to_dict()

        if not verify_password(
            payload.password,
            user["password_hash"],
        ):
            raise ValueError(
                "Invalid credentials"
            )

        if user.get("role") != "developer":
            raise PermissionError(
                "Developer access required"
            )

        return create_token(user["uid"])