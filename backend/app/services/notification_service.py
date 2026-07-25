import logging
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.notification_repository import NotificationRepository

logger = logging.getLogger(__name__)

class NotificationService:
    async def create_notification(
        self,
        db: AsyncSession,
        user_id: int,
        title: str,
        message: str,
        notif_type: str = "info",
        link: str = None
    ):
        repo = NotificationRepository(db)
        notif = await repo.create({
            "user_id": user_id,
            "title": title,
            "message": message,
            "type": notif_type,
            "link": link,
            "is_read": False
        })
        logger.info(f"Notification created for User ID {user_id}: {title}")
        return notif

    async def notify_ai_completion(self, db: AsyncSession, user_id: int, complaint_id: int, tracking_num: str):
        return await self.create_notification(
            db,
            user_id=user_id,
            title="AI Analysis Completed",
            message=f"AI workflow analysis completed for complaint {tracking_num}.",
            notif_type="success",
            link=f"/complaints/{complaint_id}"
        )

    async def notify_critical_alert(self, db: AsyncSession, user_id: int, complaint_id: int, tracking_num: str):
        return await self.create_notification(
            db,
            user_id=user_id,
            title="CRITICAL COMPLAINT ALERT",
            message=f"Critical severity complaint flagged: {tracking_num}. Immediate QA quarantine review required.",
            notif_type="alert",
            link=f"/complaints/{complaint_id}"
        )

notification_service = NotificationService()
