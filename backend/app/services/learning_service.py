from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from datetime import date, datetime
from typing import List, Optional
from decimal import Decimal
from app.models.question import Question
from app.models.user_progress import UserProgress
from app.models.topic import Topic
from app.models.user import User
from app.schemas.learning import AnswerSubmission, AnswerResponse, DueQuestionResponse, LearningSessionResponse
from app.algorithms.supermemo import SuperMemoAlgorithm
from fastapi import HTTPException, status
import uuid
from sqlalchemy import inspect


class LearningService:
    def __init__(self, db: Session):
        self.db = db
        self.supermemo = SuperMemoAlgorithm()
    
    def get_due_questions(self, user_id: str, limit: int = 10) -> LearningSessionResponse:
        """Get questions due for review for a user"""
        # Get all questions that are due for review
        due_questions = self.db.query(Question).join(
            UserProgress, 
            and_(
                Question.id == UserProgress.question_id,
                UserProgress.user_id == user_id,
                or_(
                    UserProgress.next_review_date <= date.today(),
                    UserProgress.next_review_date.is_(None)
                )
            )
        ).limit(limit).all()
        
        # If no due questions, get new questions
        if not due_questions:
            due_questions = self.get_new_questions(user_id, limit)
        
        # Format response
        session_id = str(uuid.uuid4())
        formatted_questions = []
        
        for question in due_questions:
            # Get progress for this question
            progress = self.db.query(UserProgress).filter(
                UserProgress.user_id == user_id,
                UserProgress.question_id == question.id
            ).first()
            
            # Get topic name
            topic = self.db.query(Topic).filter(Topic.id == question.topic_id).first()
            
            formatted_questions.append(DueQuestionResponse(
                id=str(question.id),
                question_text=question.question_text,
                options=question.options,
                topic_id=str(question.topic_id),
                topic_name=topic.name if topic else "Unknown Topic",
                progress=progress
            ))
        
        return LearningSessionResponse(
            session_id=session_id,
            questions=formatted_questions,
            total_due=len(formatted_questions)
        )
    
    def get_new_questions(self, user_id: str, limit: int = 10) -> List[Question]:
        """Get new questions that user hasn't seen before"""
        # Get questions that user hasn't made progress on
        new_questions = self.db.query(Question).outerjoin(
            UserProgress,
            and_(
                Question.id == UserProgress.question_id,
                UserProgress.user_id == user_id
            )
        ).filter(UserProgress.id.is_(None)).limit(limit).all()
        
        return new_questions
    
    def submit_answer(self, user_id: str, answer_data: AnswerSubmission) -> AnswerResponse:
        """Submit an answer and update SuperMemo progress"""
        # Get the question
        question = self.db.query(Question).filter(Question.id == answer_data.question_id).first()
        if not question:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Question not found"
            )
        
        # Check if answer is correct
        is_correct = answer_data.selected_answer == question.correct_answer
        
        # Get or create user progress
        progress = self.db.query(UserProgress).filter(
            UserProgress.user_id == user_id,
            UserProgress.question_id == answer_data.question_id
        ).first()
        
        if not progress:
            # Create new progress entry
            progress = UserProgress(
                user_id=user_id,
                question_id=answer_data.question_id,
                ease_factor=Decimal("2.5"),
                interval=0,
                repetitions=0,
                quality_history=[]
            )
            self.db.add(progress)
        
        # Update quality history
        progress.quality_history.append(answer_data.quality_rating)
        # Mark the field as modified so SQLAlchemy detects the change
        from sqlalchemy.orm.attributes import flag_modified
        flag_modified(progress, "quality_history")
        
        # Calculate new SuperMemo parameters
        sm_result = self.supermemo.calculate_next_review(
            quality=answer_data.quality_rating,
            ease_factor=progress.ease_factor,
            interval=progress.interval,
            repetitions=progress.repetitions
        )
        
        # Update progress
        progress.ease_factor = sm_result['ease_factor']
        progress.interval = sm_result['interval']
        progress.repetitions = sm_result['repetitions']
        progress.next_review_date = self.supermemo.get_next_review_date(sm_result['interval'])
        progress.last_review_date = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(progress)
        
        return AnswerResponse(
            correct=is_correct,
            explanation=question.explanation or "No explanation available",
            progress=progress,
            next_review_date=progress.next_review_date
        )
    
    def get_user_progress(self, user_id: str, topic_id: Optional[str] = None) -> dict:
        """Get user's learning progress"""
        query = self.db.query(UserProgress).filter(UserProgress.user_id == user_id)
        
        if topic_id:
            query = query.join(Question).filter(Question.topic_id == topic_id)
        
        progress_entries = query.all()
        
        if not progress_entries:
            return {
                "total_questions": 0,
                "questions_learned": 0,
                "mastery_level": 0.0,
                "average_ease_factor": 2.5
            }
        
        # Calculate statistics
        total_questions = len(progress_entries)
        questions_learned = len([p for p in progress_entries if p.repetitions > 0])
        mastery_level = questions_learned / total_questions if total_questions > 0 else 0.0
        average_ease_factor = sum(p.ease_factor for p in progress_entries) / len(progress_entries)
        
        return {
            "total_questions": total_questions,
            "questions_learned": questions_learned,
            "mastery_level": float(mastery_level),
            "average_ease_factor": float(average_ease_factor)
        } 