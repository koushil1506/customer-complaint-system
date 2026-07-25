from fastapi import APIRouter
from app.core.config.settings import settings
from app.core.config.groq import groq_manager

router = APIRouter(tags=["Health & Diagnostics"])

@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "llm_provider": "Groq API" if groq_manager.is_available else "Enterprise Mock Engine"
    }

@router.get("/ready")
async def readiness_check():
    return {"status": "ready"}

@router.get("/version")
async def version_info():
    return {
        "version": settings.VERSION,
        "api_v1_path": settings.API_V1_STR,
        "environment": "production"
    }
