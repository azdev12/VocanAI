from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.router import api_router
from app.core.logging import setup_logging
from app.middleware.cors import register_cors
from app.middleware.request_logger import RequestLoggerMiddleware


setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Vocan API Starting...")
    yield
    print("Vocan API Shutdown")


app = FastAPI(
    title="Vocan AI",
    version="1.0.0",
    lifespan=lifespan,
)

register_cors(app)

app.add_middleware(
    RequestLoggerMiddleware
)

app.include_router(api_router)