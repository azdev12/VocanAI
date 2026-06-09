from app.dependencies.auth import (
    get_current_user
)
from fastapi import Depends
from fastapi import HTTPException
from fastapi import APIRouter

from app.schemas.auth import (
    SignupRequest,
    LoginRequest,
)

from app.services.auth_service import (
    AuthService,
)

import logging
logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post("/signup")
async def signup(
    payload: SignupRequest
):
    try:

        token = AuthService.signup(
            payload
        )

        return {
            "success": True,
            "data": {
                "access_token": token
            }
        }

    except PermissionError as e:

        raise HTTPException(
            status_code=403,
            detail=str(e)
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

@router.post("/login")
async def login(
    payload: LoginRequest,
):
    try:

        token = AuthService.login(
            payload
        )

        return {
            "success": True,
            "data": {
                "access_token": token
            }
        }

    except Exception as e:

        raise HTTPException(
            401,
            str(e),
        )


@router.post("/dev-login")
async def dev_login(
    payload: LoginRequest
):
    try:

        token = AuthService.dev_login(
            payload
        )

        return {
            "success": True,
            "data": {
                "access_token": token
            }
        }

    except PermissionError as e:

        raise HTTPException(
            status_code=403,
            detail=str(e)
        )

    except ValueError as e:

        raise HTTPException(
            status_code=401,
            detail=str(e)
        )


def require_developer(
    user=Depends(get_current_user),
):
    if user["role"] != "developer":
        raise HTTPException(
            403,
            "Developer access required",
        )

    return user

@router.get("/admin")
async def admin_panel(
    user=Depends(require_developer)
):
    return {"ok": True}