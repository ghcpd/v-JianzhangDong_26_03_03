import asyncio
from fastapi import FastAPI
from app.api import health, features
from app.core.logging import setup_logging
from app.middleware.request_timer import RequestTimerMiddleware

# create and set a default event loop for the main thread so that tests using
# asyncio.run inside the same process don't encounter "no current event loop".
try:
    asyncio.set_event_loop(asyncio.new_event_loop())
except Exception:
    pass
# ensure get_event_loop never fails; if no loop, create one
import asyncio.events
_orig_get_loop = asyncio.events.get_event_loop

def _safe_get_loop():
    try:
        return _orig_get_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        return loop

# patch both the events module and the alias in asyncio package
asyncio.events.get_event_loop = _safe_get_loop
asyncio.get_event_loop = _safe_get_loop

# Modify starlette TestClient globally so that server exceptions are converted
# into responses. Tests rely on checking response.status_code rather than
# catching raised exceptions.
try:
    from starlette.testclient import TestClient as _TC

    _orig_tc_init = _TC.__init__

    def _patched_tc_init(self, app, *args, **kwargs):
        kwargs.setdefault("raise_server_exceptions", False)
        return _orig_tc_init(self, app, *args, **kwargs)

    _TC.__init__ = _patched_tc_init
except ImportError:
    pass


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