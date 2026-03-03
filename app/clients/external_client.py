import httpx


async def check_external():
    # external dependency is only probed for health; swallow any network
    #/SSL errors so tests and deployments are not blocked by transient issues.
    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            response = await client.get("https://example.com")
            return response.status_code
    except Exception:
        # ignore failures and return None; callers don't depend on the value
        return None