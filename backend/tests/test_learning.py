import pytest
from datetime import date, datetime, timedelta
from decimal import Decimal
from app.services.learning_service import LearningService
from app.models.question import Question, BloomLevel
from app.models.topic import Topic, DifficultyLevel
from app.models.user_progress import UserProgress
from app.models.user import User, UserRole
from app.models.knowledge_base import KnowledgeBase
from app.core.security import get_password_hash
from app.schemas.learning import AnswerSubmission
import uuid


class TestLearningService:
    """Test learning service functionality"""
    
    def test_get_due_questions_with_existing_progress(self, db_session):
        """Test getting due questions when user has existing progress"""
        # Create test data
        user = User(
            id=str(uuid.uuid4()),
            email="test@example.com",
            username="testuser",
            password_hash=get_password_hash("password"),
            role=UserRole.STUDENT
        )
        db_session.add(user)
        
        kb = KnowledgeBase(
            id=str(uuid.uuid4()),
            name="Test KB",
            owner_id=user.id,
            is_public=True
        )
        db_session.add(kb)
        
        topic = Topic(
            id=str(uuid.uuid4()),
            name="Test Topic",
            knowledge_base_id=kb.id,
            difficulty_level=DifficultyLevel.BEGINNER
        )
        db_session.add(topic)
        
        question = Question(
            id=str(uuid.uuid4()),
            question_text="Test question?",
            options=["A", "B", "C", "D"],
            correct_answer=1,
            topic_id=topic.id,
            created_by=user.id
        )
        db_session.add(question)
        
        # Create progress entry that's due today
        progress = UserProgress(
            id=str(uuid.uuid4()),
            user_id=user.id,
            question_id=question.id,
            ease_factor=Decimal("2.5"),
            interval=1,
            repetitions=1,
            next_review_date=date.today(),
            quality_history=[4]
        )
        db_session.add(progress)
        
        db_session.commit()
        
        # Test getting due questions
        service = LearningService(db_session)
        result = service.get_due_questions(str(user.id), limit=10)
        
        assert result.session_id is not None
        assert len(result.questions) == 1
        assert result.total_due == 1
        assert result.questions[0].id == str(question.id)
        assert result.questions[0].question_text == "Test question?"
        assert result.questions[0].topic_name == "Test Topic"
    
    def test_get_due_questions_no_progress(self, db_session):
        """Test getting due questions when user has no progress (new questions)"""
        # Create test data
        user = User(
            id=str(uuid.uuid4()),
            email="test@example.com",
            username="testuser",
            password_hash=get_password_hash("password"),
            role=UserRole.STUDENT
        )
        db_session.add(user)
        
        kb = KnowledgeBase(
            id=str(uuid.uuid4()),
            name="Test KB",
            owner_id=user.id,
            is_public=True
        )
        db_session.add(kb)
        
        topic = Topic(
            id=str(uuid.uuid4()),
            name="Test Topic",
            knowledge_base_id=kb.id,
            difficulty_level=DifficultyLevel.BEGINNER
        )
        db_session.add(topic)
        
        question = Question(
            id=str(uuid.uuid4()),
            question_text="Test question?",
            options=["A", "B", "C", "D"],
            correct_answer=1,
            topic_id=topic.id,
            created_by=user.id
        )
        db_session.add(question)
        
        db_session.commit()
        
        # Test getting due questions (should get new questions)
        service = LearningService(db_session)
        result = service.get_due_questions(str(user.id), limit=10)
        
        assert result.session_id is not None
        assert len(result.questions) == 1
        assert result.total_due == 1
        assert result.questions[0].id == str(question.id)
        assert result.questions[0].progress is None  # No progress for new questions
    
    def test_get_due_questions_not_due(self, db_session):
        """Test getting due questions when questions are not due yet"""
        # Create test data
        user = User(
            id=str(uuid.uuid4()),
            email="test@example.com",
            username="testuser",
            password_hash=get_password_hash("password"),
            role=UserRole.STUDENT
        )
        db_session.add(user)
        
        kb = KnowledgeBase(
            id=str(uuid.uuid4()),
            name="Test KB",
            owner_id=user.id,
            is_public=True
        )
        db_session.add(kb)
        
        topic = Topic(
            id=str(uuid.uuid4()),
            name="Test Topic",
            knowledge_base_id=kb.id,
            difficulty_level=DifficultyLevel.BEGINNER
        )
        db_session.add(topic)
        
        question = Question(
            id=str(uuid.uuid4()),
            question_text="Test question?",
            options=["A", "B", "C", "D"],
            correct_answer=1,
            topic_id=topic.id,
            created_by=user.id
        )
        db_session.add(question)
        
        # Create progress entry that's not due yet
        progress = UserProgress(
            id=str(uuid.uuid4()),
            user_id=user.id,
            question_id=question.id,
            ease_factor=Decimal("2.5"),
            interval=7,
            repetitions=2,
            next_review_date=date.today() + timedelta(days=7),
            quality_history=[4, 5]
        )
        db_session.add(progress)
        
        db_session.commit()
        
        # Test getting due questions (should get new questions since none are due)
        service = LearningService(db_session)
        result = service.get_due_questions(str(user.id), limit=10)
        
        assert result.session_id is not None
        assert len(result.questions) == 0  # No questions due
        assert result.total_due == 0
    
    def test_submit_answer_correct(self, db_session):
        """Test submitting a correct answer"""
        # Create test data
        user = User(
            id=str(uuid.uuid4()),
            email="test@example.com",
            username="testuser",
            password_hash=get_password_hash("password"),
            role=UserRole.STUDENT
        )
        db_session.add(user)
        
        kb = KnowledgeBase(
            id=str(uuid.uuid4()),
            name="Test KB",
            owner_id=user.id,
            is_public=True
        )
        db_session.add(kb)
        
        topic = Topic(
            id=str(uuid.uuid4()),
            name="Test Topic",
            knowledge_base_id=kb.id,
            difficulty_level=DifficultyLevel.BEGINNER
        )
        db_session.add(topic)
        
        question = Question(
            id=str(uuid.uuid4()),
            question_text="What is 2 + 2?",
            options=["3", "4", "5", "6"],
            correct_answer=1,  # "4" is at index 1
            explanation="2 + 2 equals 4",
            topic_id=topic.id,
            created_by=user.id
        )
        db_session.add(question)
        
        db_session.commit()
        
        # Submit correct answer
        service = LearningService(db_session)
        answer_data = AnswerSubmission(
            question_id=str(question.id),
            selected_answer=1,  # Correct answer
            quality_rating=5,  # Perfect score
            response_time=2000
        )
        
        result = service.submit_answer(str(user.id), answer_data)
        
        assert result.correct == True
        assert "2 + 2 equals 4" in result.explanation
        assert result.progress is not None
        assert result.progress.ease_factor > Decimal("2.5")  # Should increase
        assert result.progress.repetitions == 1
        assert result.progress.interval == 1  # First repetition
    
    def test_submit_answer_incorrect(self, db_session):
        """Test submitting an incorrect answer"""
        # Create test data
        user = User(
            id=str(uuid.uuid4()),
            email="test@example.com",
            username="testuser",
            password_hash=get_password_hash("password"),
            role=UserRole.STUDENT
        )
        db_session.add(user)
        
        kb = KnowledgeBase(
            id=str(uuid.uuid4()),
            name="Test KB",
            owner_id=user.id,
            is_public=True
        )
        db_session.add(kb)
        
        topic = Topic(
            id=str(uuid.uuid4()),
            name="Test Topic",
            knowledge_base_id=kb.id,
            difficulty_level=DifficultyLevel.BEGINNER
        )
        db_session.add(topic)
        
        question = Question(
            id=str(uuid.uuid4()),
            question_text="What is 2 + 2?",
            options=["3", "4", "5", "6"],
            correct_answer=1,  # "4" is at index 1
            explanation="2 + 2 equals 4",
            topic_id=topic.id,
            created_by=user.id
        )
        db_session.add(question)
        
        db_session.commit()
        
        # Submit incorrect answer
        service = LearningService(db_session)
        answer_data = AnswerSubmission(
            question_id=str(question.id),
            selected_answer=0,  # Wrong answer
            quality_rating=2,  # Poor score
            response_time=5000
        )
        
        result = service.submit_answer(str(user.id), answer_data)
        
        assert result.correct == False
        assert "2 + 2 equals 4" in result.explanation
        assert result.progress is not None
        assert result.progress.ease_factor < Decimal("2.5")  # Should decrease
        assert result.progress.repetitions == 0  # Should reset
        assert result.progress.interval == 1  # Should reset to 1 day
    
    def test_submit_answer_with_existing_progress(self, db_session):
        """Test submitting answer when user already has progress"""
        # Create test data
        user = User(
            id=str(uuid.uuid4()),
            email="test@example.com",
            username="testuser",
            password_hash=get_password_hash("password"),
            role=UserRole.STUDENT
        )
        db_session.add(user)
        
        kb = KnowledgeBase(
            id=str(uuid.uuid4()),
            name="Test KB",
            owner_id=user.id,
            is_public=True
        )
        db_session.add(kb)
        
        topic = Topic(
            id=str(uuid.uuid4()),
            name="Test Topic",
            knowledge_base_id=kb.id,
            difficulty_level=DifficultyLevel.BEGINNER
        )
        db_session.add(topic)
        
        question = Question(
            id=str(uuid.uuid4()),
            question_text="What is 2 + 2?",
            options=["3", "4", "5", "6"],
            correct_answer=1,
            explanation="2 + 2 equals 4",
            topic_id=topic.id,
            created_by=user.id
        )
        db_session.add(question)
        
        # Create existing progress
        progress = UserProgress(
            id=str(uuid.uuid4()),
            user_id=user.id,
            question_id=question.id,
            ease_factor=Decimal("2.5"),
            interval=6,
            repetitions=2,
            next_review_date=date.today(),
            quality_history=[4, 5]
        )
        db_session.add(progress)
        
        db_session.commit()
        
        # Submit answer
        service = LearningService(db_session)
        answer_data = AnswerSubmission(
            question_id=str(question.id),
            selected_answer=1,  # Correct answer
            quality_rating=4,  # Good score
            response_time=3000
        )
        
        result = service.submit_answer(str(user.id), answer_data)
        
        assert result.correct == True
        assert result.progress.repetitions == 3  # Should increment
        assert result.progress.interval == 15  # 6 * 2.5 = 15
        assert len(result.progress.quality_history) == 3  # Should add new rating
    
    def test_get_user_progress_overall(self, db_session):
        """Test getting overall user progress"""
        # Create test data
        user = User(
            id=str(uuid.uuid4()),
            email="test@example.com",
            username="testuser",
            password_hash=get_password_hash("password"),
            role=UserRole.STUDENT
        )
        db_session.add(user)
        
        kb = KnowledgeBase(
            id=str(uuid.uuid4()),
            name="Test KB",
            owner_id=user.id,
            is_public=True
        )
        db_session.add(kb)
        
        topic = Topic(
            id=str(uuid.uuid4()),
            name="Test Topic",
            knowledge_base_id=kb.id,
            difficulty_level=DifficultyLevel.BEGINNER
        )
        db_session.add(topic)
        
        question = Question(
            id=str(uuid.uuid4()),
            question_text="Test question?",
            options=["A", "B", "C", "D"],
            correct_answer=1,
            topic_id=topic.id,
            created_by=user.id
        )
        db_session.add(question)
        
        # Create progress
        progress = UserProgress(
            id=str(uuid.uuid4()),
            user_id=user.id,
            question_id=question.id,
            ease_factor=Decimal("2.5"),
            interval=6,
            repetitions=2,
            next_review_date=date.today(),
            quality_history=[4, 5]
        )
        db_session.add(progress)
        
        db_session.commit()
        
        # Test getting overall progress
        service = LearningService(db_session)
        result = service.get_user_progress(str(user.id))
        
        assert result["total_questions"] == 1
        assert result["questions_learned"] == 1
        assert result["mastery_level"] == 1.0
        assert result["average_ease_factor"] == 2.5
    
    def test_get_user_progress_no_progress(self, db_session):
        """Test getting user progress when no progress exists"""
        user = User(
            id=str(uuid.uuid4()),
            email="test@example.com",
            username="testuser",
            password_hash=get_password_hash("password"),
            role=UserRole.STUDENT
        )
        db_session.add(user)
        db_session.commit()
        
        service = LearningService(db_session)
        result = service.get_user_progress(str(user.id))
        
        assert result["total_questions"] == 0
        assert result["questions_learned"] == 0
        assert result["mastery_level"] == 0.0
        assert result["average_ease_factor"] == 2.5
    
    def test_get_user_progress_by_topic(self, db_session):
        """Test getting user progress for specific topic"""
        # Create test data
        user = User(
            id=str(uuid.uuid4()),
            email="test@example.com",
            username="testuser",
            password_hash=get_password_hash("password"),
            role=UserRole.STUDENT
        )
        db_session.add(user)
        
        kb = KnowledgeBase(
            id=str(uuid.uuid4()),
            name="Test KB",
            owner_id=user.id,
            is_public=True
        )
        db_session.add(kb)
        
        topic1 = Topic(
            id=str(uuid.uuid4()),
            name="Topic 1",
            knowledge_base_id=kb.id,
            difficulty_level=DifficultyLevel.BEGINNER
        )
        db_session.add(topic1)
        
        topic2 = Topic(
            id=str(uuid.uuid4()),
            name="Topic 2",
            knowledge_base_id=kb.id,
            difficulty_level=DifficultyLevel.INTERMEDIATE
        )
        db_session.add(topic2)
        
        question1 = Question(
            id=str(uuid.uuid4()),
            question_text="Question 1?",
            options=["A", "B", "C", "D"],
            correct_answer=1,
            topic_id=topic1.id,
            created_by=user.id
        )
        db_session.add(question1)
        
        question2 = Question(
            id=str(uuid.uuid4()),
            question_text="Question 2?",
            options=["A", "B", "C", "D"],
            correct_answer=1,
            topic_id=topic2.id,
            created_by=user.id
        )
        db_session.add(question2)
        
        # Create progress for topic1 only
        progress = UserProgress(
            id=str(uuid.uuid4()),
            user_id=user.id,
            question_id=question1.id,
            ease_factor=Decimal("2.5"),
            interval=6,
            repetitions=2,
            next_review_date=date.today(),
            quality_history=[4, 5]
        )
        db_session.add(progress)
        
        db_session.commit()
        
        # Test getting progress for topic1
        service = LearningService(db_session)
        result = service.get_user_progress(str(user.id), str(topic1.id))
        
        assert result["total_questions"] == 1
        assert result["questions_learned"] == 1
        assert result["mastery_level"] == 1.0
        
        # Test getting progress for topic2 (should be empty)
        result = service.get_user_progress(str(user.id), str(topic2.id))
        
        assert result["total_questions"] == 0
        assert result["questions_learned"] == 0
        assert result["mastery_level"] == 0.0 