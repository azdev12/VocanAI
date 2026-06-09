from pydantic import BaseModel
from pydantic import EmailStr
from pydantic import Field


class SignupRequest(BaseModel):
    email: EmailStr
    username: str = Field(
        min_length=3,
        max_length=30,
    )
    password: str = Field(
        min_length=8,
    )

    full_name: str | None = None

    dev_pass: str | None = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"