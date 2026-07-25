from typing import Optional, List
from pydantic import BaseModel

class ChatMessage(BaseModel):
    role: str # user or assistant
    content: str

class ComplaintChatRequest(BaseModel):
    complaint_id: int
    question: str
    chat_history: Optional[List[ChatMessage]] = []

class ComplaintChatResponse(BaseModel):
    answer: str
    context_used: Optional[str] = None
    suggested_followups: List[str] = []
