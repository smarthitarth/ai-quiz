from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.models.topic import DifficultyLevel


class TopicBase(BaseModel):
    name: str
    description: Optional[str] = None
    difficulty_level: DifficultyLevel = DifficultyLevel.BEGINNER


class TopicCreate(TopicBase):
    knowledge_base_id: str


class TopicUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    difficulty_level: Optional[DifficultyLevel] = None


class TopicResponse(TopicBase):
    id: str
    knowledge_base_id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class TopicWithQuestions(TopicResponse):
    questions: List["QuestionResponse"] = [] 