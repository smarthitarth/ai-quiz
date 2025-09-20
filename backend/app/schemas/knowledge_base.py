from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class KnowledgeBaseBase(BaseModel):
    name: str
    description: Optional[str] = None
    is_public: bool = False


class KnowledgeBaseCreate(KnowledgeBaseBase):
    pass


class KnowledgeBaseUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_public: Optional[bool] = None


class KnowledgeBaseResponse(KnowledgeBaseBase):
    id: str
    owner_id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class KnowledgeBaseWithTopics(KnowledgeBaseResponse):
    topics: List["TopicResponse"] = [] 