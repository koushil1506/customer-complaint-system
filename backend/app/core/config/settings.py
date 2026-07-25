import os
from typing import List, Optional

try:
    from pydantic_settings import BaseSettings
    class BaseConfig(BaseSettings):
        class Config:
            env_file = ".env"
            case_sensitive = True
except ImportError:
    from pydantic import BaseModel
    class BaseConfig(BaseModel):
        pass

class Settings(BaseConfig):
    PROJECT_NAME: str = "AI-Powered Customer Complaint Management System"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # Security & Auth
    SECRET_KEY: str = "e89f7a4b12c34d567890abcdef1234567890abcdef1234567890abcdef123456"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    REFRESH_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    # Database (Defaults to local SQLite for local dev, overridden by PostgreSQL in Docker)
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./pharma_complaints.db")
    SQLITE_FALLBACK_URL: str = "sqlite+aiosqlite:///./pharma_complaints.db"
    USE_SQLITE_FALLBACK: bool = True

    # Groq API & LLM Settings
    GROQ_API_KEY: Optional[str] = os.getenv("GROQ_API_KEY", None)
    DEFAULT_MODEL: str = "gemma2-9b-it"
    OPTIONAL_MODEL: str = "llama-3.3-70b-versatile"
    TEMPERATURE: float = 0.2
    MAX_TOKENS: int = 2048

    # Vector Embedding Config
    EMBEDDING_DIMENSION: int = 384
    SIMILARITY_THRESHOLD: float = 0.70

    # CORS & Server
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:5173", "*"]

    # Storage & Uploads
    UPLOAD_DIR: str = "./uploads"
    MAX_UPLOAD_SIZE_MB: int = 15

settings = Settings()
