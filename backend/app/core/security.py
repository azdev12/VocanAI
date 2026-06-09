# from datetime import datetime, timedelta, timezone
# import jwt
import bcrypt
from app.core.config import settings
import logging
from app.db.firebase import auth


logger = logging.getLogger(__name__)


SECRET_KEY = settings.JWT_SECRET_KEY
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_HOURS = 24


def hash_password(password: str) -> str:
    """Hash a plain text password using native bcrypt."""
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)
    return hashed_bytes.decode('utf-8')



def verify_password(
    plain_password: str,
    hashed_password: str,
) -> bool:

    try:

        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        )

    except ValueError as exc:

        logger.warning(
            "Invalid password hash format: %s",
            exc,
        )

        return False

    except Exception:

        logger.exception(
            "Password verification failure"
        )

        return False


def create_token(uid:str) -> str:
    """Generates a Firebase custom token for the given user ID."""
    try:
        token = auth.create_custom_token(uid)
        return token.decode('utf-8')
    except Exception as e:
        logger.error(f"Error generating Firebase custom token: {e}")
        raise

def decode_token(token:str) -> str:
    """Decodes a Firebase custom token to extract the user ID."""
    try:
        decoded = auth.verify_id_token(token)
        return decoded['uid']
    except Exception as e:
        logger.error(f"Error decoding Firebase custom token: {e}")
        raise Exception("Error decoding firebase custom token.")
