import enum
from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from sqlalchemy.orm import relationship
from app.core.config.database import Base

class UserRole(str, enum.Enum):
    ADMIN = "Admin"
    QA_MANAGER = "QA Manager"
    OPERATOR = "Operator"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.OPERATOR, nullable=False)
    department = Column(String(100), default="Quality Assurance")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    # Relationships
    created_complaints = relationship("Complaint", foreign_keys="Complaint.created_by_id", back_populates="creator")
    assigned_complaints = relationship("Complaint", foreign_keys="Complaint.assigned_to_id", back_populates="assignee")
    comments = relationship("ComplaintComment", back_populates="user")
    notifications = relationship("Notification", back_populates="user")
