from typing import Optional, List, Tuple
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func, or_, desc
from sqlalchemy.orm import selectinload
from app.models.complaint import (
    Complaint,
    ComplaintStatus,
    ComplaintSeverity,
    RiskLevel,
    ComplaintCategory,
    ComplaintAttachment,
    ComplaintHistory,
    ComplaintComment
)
from app.repositories.base_repository import BaseRepository

class ComplaintRepository(BaseRepository[Complaint]):
    def __init__(self, db: AsyncSession):
        super().__init__(Complaint, db)

    async def get_with_details(self, complaint_id: int) -> Optional[Complaint]:
        stmt = (
            select(Complaint)
            .options(
                selectinload(Complaint.creator),
                selectinload(Complaint.assignee),
                selectinload(Complaint.attachments),
                selectinload(Complaint.ai_analysis),
                selectinload(Complaint.history),
                selectinload(Complaint.comments).selectinload(ComplaintComment.user),
            )
            .where(Complaint.id == complaint_id)
        )
        result = await self.db.execute(stmt)
        return result.scalars().first()

    async def get_by_tracking_number(self, tracking_number: str) -> Optional[Complaint]:
        stmt = select(Complaint).where(Complaint.tracking_number == tracking_number)
        result = await self.db.execute(stmt)
        return result.scalars().first()

    async def get_filtered(
        self,
        skip: int = 0,
        limit: int = 50,
        status: Optional[str] = None,
        severity: Optional[str] = None,
        risk_level: Optional[str] = None,
        category: Optional[str] = None,
        search: Optional[str] = None,
    ) -> Tuple[List[Complaint], int]:
        stmt = select(Complaint).options(
            selectinload(Complaint.creator),
            selectinload(Complaint.assignee),
            selectinload(Complaint.ai_analysis)
        )

        filters = []
        if status:
            filters.append(Complaint.status == status)
        if severity:
            filters.append(Complaint.severity == severity)
        if risk_level:
            filters.append(Complaint.risk_level == risk_level)
        if category:
            filters.append(Complaint.category == category)
        if search:
            search_pattern = f"%{search}%"
            filters.append(
                or_(
                    Complaint.tracking_number.ilike(search_pattern),
                    Complaint.title.ilike(search_pattern),
                    Complaint.product_name.ilike(search_pattern),
                    Complaint.batch_number.ilike(search_pattern),
                    Complaint.raw_text.ilike(search_pattern),
                )
            )

        if filters:
            stmt = stmt.where(*filters)

        # Count total
        count_stmt = select(func.count(Complaint.id))
        if filters:
            count_stmt = count_stmt.where(*filters)
        total_result = await self.db.execute(count_stmt)
        total = total_result.scalar_one()

        stmt = stmt.order_by(desc(Complaint.created_at)).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return result.scalars().all(), total

    async def get_all_embeddings() -> List[Tuple[int, str, List[float]]]:
        stmt = select(Complaint.id, Complaint.tracking_number, Complaint.embedding).where(Complaint.embedding.isnot(None))
        result = await self.db.execute(stmt)
        return [(row[0], row[1], row[2]) for row in result.all() if row[2] is not None]

    async def create_attachment(self, attachment_data: dict) -> ComplaintAttachment:
        attachment = ComplaintAttachment(**attachment_data)
        self.db.add(attachment)
        await self.db.commit()
        await self.db.refresh(attachment)
        return attachment

    async def add_comment(self, comment_data: dict) -> ComplaintComment:
        comment = ComplaintComment(**comment_data)
        self.db.add(comment)
        await self.db.commit()
        await self.db.refresh(comment)
        return comment

    async def record_history(self, history_data: dict) -> ComplaintHistory:
        history = ComplaintHistory(**history_data)
        self.db.add(history)
        await self.db.commit()
        return history

    async def get_dashboard_metrics(self) -> dict:
        total_stmt = select(func.count(Complaint.id))
        total = (await self.db.execute(total_stmt)).scalar_one()

        open_stmt = select(func.count(Complaint.id)).where(Complaint.status.in_([ComplaintStatus.NEW, ComplaintStatus.UNDER_INVESTIGATION, ComplaintStatus.CAPA_REQUIRED]))
        open_count = (await self.db.execute(open_stmt)).scalar_one()

        closed_stmt = select(func.count(Complaint.id)).where(Complaint.status == ComplaintStatus.CLOSED)
        closed_count = (await self.db.execute(closed_stmt)).scalar_one()

        critical_stmt = select(func.count(Complaint.id)).where(Complaint.severity == ComplaintSeverity.CRITICAL)
        critical_count = (await self.db.execute(critical_stmt)).scalar_one()

        high_risk_stmt = select(func.count(Complaint.id)).where(Complaint.risk_level == RiskLevel.HIGH)
        high_risk_count = (await self.db.execute(high_risk_stmt)).scalar_one()

        # Category breakdown
        cat_stmt = select(Complaint.category, func.count(Complaint.id)).group_by(Complaint.category)
        cat_res = await self.db.execute(cat_stmt)
        categories = {str(r[0].value if hasattr(r[0], "value") else r[0]): r[1] for r in cat_res.all()}

        # Risk breakdown
        risk_stmt = select(Complaint.risk_level, func.count(Complaint.id)).group_by(Complaint.risk_level)
        risk_res = await self.db.execute(risk_stmt)
        risks = {str(r[0].value if hasattr(r[0], "value") else r[0]): r[1] for r in risk_res.all()}

        return {
            "total_complaints": total,
            "open_complaints": open_count,
            "closed_complaints": closed_count,
            "critical_complaints": critical_count,
            "high_risk_complaints": high_risk_count,
            "categories": categories,
            "risks": risks,
        }
