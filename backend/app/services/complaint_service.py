import random
import logging
from datetime import datetime, timezone
from typing import Dict, Any, Optional, List
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.complaint_repository import ComplaintRepository
from app.repositories.analysis_repository import AnalysisRepository
from app.services.notification_service import notification_service
from app.langgraph.workflow import compiled_workflow
from app.models.complaint import Complaint, ComplaintStatus, ComplaintSeverity, RiskLevel, ComplaintCategory
from app.models.audit import AuditLog

logger = logging.getLogger(__name__)

class ComplaintService:
    async def generate_tracking_number(self, db: AsyncSession) -> str:
        year = datetime.now(timezone.utc).year
        rand_num = random.randint(1000, 9999)
        return f"CMP-{year}-{rand_num}"

    async def create_complaint_and_analyze(
        self,
        db: AsyncSession,
        user_id: int,
        complaint_in: dict,
        file_bytes: Optional[bytes] = None,
        filename: Optional[str] = None
    ) -> Complaint:
        comp_repo = ComplaintRepository(db)
        analysis_repo = AnalysisRepository(db)

        # 1. Generate tracking number
        tracking_num = await self.generate_tracking_number(db)
        
        # 2. Persist initial complaint entity
        complaint_dict = {
            "tracking_number": tracking_num,
            "title": complaint_in.get("title"),
            "product_name": complaint_in.get("product_name"),
            "batch_number": complaint_in.get("batch_number"),
            "reporter_type": complaint_in.get("reporter_type", "Customer / Healthcare Provider"),
            "complainant_name": complaint_in.get("complainant_name"),
            "complainant_contact": complaint_in.get("complainant_contact"),
            "status": ComplaintStatus.NEW,
            "severity": ComplaintSeverity.MAJOR,
            "risk_level": RiskLevel.MEDIUM,
            "category": complaint_in.get("category", ComplaintCategory.OTHER),
            "raw_text": complaint_in.get("raw_text", ""),
            "created_by_id": user_id
        }
        complaint = await comp_repo.create(complaint_dict)

        # 3. Store attachment if provided
        if file_bytes and filename:
            await comp_repo.create_attachment({
                "complaint_id": complaint.id,
                "filename": filename,
                "file_type": filename.split(".")[-1],
                "file_size": len(file_bytes),
                "storage_path": f"./uploads/{tracking_num}_{filename}",
                "extracted_text": ""
            })

        # 4. Fetch existing embeddings for duplicate search node
        existing_embeds = await comp_repo.get_all_embeddings()

        # 5. Run LangGraph Workflow
        initial_state = {
            "complaint_id": complaint.id,
            "product_name": complaint.product_name,
            "batch_number": complaint.batch_number,
            "raw_text": complaint.raw_text,
            "file_bytes": file_bytes,
            "filename": filename,
            "existing_embeddings": existing_embeds,
            "processing_timeline": {}
        }

        final_state = await compiled_workflow.ainvoke(initial_state)

        # 6. Update Complaint with vector embedding and AI categorized status/severity/risk
        update_data = {}
        if final_state.get("embedding"):
            update_data["embedding"] = final_state["embedding"]
        if final_state.get("severity"):
            update_data["severity"] = final_state["severity"]
        if final_state.get("risk_level"):
            update_data["risk_level"] = final_state["risk_level"]
        if final_state.get("category"):
            update_data["category"] = final_state["category"]
        if final_state.get("status_recommendation") == "CAPA Required":
            update_data["status"] = ComplaintStatus.CAPA_REQUIRED
        else:
            update_data["status"] = ComplaintStatus.UNDER_INVESTIGATION

        await comp_repo.update(complaint.id, update_data)

        # 7. Persist AI Analysis Record
        analysis_dict = {
            "summary": final_state.get("summary", "Summary unavailable"),
            "confidence_score": final_state.get("confidence_score", 0.85),
            "detected_category": final_state.get("category", "Other"),
            "predicted_severity": final_state.get("severity", "Major"),
            "predicted_risk": final_state.get("risk_level", "Medium"),
            "is_duplicate": final_state.get("is_duplicate", False),
            "duplicate_of_id": final_state.get("duplicate_of_id"),
            "similarity_score": final_state.get("similarity_score", 0.0),
            "root_causes": final_state.get("root_causes", []),
            "capa_recommendations": final_state.get("capa_recommendations", []),
            "investigation_questions": final_state.get("investigation_questions", []),
            "completeness_score": final_state.get("completeness_score", 0.85),
            "missing_fields": final_state.get("missing_fields", []),
            "suggested_next_actions": final_state.get("suggested_next_actions", []),
            "ai_explanation": final_state.get("reasoning", ""),
            "reasoning": final_state.get("reasoning", ""),
            "supporting_evidence": final_state.get("supporting_evidence", []),
            "affected_fields": final_state.get("affected_fields", []),
            "model_used": "gemma2-9b-it",
            "processing_timeline": final_state.get("processing_timeline", {})
        }
        await analysis_repo.upsert_analysis(complaint.id, analysis_dict)

        # 8. Record Audit Log
        audit = AuditLog(
            user_id=user_id,
            action="Complaint Created & AI Analyzed",
            entity_type="Complaint",
            entity_id=str(complaint.id),
            details={"tracking_number": tracking_num, "risk": final_state.get("risk_level")}
        )
        db.add(audit)
        await db.commit()

        # 9. Trigger Notifications
        await notification_service.notify_ai_completion(db, user_id, complaint.id, tracking_num)
        if final_state.get("severity") == "Critical":
            await notification_service.notify_critical_alert(db, user_id, complaint.id, tracking_num)

        # Return full updated record
        return await comp_repo.get_with_details(complaint.id)

complaint_service = ComplaintService()
