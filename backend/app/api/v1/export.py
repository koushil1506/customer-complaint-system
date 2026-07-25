from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config.database import get_db
from app.core.dependencies import get_current_user
from app.repositories.complaint_repository import ComplaintRepository
from app.services.export_service import export_service

router = APIRouter(prefix="/export", tags=["Export Features"])

@router.get("/csv")
async def export_csv(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    items, _ = await comp_repo.get_filtered(skip=0, limit=1000)
    csv_bytes = export_service.export_csv(items)
    return Response(
        content=csv_bytes,
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="pharma_complaints_export.csv"'}
    )

@router.get("/excel")
async def export_excel(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    items, _ = await comp_repo.get_filtered(skip=0, limit=1000)
    excel_bytes = export_service.export_excel(items)
    return Response(
        content=excel_bytes,
        media_type="application/vnd.ms-excel",
        headers={"Content-Disposition": 'attachment; filename="pharma_complaints_export.csv"'}
    )

@router.get("/pdf/{complaint_id}")
async def export_pdf(
    complaint_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    complaint = await comp_repo.get_with_details(complaint_id)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    pdf_bytes = export_service.export_pdf_report(complaint)
    return Response(
        content=pdf_bytes,
        media_type="text/plain",
        headers={"Content-Disposition": f'attachment; filename="complaint_{complaint.tracking_number}_report.txt"'}
    )
