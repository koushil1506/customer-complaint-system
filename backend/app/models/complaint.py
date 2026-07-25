import enum
from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, ForeignKey, Float, JSON, Boolean
from sqlalchemy.orm import relationship
from app.core.config.database import Base

class ComplaintStatus(str, enum.Enum):
    NEW = "New"
    UNDER_INVESTIGATION = "Under Investigation"
    CAPA_REQUIRED = "CAPA Required"
    CLOSED = "Closed"
    REJECTED = "Rejected"

class ComplaintSeverity(str, enum.Enum):
    CRITICAL = "Critical"
    MAJOR = "Major"
    MINOR = "Minor"

class RiskLevel(str, enum.Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class ComplaintCategory(str, enum.Enum):
    PACKAGING = "Packaging"
    CONTAMINATION = "Contamination"
    LABELLING = "Labelling"
    EFFICACY = "Efficacy"
    PHYSICAL_DEFECT = "Physical Defect"
    OTHER = "Other"

class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)
    tracking_number = Column(String(50), unique=True, index=True, nullable=False)
    title = Column(String(255), nullable=False)
    product_name = Column(String(255), nullable=False)
    batch_number = Column(String(100), nullable=False)
    reporter_type = Column(String(100), default="Customer / Healthcare Provider")
    complainant_name = Column(String(255), nullable=True)
    complainant_contact = Column(String(255), nullable=True)
    
    status = Column(Enum(ComplaintStatus), default=ComplaintStatus.NEW, nullable=False, index=True)
    severity = Column(Enum(ComplaintSeverity), default=ComplaintSeverity.MAJOR, nullable=False)
    risk_level = Column(Enum(RiskLevel), default=RiskLevel.MEDIUM, nullable=False)
    category = Column(Enum(ComplaintCategory), default=ComplaintCategory.OTHER, nullable=False)
    
    raw_text = Column(Text, nullable=False)
    embedding = Column(JSON, nullable=True)  # Store vector embedding list
    
    created_by_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    assigned_to_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), index=True)
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    # Relationships
    creator = relationship("User", foreign_keys=[created_by_id], back_populates="created_complaints")
    assignee = relationship("User", foreign_keys=[assigned_to_id], back_populates="assigned_complaints")
    attachments = relationship("ComplaintAttachment", back_populates="complaint", cascade="all, delete-orphan")
    ai_analysis = relationship("ComplaintAIAnalysis", foreign_keys="ComplaintAIAnalysis.complaint_id", back_populates="complaint", uselist=False, cascade="all, delete-orphan")
    history = relationship("ComplaintHistory", back_populates="complaint", cascade="all, delete-orphan")
    comments = relationship("ComplaintComment", back_populates="complaint", cascade="all, delete-orphan")


class ComplaintAttachment(Base):
    __tablename__ = "complaint_attachments"

    id = Column(Integer, primary_key=True, index=True)
    complaint_id = Column(Integer, ForeignKey("complaints.id"), nullable=False)
    filename = Column(String(255), nullable=False)
    file_type = Column(String(100), nullable=False)
    file_size = Column(Integer, nullable=False)
    storage_path = Column(String(500), nullable=False)
    extracted_text = Column(Text, nullable=True)
    uploaded_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    complaint = relationship("Complaint", back_populates="attachments")


class ComplaintHistory(Base):
    __tablename__ = "complaint_history"

    id = Column(Integer, primary_key=True, index=True)
    complaint_id = Column(Integer, ForeignKey("complaints.id"), nullable=False)
    action = Column(String(100), nullable=False)
    changed_by_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    previous_state = Column(JSON, nullable=True)
    new_state = Column(JSON, nullable=True)
    timestamp = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    complaint = relationship("Complaint", back_populates="history")


class ComplaintComment(Base):
    __tablename__ = "complaint_comments"

    id = Column(Integer, primary_key=True, index=True)
    complaint_id = Column(Integer, ForeignKey("complaints.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    comment_text = Column(Text, nullable=False)
    is_ai_generated = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    complaint = relationship("Complaint", back_populates="comments")
    user = relationship("User", back_populates="comments")
