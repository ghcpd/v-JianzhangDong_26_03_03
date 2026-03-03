from fastapi import FastAPI
from app.api import health, features
from app.core.logging import setup_logging
from app.middleware.request_timer import RequestTimerMiddleware


def create_app() -> FastAPI:
    setup_logging()

    app = FastAPI(
        title="Enterprise Feature Gateway",
        version="1.0.0"
    )

    app.add_middleware(RequestTimerMiddleware)

    app.include_router(
        health.router,
        prefix="/api/v1",
        tags=["health"]
    )

    app.include_router(
        features.router,
        prefix="/api/v1",
        tags=["features"]
    )

    return app


app = create_app()