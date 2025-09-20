from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date
from decimal import Decimal


class UserProgressBase(BaseModel):
    ease_factor: Decimal = Decimal("2.5")
    interval: int = 0
    repetitions: int = 0
    next_review_date: Optional[date] = None
    quality_history: List[int] = []


class UserProgressCreate(UserProgressBase):
    user_id: str
    question_id: str


class UserProgressUpdate(BaseModel):
    ease_factor: Optional[Decimal] = None
    interval: Optional[int] = None
    repetitions: Optional[int] = None
    next_review_date: Optional[date] = None
    quality_history: Optional[List[int]] = None


class UserProgressResponse(UserProgressBase):
    id: str
    user_id: str
    question_id: str
    last_review_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class AnswerSubmission(BaseModel):
    question_id: str
    selected_answer: int
    quality_rating: int  # 0-5 scale for SuperMemo
    response_time: Optional[int] = None  # milliseconds


class AnswerResponse(BaseModel):
    correct: bool
    explanation: str
    progress: UserProgressResponse
    next_review_date: date


class DueQuestionResponse(BaseModel):
    id: str
    question_text: str
    options: List[str]
    topic_id: str
    topic_name: str
    progress: Optional[UserProgressResponse] = None


class LearningSessionResponse(BaseModel):
    session_id: str
    questions: List[DueQuestionResponse]
    total_due: int 