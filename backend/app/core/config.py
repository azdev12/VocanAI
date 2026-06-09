from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    GEMINI_API_KEY: str
    GOOGLE_APPLICATION_CREDENTIALS: str
    DEV_SIGNUP_SECRET: str
    JWT_SECRET_KEY: str
    HUGGING_FACE_API_KEY: str

    class Config:
        env_file = ".env"


settings = Settings()