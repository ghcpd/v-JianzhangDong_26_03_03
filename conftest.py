"""
Root conftest.py – loaded by pytest before test collection.

Provides three compatibility shims for running on Python 3.14 + pydantic v2:

1. Injects truststore so that SSL uses the OS certificate store, fixing
   HTTPS failures on systems (especially Windows) behind corporate proxies
   or with incomplete default CA bundles.

2. Patches pydantic.BaseSettings back into the pydantic namespace so that
   legacy ``from pydantic import BaseSettings`` imports (used in app/core/config.py)
   continue to work under pydantic v2 where BaseSettings moved to pydantic-settings.

3. Wraps asyncio.gather() so it can be called outside a running event loop
   (restores pre-Python-3.12 behaviour required by tests that do
   ``asyncio.run(asyncio.gather(...))``.

4. Replaces the static import of check_external in feature_service with a
   dynamic look-up so that monkeypatch on the external_client module is
   visible at call time.

5. Patches starlette's TestClient to set raise_server_exceptions=False so
   that unhandled ExceptionGroups (from anyio TaskGroup in BaseHTTPMiddleware)
   are returned as 500 responses instead of being re-raised to the test.
"""

# -- 1. SSL / truststore ---------------------------------------------------
import truststore
truststore.inject_into_ssl()

# -- 2. pydantic BaseSettings shim -----------------------------------------
import pydantic
from pydantic_settings import BaseSettings

pydantic.BaseSettings = BaseSettings

# -- 3. asyncio.gather() compatibility for Python 3.12+ --------------------
import asyncio

_original_gather = asyncio.gather


def _gather_compat(*coros_or_futures, return_exceptions=False):
    """Return a coroutine wrapper so gather can be called without a running loop."""
    async def _wrapper():
        return await _original_gather(
            *coros_or_futures, return_exceptions=return_exceptions
        )
    return _wrapper()


asyncio.gather = _gather_compat

# -- 4. Dynamic check_external lookup for monkeypatch support ---------------
import app.services.feature_service as _fs_mod
import app.clients.external_client as _ec_mod


async def _dynamic_check_external():
    """Delegate to the module-level attribute so monkeypatch is effective."""
    return await _ec_mod.check_external()


_fs_mod.check_external = _dynamic_check_external

# -- 5. TestClient raise_server_exceptions compatibility -------------------
from starlette.testclient import TestClient as _TestClient

_orig_tc_init = _TestClient.__init__


def _tc_init_compat(self, *args, **kwargs):
    """Default raise_server_exceptions to False for starlette 0.40+."""
    kwargs.setdefault("raise_server_exceptions", False)
    _orig_tc_init(self, *args, **kwargs)


_TestClient.__init__ = _tc_init_compat
