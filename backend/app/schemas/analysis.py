from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel

class AIAnalysisResponse(BaseModel):
    id: int
    complaint_id: int
    summary: str
    confidence_score: float
    detected_category: str
    predicted_severity: str
    predicted_risk: str
    
    is_duplicate: bool
    duplicate_of_id: Optional[int] = None
    similarity_score: float = 0.0
    
    root_causes: List[Any] = []
    capa_recommendations: List[Any] = []
    investigation_questions: List[str] = []
    completeness_score: float = 0.9
    missing_fields: List[str] = []
    suggested_next_actions: List[str] = []
    
    ai_explanation: Optional[str] = None
    reasoning: Optional[str] = None
    supporting_evidence: Optional[List[Any]] = []
    affected_fields: Optional[List[str]] = []
    
    model_used: str = "gemma2-9b-it"
    processing_timeline: Optional[Dict[str, str]] = {}
    
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
