from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional
from app.core.database import get_db
from app.services.learning_service import LearningService
from app.schemas.learning import AnswerSubmission, AnswerResponse, LearningSessionResponse
from app.api.deps import get_current_active_user
from app.models.user import User

router = APIRouter(prefix="/learn", tags=["learning"])


@router.get("/due-questions", response_model=LearningSessionResponse)
def get_due_questions(
    limit: int = 10,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get questions due for review"""
    learning_service = LearningService(db)
    return learning_service.get_due_questions(str(current_user.id), limit)


@router.post("/answer", response_model=AnswerResponse)
def submit_answer(
    answer_data: AnswerSubmission,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Submit an answer and update SuperMemo progress"""
    learning_service = LearningService(db)
    return learning_service.submit_answer(str(current_user.id), answer_data)


@router.get("/progress/{topic_id}")
def get_user_progress(
    topic_id: str,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get user's learning progress for a specific topic"""
    learning_service = LearningService(db)
    return learning_service.get_user_progress(str(current_user.id), topic_id)


@router.get("/progress")
def get_overall_progress(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get user's overall learning progress"""
    learning_service = LearningService(db)
    return learning_service.get_user_progress(str(current_user.id)) 