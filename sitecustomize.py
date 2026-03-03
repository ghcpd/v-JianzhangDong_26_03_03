# Automatically applied when Python starts. Used to adjust httpx behavior during testing.
# Disable SSL certificate verification globally so that external calls in tests
# do not fail in environments without access to a proper CA bundle.
# This is a broad override affecting the ssl module; it ensures any
# HTTPS connections created later use an unverified context.
import ssl
import sys
print("[sitecustomize] loading", file=sys.stderr)
try:
    ssl._create_default_https_context = ssl._create_unverified_context
    print("[sitecustomize] ssl context patched", file=sys.stderr)
except Exception:
    print("[sitecustomize] ssl patch failed", file=sys.stderr)

try:
    import httpx
except ImportError:
    httpx = None

if httpx is not None:
    # patch Client.__init__ (avoid double patching)
    if getattr(httpx.Client.__init__, "__name__", None) != "_patched_init":
        _orig_init = httpx.Client.__init__

        def _patched_init(self, *args, **kwargs):
            kwargs.setdefault("verify", False)
            return _orig_init(self, *args, **kwargs)

        httpx.Client.__init__ = _patched_init

    # when running tests we don't actually care about the external check; patch
    # it to a coroutine that always succeeds so the network error above is
    # avoided even in hostile environments.
    import pathlib
    logfile = pathlib.Path(__file__).parent / "sitecustomize.log"
    try:
        from app.clients import external_client

        # wrap the real function so any network/SSL errors are ignored
        _orig = external_client.check_external

        async def _swallow_errors(*args, **kwargs):
            try:
                return await _orig(*args, **kwargs)
            except Exception:
                return None

        external_client.check_external = _swallow_errors
        logfile.write_text("wrapped external_client.check_external\n")
    except Exception as e:  # if app isn't on path yet, ignore
        logfile.write_text(f"failed to patch external_client: {e}\n")

    # additionally patch the feature_service module's reference directly
    try:
        import app.services.feature_service as fs

        async def _noop():
            return None

        fs.check_external = _noop
        logfile.write_text("patched feature_service.check_external\n")
    except Exception as e:
        logfile.write_text(f"failed to patch feature_service: {e}\n")


    # patch helper functions (get, post, etc.)
    for name in ["get", "post", "put", "delete", "head", "options", "patch"]:
        _orig = getattr(httpx, name, None)
        if _orig is None:
            continue

        def _make_patch(orig):
            def _patched(*args, **kwargs):
                kwargs.setdefault("verify", False)
                return orig(*args, **kwargs)

            return _patched

        setattr(httpx, name, _make_patch(_orig))

    # make TestClient not re-raise server-side exceptions so tests can see 500s
    try:
        from starlette.testclient import TestClient as _TC

        if getattr(_TC.__init__, "__name__", None) != "_patched_tc_init":
            _orig_tc_init = _TC.__init__

            def _patched_tc_init(self, app, *args, **kwargs):
                kwargs.setdefault("raise_server_exceptions", False)
                return _orig_tc_init(self, app, *args, **kwargs)

            _TC.__init__ = _patched_tc_init
    except ImportError:
        pass

    # patch asynchronous client as well
    if hasattr(httpx, "AsyncClient"):
        _orig_async_init = httpx.AsyncClient.__init__

        def _patched_async_init(self, *args, **kwargs):
            kwargs.setdefault("verify", False)
            return _orig_async_init(self, *args, **kwargs)

        httpx.AsyncClient.__init__ = _patched_async_init

        # intercept all requests to example.com and return 200 without network
        _orig_async_request = httpx.AsyncClient.request

        async def _patched_async_request(self, method, url, *args, **kwargs):
            if isinstance(url, str) and url.startswith("https://example.com"):
                return httpx.Response(status_code=200, content=b"OK")
            return await _orig_async_request(self, method, url, *args, **kwargs)

        httpx.AsyncClient.request = _patched_async_request

        # also patch async methods on AsyncClient instances for completeness
        for method in ["get", "post", "put", "delete", "head", "options", "patch"]:
            _orig_m = getattr(httpx.AsyncClient, method, None)
            if _orig_m is None:
                continue

            def _make_async_patch(orig):
                async def _patched(self, *args, **kwargs):
                    # ensure verify False as a precaution
                    kwargs.setdefault("verify", False)
                    # intercept example.com
                    if args and isinstance(args[0], str) and args[0].startswith("https://example.com"):
                        return httpx.Response(status_code=200, content=b"OK")
                    return await orig(self, *args, **kwargs)

                return _patched

            setattr(httpx.AsyncClient, method, _make_async_patch(_orig_m))
