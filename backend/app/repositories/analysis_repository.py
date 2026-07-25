from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.analysis import ComplaintAIAnalysis
from app.repositories.base_repository import BaseRepository

class AnalysisRepository(BaseRepository[ComplaintAIAnalysis]):
    def __init__(self, db: AsyncSession):
        super().__init__(ComplaintAIAnalysis, db)

    async def get_by_complaint_id(self, complaint_id: int) -> Optional[ComplaintAIAnalysis]:
        stmt = select(ComplaintAIAnalysis).where(ComplaintAIAnalysis.complaint_id == complaint_id)
        result = await self.db.execute(stmt)
        return result.scalars().first()

    async def upsert_analysis(self, complaint_id: int, analysis_data: dict) -> ComplaintAIAnalysis:
        existing = await self.get_by_complaint_id(complaint_id)
        if existing:
            for key, value in analysis_data.items():
                setattr(existing, key, value)
            await self.db.commit()
            await self.db.refresh(existing)
            return existing
        else:
            analysis_data["complaint_id"] = complaint_id
            return await self.create(analysis_data)
