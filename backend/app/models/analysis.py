from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float, JSON, Boolean
from sqlalchemy.orm import relationship
from app.core.config.database import Base

class ComplaintAIAnalysis(Base):
    __tablename__ = "complaint_ai_analyses"

    id = Column(Integer, primary_key=True, index=True)
    complaint_id = Column(Integer, ForeignKey("complaints.id"), unique=True, nullable=False)
    
    summary = Column(Text, nullable=False)
    confidence_score = Column(Float, default=0.85)
    detected_category = Column(String(100), nullable=False)
    predicted_severity = Column(String(50), nullable=False)
    predicted_risk = Column(String(50), nullable=False)
    
    # Duplicate detection fields
    is_duplicate = Column(Boolean, default=False)
    duplicate_of_id = Column(Integer, ForeignKey("complaints.id"), nullable=True)
    similarity_score = Column(Float, default=0.0)
    
    # Structured AI recommendations
    root_causes = Column(JSON, nullable=False, default=list)          # list of dicts/strings
    capa_recommendations = Column(JSON, nullable=False, default=list) # list of dicts/strings
    investigation_questions = Column(JSON, nullable=False, default=list) # list of strings
    completeness_score = Column(Float, default=0.90)
    missing_fields = Column(JSON, nullable=False, default=list)
    suggested_next_actions = Column(JSON, nullable=False, default=list)
    
    # Explainability payload
    ai_explanation = Column(Text, nullable=True)
    reasoning = Column(Text, nullable=True)
    supporting_evidence = Column(JSON, nullable=True, default=list)
    affected_fields = Column(JSON, nullable=True, default=list)
    
    # Execution metadata & processing timeline
    model_used = Column(String(100), default="gemma2-9b-it")
    processing_timeline = Column(JSON, nullable=True, default=dict) # {"ocr": timestamp, "summary": timestamp, ...}
    
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    # Relationships
    complaint = relationship("Complaint", foreign_keys=[complaint_id], back_populates="ai_analysis")
    duplicate_of = relationship("Complaint", foreign_keys=[duplicate_of_id])
