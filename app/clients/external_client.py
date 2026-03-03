import httpx


async def check_external():
    async with httpx.AsyncClient(timeout=3.0) as client:
        response = await client.get("https://example.com")
        return response.status_code