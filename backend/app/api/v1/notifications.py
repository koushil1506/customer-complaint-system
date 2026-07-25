from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config.database import get_db
from app.core.dependencies import get_current_user
from app.repositories.notification_repository import NotificationRepository
from app.schemas.notification import NotificationResponse

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.get("", response_model=List[NotificationResponse])
async def list_notifications(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    notif_repo = NotificationRepository(db)
    return await notif_repo.get_user_notifications(current_user.id)

@router.put("/read-all")
async def mark_notifications_read(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    notif_repo = NotificationRepository(db)
    await notif_repo.mark_all_as_read(current_user.id)
    return {"message": "All notifications marked as read"}
