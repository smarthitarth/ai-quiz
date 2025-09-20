from sqlalchemy import Column, String, DateTime, ForeignKey, Integer, Date, Numeric, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
from app.core.database import Base


class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    question_id = Column(String(36), ForeignKey("questions.id"), nullable=False)
    ease_factor = Column(Numeric(3, 2), default=2.5)  # SuperMemo ease factor
    interval = Column(Integer, default=0)  # Days until next review
    repetitions = Column(Integer, default=0)  # Number of successful repetitions
    next_review_date = Column(Date)  # Next review date
    last_review_date = Column(DateTime(timezone=True))  # Last review timestamp
    quality_history = Column(JSON, default=list)  # Array of quality scores
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    user = relationship("User", back_populates="progress")
    question = relationship("Question", back_populates="user_progress") 