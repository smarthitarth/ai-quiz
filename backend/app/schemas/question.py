from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.models.question import BloomLevel


class QuestionBase(BaseModel):
    question_text: str
    options: List[str]
    correct_answer: int
    explanation: Optional[str] = None
    difficulty_level: Optional[str] = None
    bloom_level: Optional[BloomLevel] = None


class QuestionCreate(QuestionBase):
    topic_id: str


class QuestionUpdate(BaseModel):
    question_text: Optional[str] = None
    options: Optional[List[str]] = None
    correct_answer: Optional[int] = None
    explanation: Optional[str] = None
    difficulty_level: Optional[str] = None
    bloom_level: Optional[BloomLevel] = None


class QuestionResponse(QuestionBase):
    id: str
    topic_id: str
    created_by: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class QuestionWithProgress(QuestionResponse):
    user_progress: Optional["UserProgressResponse"] = None 