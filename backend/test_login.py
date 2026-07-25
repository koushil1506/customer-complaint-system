import asyncio
from app.core.config.database import AsyncSessionLocal
from app.repositories.user_repository import UserRepository
from app.core.config.security import verify_password, get_password_hash

async def test_auth():
    async with AsyncSessionLocal() as db:
        repo = UserRepository(db)
        user = await repo.get_by_email("qa@pharma.com")
        if not user:
            print("ERROR: User qa@pharma.com NOT FOUND in database!")
            return
        
        print(f"SUCCESS: User found: {user.email}, Role: {user.role}, Is Active: {user.is_active}")
        print(f"Stored Hash: {user.hashed_password[:30]}...")
        
        # Test password check
        is_valid = verify_password("QaManager@123", user.hashed_password)
        print(f"Password Check ('QaManager@123'): {is_valid}")

if __name__ == "__main__":
    asyncio.run(test_auth())
