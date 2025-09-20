from sqlalchemy.orm import relationship
from app.models.user import User, UserRole
from app.models.knowledge_base import KnowledgeBase
from app.models.topic import Topic, DifficultyLevel
from app.models.question import Question, BloomLevel
from app.models.user_progress import UserProgress

# Set up relationships
User.knowledge_bases = relationship("KnowledgeBase", back_populates="owner")
User.created_questions = relationship("Question", back_populates="creator")
User.progress = relationship("UserProgress", back_populates="user")

__all__ = [
    "User",
    "UserRole", 
    "KnowledgeBase",
    "Topic",
    "DifficultyLevel",
    "Question",
    "BloomLevel",
    "UserProgress"
] 