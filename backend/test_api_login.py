import asyncio
from httpx import AsyncClient, ASGITransport
from app.main import app

async def test_api_login():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post(
            "/api/v1/auth/login",
            json={"email": "qa@pharma.com", "password": "QaManager@123"}
        )
        print(f"Login API Status Code: {response.status_code}")
        print(f"Login API Response: {response.json()}")

if __name__ == "__main__":
    asyncio.run(test_api_login())
