import pytest
import sys
import os
from pathlib import Path

# Add the backend directory to Python path
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.core.database import Base, get_db
import sys
import os
from pathlib import Path

# Add the backend directory to Python path
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))

# Import main app
from main import app
from app.core.config import settings
from app.models.user import User, UserRole
from app.models.knowledge_base import KnowledgeBase
from app.models.topic import Topic, DifficultyLevel
from app.models.question import Question, BloomLevel
from app.models.user_progress import UserProgress
from app.core.security import get_password_hash
import uuid
from datetime import datetime, date


# Create in-memory SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Override database dependency for testing"""
    try:
        db = TestingSessionLocal()
        # Create tables for testing
        Base.metadata.create_all(bind=engine)
        yield db
    finally:
        db.close()


# Override the database dependency
app.dependency_overrides[get_db] = override_get_db

# Create test client
client = TestClient(app)


@pytest.fixture(scope="function")
def db_session():
    """Create a fresh database session for each test"""
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    yield session
    session.close()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_user_data():
    """Test user data"""
    return {
        "email": "test@example.com",
        "username": "testuser",
        "password": "testpassword123",
        "role": UserRole.STUDENT
    }


@pytest.fixture
def test_teacher_data():
    """Test teacher data"""
    return {
        "email": "teacher@example.com",
        "username": "testteacher",
        "password": "testpassword123",
        "role": UserRole.TEACHER
    }


@pytest.fixture
def test_user(db_session, test_user_data):
    """Create a test user"""
    user = User(
        id=str(uuid.uuid4()),
        email=test_user_data["email"],
        username=test_user_data["username"],
        password_hash=get_password_hash(test_user_data["password"]),
        role=test_user_data["role"]
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture
def test_teacher(db_session, test_teacher_data):
    """Create a test teacher"""
    teacher = User(
        id=str(uuid.uuid4()),
        email=test_teacher_data["email"],
        username=test_teacher_data["username"],
        password_hash=get_password_hash(test_teacher_data["password"]),
        role=test_teacher_data["role"]
    )
    db_session.add(teacher)
    db_session.commit()
    db_session.refresh(teacher)
    return teacher


@pytest.fixture
def test_knowledge_base(db_session, test_teacher):
    """Create a test knowledge base"""
    kb = KnowledgeBase(
        id=str(uuid.uuid4()),
        name="Test Knowledge Base",
        description="A test knowledge base",
        owner_id=test_teacher.id,
        is_public=True
    )
    db_session.add(kb)
    db_session.commit()
    db_session.refresh(kb)
    return kb


@pytest.fixture
def test_topic(db_session, test_knowledge_base):
    """Create a test topic"""
    topic = Topic(
        id=str(uuid.uuid4()),
        name="Test Topic",
        description="A test topic",
        difficulty_level=DifficultyLevel.INTERMEDIATE,
        knowledge_base_id=test_knowledge_base.id
    )
    db_session.add(topic)
    db_session.commit()
    db_session.refresh(topic)
    return topic


@pytest.fixture
def test_question(db_session, test_topic, test_teacher):
    """Create a test question"""
    question = Question(
        id=str(uuid.uuid4()),
        question_text="What is 2 + 2?",
        options=["3", "4", "5", "6"],
        correct_answer=1,  # "4" is at index 1
        explanation="2 + 2 equals 4",
        difficulty_level="beginner",
        bloom_level=BloomLevel.REMEMBER,
        topic_id=test_topic.id,
        created_by=test_teacher.id
    )
    db_session.add(question)
    db_session.commit()
    db_session.refresh(question)
    return question


@pytest.fixture
def test_user_progress(db_session, test_user, test_question):
    """Create test user progress"""
    progress = UserProgress(
        id=str(uuid.uuid4()),
        user_id=test_user.id,
        question_id=test_question.id,
        ease_factor=2.5,
        interval=1,
        repetitions=1,
        next_review_date=date.today(),
        last_review_date=datetime.utcnow(),
        quality_history=[4, 5]
    )
    db_session.add(progress)
    db_session.commit()
    db_session.refresh(progress)
    return progress


@pytest.fixture
def auth_headers(test_user_data):
    """Get authentication headers for test user"""
    # Register user
    response = client.post("/api/v1/auth/register", json=test_user_data)
    assert response.status_code == 200
    
    # Login user
    login_data = {
        "email": test_user_data["email"],
        "password": test_user_data["password"]
    }
    response = client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 200
    
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def teacher_auth_headers(test_teacher_data):
    """Get authentication headers for test teacher"""
    # Register teacher
    response = client.post("/api/v1/auth/register", json=test_teacher_data)
    assert response.status_code == 200
    
    # Login teacher
    login_data = {
        "email": test_teacher_data["email"],
        "password": test_teacher_data["password"]
    }
    response = client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 200
    
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"} 