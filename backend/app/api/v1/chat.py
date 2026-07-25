from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config.database import get_db
from app.core.dependencies import get_current_user
from app.schemas.chat import ComplaintChatRequest, ComplaintChatResponse
from app.repositories.complaint_repository import ComplaintRepository
from app.agents.chat_agent import chat_agent

router = APIRouter(prefix="/chat", tags=["AI Assistant Chat"])

@router.post("", response_model=ComplaintChatResponse)
async def ask_complaint_ai(
    req: ComplaintChatRequest,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    complaint = await comp_repo.get_with_details(req.complaint_id)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    complaint_dict = {
        "tracking_number": complaint.tracking_number,
        "product_name": complaint.product_name,
        "batch_number": complaint.batch_number,
        "summary": complaint.ai_analysis.summary if complaint.ai_analysis else complaint.raw_text[:200],
        "risk_level": str(complaint.risk_level),
        "severity": str(complaint.severity),
        "category": str(complaint.category),
        "reasoning": complaint.ai_analysis.reasoning if complaint.ai_analysis else "",
        "raw_text": complaint.raw_text
    }

    res = await chat_agent.answer_question(complaint_dict, req.question)
    return {
        "answer": res.get("answer", ""),
        "context_used": f"Complaint {complaint.tracking_number}",
        "suggested_followups": res.get("suggested_followups", [])
    }
