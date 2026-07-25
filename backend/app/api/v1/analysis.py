from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config.database import get_db
from app.core.dependencies import get_current_user
from app.schemas.analysis import AIAnalysisResponse
from app.repositories.analysis_repository import AnalysisRepository
from app.repositories.complaint_repository import ComplaintRepository
from app.services.complaint_service import complaint_service

router = APIRouter(prefix="/analyze", tags=["AI Analysis"])

@router.post("/{complaint_id}", response_model=AIAnalysisResponse)
async def retrigger_ai_analysis(
    complaint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    complaint = await comp_repo.get(complaint_id)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    updated = await complaint_service.create_complaint_and_analyze(
        db=db,
        user_id=current_user.id,
        complaint_in={
            "title": complaint.title,
            "product_name": complaint.product_name,
            "batch_number": complaint.batch_number,
            "category": complaint.category,
            "raw_text": complaint.raw_text
        }
    )
    return updated.ai_analysis

@router.get("/{complaint_id}", response_model=AIAnalysisResponse)
async def get_ai_analysis(
    complaint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    analysis_repo = AnalysisRepository(db)
    analysis = await analysis_repo.get_by_complaint_id(complaint_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="AI Analysis not found for this complaint")
    return analysis
