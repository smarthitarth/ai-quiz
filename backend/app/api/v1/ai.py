from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from app.core.database import get_db
from app.services.ai_service import AIService
from app.api.deps import get_current_active_user
from app.models.user import User
from pydantic import BaseModel

router = APIRouter(prefix="/ai", tags=["ai"])


class QuestionGenerationRequest(BaseModel):
    topic: str
    difficulty: str = "intermediate"
    count: int = 5


class ExplanationRequest(BaseModel):
    question: str
    user_answer: str
    correct_answer: str
    is_correct: bool


class QuestionImprovementRequest(BaseModel):
    question_text: str
    options: List[str]
    correct_answer: int


@router.post("/generate-questions")
def generate_questions(
    request: QuestionGenerationRequest,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Generate questions using AI"""
    try:
        ai_service = AIService()
        questions = ai_service.generate_questions(
            topic=request.topic,
            difficulty=request.difficulty,
            count=request.count
        )
        return {"questions": questions}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate questions: {str(e)}"
        )


@router.post("/generate-explanation")
def generate_explanation(
    request: ExplanationRequest,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Generate personalized explanation"""
    try:
        ai_service = AIService()
        explanation = ai_service.generate_explanation(
            question=request.question,
            user_answer=request.user_answer,
            correct_answer=request.correct_answer,
            is_correct=request.is_correct
        )
        return {"explanation": explanation}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate explanation: {str(e)}"
        )


@router.post("/improve-question")
def improve_question(
    request: QuestionImprovementRequest,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Improve an existing question using AI"""
    try:
        ai_service = AIService()
        improvement = ai_service.improve_question(
            question_text=request.question_text,
            options=request.options,
            correct_answer=request.correct_answer
        )
        return improvement
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to improve question: {str(e)}"
        ) 