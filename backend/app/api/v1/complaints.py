from typing import Optional
import os
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config.database import get_db
from app.core.config.settings import settings
from app.core.dependencies import get_current_user
from app.schemas.complaint import (
    ComplaintResponse,
    ComplaintListResponse,
    ComplaintCreate,
    ComplaintUpdate,
    ComplaintCommentCreate,
    ComplaintCommentResponse
)
from app.services.complaint_service import complaint_service
from app.repositories.complaint_repository import ComplaintRepository
from app.models.user import User

router = APIRouter(prefix="/complaints", tags=["Complaints"])

@router.get("", response_model=ComplaintListResponse)
async def list_complaints(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    status: Optional[str] = None,
    severity: Optional[str] = None,
    risk_level: Optional[str] = None,
    category: Optional[str] = None,
    search: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    skip = (page - 1) * size
    comp_repo = ComplaintRepository(db)
    items, total = await comp_repo.get_filtered(
        skip=skip,
        limit=size,
        status=status,
        severity=severity,
        risk_level=risk_level,
        category=category,
        search=search
    )
    return {
        "items": items,
        "total": total,
        "page": page,
        "size": size
    }

@router.post("", response_model=ComplaintResponse)
async def create_complaint(
    title: str = Form(...),
    product_name: str = Form(...),
    batch_number: str = Form(...),
    reporter_type: str = Form("Customer / Healthcare Provider"),
    complainant_name: Optional[str] = Form(None),
    complainant_contact: Optional[str] = Form(None),
    category: str = Form("Other"),
    raw_text: str = Form(...),
    file: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    file_bytes = None
    filename = None
    if file:
        allowed_extensions = {".pdf", ".png", ".jpg", ".jpeg", ".txt", ".eml", ".msg"}
        ext = os.path.splitext(file.filename)[1].lower()
        if ext not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file type '{ext}'. Allowed formats: PDF, PNG, JPG, TXT, EML"
            )
        file_bytes = await file.read()
        max_bytes = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024
        if len(file_bytes) > max_bytes:
            raise HTTPException(
                status_code=400,
                detail=f"File size exceeds maximum allowed limit of {settings.MAX_UPLOAD_SIZE_MB}MB."
            )
        filename = file.filename

    complaint_in = {
        "title": title,
        "product_name": product_name,
        "batch_number": batch_number,
        "reporter_type": reporter_type,
        "complainant_name": complainant_name,
        "complainant_contact": complainant_contact,
        "category": category,
        "raw_text": raw_text
    }

    return await complaint_service.create_complaint_and_analyze(
        db=db,
        user_id=current_user.id,
        complaint_in=complaint_in,
        file_bytes=file_bytes,
        filename=filename
    )

@router.get("/{complaint_id}", response_model=ComplaintResponse)
async def get_complaint(
    complaint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    complaint = await comp_repo.get_with_details(complaint_id)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return complaint

@router.put("/{complaint_id}", response_model=ComplaintResponse)
async def update_complaint(
    complaint_id: int,
    update_in: ComplaintUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    existing = await comp_repo.get(complaint_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Complaint not found")

    update_dict = {k: v for k, v in update_in.model_dump().items() if v is not None}
    
    # Track history
    prev_state = {"status": str(existing.status), "risk": str(existing.risk_level)}
    await comp_repo.update(complaint_id, update_dict)
    
    await comp_repo.record_history({
        "complaint_id": complaint_id,
        "action": "Updated Complaint Meta",
        "changed_by_id": current_user.id,
        "previous_state": prev_state,
        "new_state": update_dict
    })

    return await comp_repo.get_with_details(complaint_id)

@router.delete("/{complaint_id}")
async def delete_complaint(
    complaint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    deleted = await comp_repo.delete(complaint_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return {"message": "Complaint successfully deleted"}

@router.post("/{complaint_id}/comments", response_model=ComplaintCommentResponse)
async def add_comment(
    complaint_id: int,
    comment_in: ComplaintCommentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    comment = await comp_repo.add_comment({
        "complaint_id": complaint_id,
        "user_id": current_user.id,
        "comment_text": comment_in.comment_text,
        "is_ai_generated": False
    })
    return comment
