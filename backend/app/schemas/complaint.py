from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel
from app.models.complaint import ComplaintStatus, ComplaintSeverity, RiskLevel, ComplaintCategory
from app.schemas.user import UserResponse
from app.schemas.analysis import AIAnalysisResponse

class ComplaintAttachmentResponse(BaseModel):
    id: int
    filename: str
    file_type: str
    file_size: int
    uploaded_at: datetime

    class Config:
        from_attributes = True

class ComplaintCommentCreate(BaseModel):
    comment_text: str

class ComplaintCommentResponse(BaseModel):
    id: int
    user_id: int
    user: Optional[UserResponse] = None
    comment_text: str
    is_ai_generated: bool
    created_at: datetime

    class Config:
        from_attributes = True

class ComplaintHistoryResponse(BaseModel):
    id: int
    action: str
    changed_by_id: int
    previous_state: Optional[dict] = None
    new_state: Optional[dict] = None
    timestamp: datetime

    class Config:
        from_attributes = True

class ComplaintCreate(BaseModel):
    title: str
    product_name: str
    batch_number: str
    reporter_type: Optional[str] = "Customer / Healthcare Provider"
    complainant_name: Optional[str] = None
    complainant_contact: Optional[str] = None
    raw_text: str
    category: Optional[ComplaintCategory] = ComplaintCategory.OTHER

class ComplaintUpdate(BaseModel):
    title: Optional[str] = None
    status: Optional[ComplaintStatus] = None
    severity: Optional[ComplaintSeverity] = None
    risk_level: Optional[RiskLevel] = None
    category: Optional[ComplaintCategory] = None
    assigned_to_id: Optional[int] = None

class ComplaintResponse(BaseModel):
    id: int
    tracking_number: str
    title: str
    product_name: str
    batch_number: str
    reporter_type: str
    complainant_name: Optional[str] = None
    complainant_contact: Optional[str] = None
    status: ComplaintStatus
    severity: ComplaintSeverity
    risk_level: RiskLevel
    category: ComplaintCategory
    raw_text: str
    created_by_id: int
    assigned_to_id: Optional[int] = None
    creator: Optional[UserResponse] = None
    assignee: Optional[UserResponse] = None
    attachments: List[ComplaintAttachmentResponse] = []
    ai_analysis: Optional[AIAnalysisResponse] = None
    history: List[ComplaintHistoryResponse] = []
    comments: List[ComplaintCommentResponse] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class ComplaintListResponse(BaseModel):
    items: List[ComplaintResponse]
    total: int
    page: int
    size: int
