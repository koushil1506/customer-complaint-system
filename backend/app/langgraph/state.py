from typing import TypedDict, Optional, List, Dict, Any

class ComplaintState(TypedDict, total=False):
    complaint_id: Optional[int]
    product_name: str
    batch_number: str
    raw_text: str
    file_bytes: Optional[bytes]
    filename: Optional[str]
    
    # Processed states
    ocr_text: str
    clean_text: str
    is_valid: bool
    validation_missing: List[str]
    
    # Vector & duplicate detection
    embedding: List[float]
    is_duplicate: bool
    duplicate_of_id: Optional[int]
    similarity_score: float
    similar_matches: List[Dict[str, Any]]
    
    # AI Predictions
    summary: str
    confidence_score: float
    category: str
    severity: str
    risk_level: str
    reasoning: str
    supporting_evidence: List[str]
    affected_fields: List[str]
    
    # Recommendations & Audit
    root_causes: List[Dict[str, Any]]
    capa_recommendations: List[Dict[str, Any]]
    completeness_score: float
    missing_fields: List[str]
    investigation_questions: List[str]
    suggested_next_actions: List[str]
    status_recommendation: str
    
    # Execution Metadata & Timeline
    processing_timeline: Dict[str, str]
    model_used: str
    error: Optional[str]
