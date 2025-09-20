from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Integer, Enum, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
import enum
from app.core.database import Base


class BloomLevel(str, enum.Enum):
    REMEMBER = "remember"
    UNDERSTAND = "understand"
    APPLY = "apply"
    ANALYZE = "analyze"
    EVALUATE = "evaluate"
    CREATE = "create"


class Question(Base):
    __tablename__ = "questions"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    question_text = Column(Text, nullable=False)
    options = Column(JSON, nullable=False)  # Array of answer options
    correct_answer = Column(Integer, nullable=False)  # Index of correct answer
    explanation = Column(Text)
    difficulty_level = Column(String(20))
    bloom_level = Column(Enum(BloomLevel))
    topic_id = Column(String(36), ForeignKey("topics.id"), nullable=False)
    created_by = Column(String(36), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    topic = relationship("Topic", back_populates="questions")
    creator = relationship("User", back_populates="created_questions")
    user_progress = relationship("UserProgress", back_populates="question", cascade="all, delete-orphan") 