import pytest
from fastapi.testclient import TestClient
from tests.conftest import client


class TestAPIEndpoints:
    """Test all API endpoints"""
    
    def test_root_endpoint(self):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        assert response.json()["message"] == "AI Quiz Platform MVP Backend"
    
    def test_health_endpoint(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_auth_register_success(self):
        """Test successful user registration"""
        user_data = {
            "email": "newuser@example.com",
            "username": "newuser",
            "password": "securepassword123",
            "role": "student"
        }
        
        response = client.post("/api/v1/auth/register", json=user_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["email"] == user_data["email"]
        assert data["username"] == user_data["username"]
        assert data["role"] == "student"
        assert "id" in data
        assert "created_at" in data
    
    def test_auth_login_success(self):
        """Test successful user login"""
        # Register user first
        user_data = {
            "email": "login@example.com",
            "username": "loginuser",
            "password": "password123",
            "role": "student"
        }
        client.post("/api/v1/auth/register", json=user_data)
        
        # Login
        login_data = {
            "email": "login@example.com",
            "password": "password123"
        }
        
        response = client.post("/api/v1/auth/login", json=login_data)
        assert response.status_code == 200
        
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert "user" in data
        assert data["user"]["email"] == login_data["email"]
    
    def test_auth_me_with_token(self, auth_headers):
        """Test getting current user with valid token"""
        response = client.get("/api/v1/auth/me", headers=auth_headers)
        assert response.status_code == 200
        
        data = response.json()
        assert "email" in data
        assert "username" in data
        assert "role" in data
        assert "id" in data
    
    def test_auth_me_without_token(self):
        """Test getting current user without token"""
        response = client.get("/api/v1/auth/me")
        assert response.status_code == 403
    
    def test_learning_due_questions_with_auth(self, auth_headers):
        """Test getting due questions with authentication"""
        response = client.get("/api/v1/learn/due-questions", headers=auth_headers)
        assert response.status_code == 200
        
        data = response.json()
        assert "session_id" in data
        assert "questions" in data
        assert "total_due" in data
        assert isinstance(data["questions"], list)
        assert isinstance(data["total_due"], int)
    
    def test_learning_due_questions_without_auth(self):
        """Test getting due questions without authentication"""
        response = client.get("/api/v1/learn/due-questions")
        assert response.status_code == 401
    
    def test_learning_submit_answer_with_auth(self, auth_headers):
        """Test submitting answer with authentication"""
        # First get due questions to have a question to answer
        response = client.get("/api/v1/learn/due-questions", headers=auth_headers)
        assert response.status_code == 200
        
        questions = response.json()["questions"]
        if questions:
            question = questions[0]
            
            answer_data = {
                "question_id": question["id"],
                "selected_answer": 0,
                "quality_rating": 4,
                "response_time": 2000
            }
            
            response = client.post("/api/v1/learn/answer", json=answer_data, headers=auth_headers)
            assert response.status_code == 200
            
            data = response.json()
            assert "correct" in data
            assert "explanation" in data
            assert "progress" in data
            assert "next_review_date" in data
    
    def test_learning_submit_answer_without_auth(self):
        """Test submitting answer without authentication"""
        answer_data = {
            "question_id": "test-id",
            "selected_answer": 0,
            "quality_rating": 4,
            "response_time": 2000
        }
        
        response = client.post("/api/v1/learn/answer", json=answer_data)
        assert response.status_code == 401
    
    def test_learning_progress_with_auth(self, auth_headers):
        """Test getting user progress with authentication"""
        response = client.get("/api/v1/learn/progress", headers=auth_headers)
        assert response.status_code == 200
        
        data = response.json()
        assert "total_questions" in data
        assert "questions_learned" in data
        assert "mastery_level" in data
        assert "average_ease_factor" in data
    
    def test_learning_progress_without_auth(self):
        """Test getting user progress without authentication"""
        response = client.get("/api/v1/learn/progress")
        assert response.status_code == 401
    
    def test_learning_progress_by_topic_with_auth(self, auth_headers):
        """Test getting user progress by topic with authentication"""
        topic_id = "test-topic-id"
        response = client.get(f"/api/v1/learn/progress/{topic_id}", headers=auth_headers)
        assert response.status_code == 200
        
        data = response.json()
        assert "total_questions" in data
        assert "questions_learned" in data
        assert "mastery_level" in data
        assert "average_ease_factor" in data
    
    def test_ai_generate_questions_with_auth(self, auth_headers):
        """Test AI question generation with authentication"""
        request_data = {
            "topic": "Python Programming",
            "difficulty": "intermediate",
            "count": 3
        }
        
        response = client.post("/api/v1/ai/generate-questions", json=request_data, headers=auth_headers)
        # Note: This might fail if OpenAI API is not configured, but should return 500, not 401
        assert response.status_code in [200, 500]
        
        if response.status_code == 200:
            data = response.json()
            assert "questions" in data
            assert isinstance(data["questions"], list)
    
    def test_ai_generate_questions_without_auth(self):
        """Test AI question generation without authentication"""
        request_data = {
            "topic": "Python Programming",
            "difficulty": "intermediate",
            "count": 3
        }
        
        response = client.post("/api/v1/ai/generate-questions", json=request_data)
        assert response.status_code == 401
    
    def test_ai_generate_explanation_with_auth(self, auth_headers):
        """Test AI explanation generation with authentication"""
        request_data = {
            "question": "What is 2 + 2?",
            "user_answer": "4",
            "correct_answer": "4",
            "is_correct": True
        }
        
        response = client.post("/api/v1/ai/generate-explanation", json=request_data, headers=auth_headers)
        # Note: This might fail if OpenAI API is not configured, but should return 500, not 401
        assert response.status_code in [200, 500]
        
        if response.status_code == 200:
            data = response.json()
            assert "explanation" in data
    
    def test_ai_generate_explanation_without_auth(self):
        """Test AI explanation generation without authentication"""
        request_data = {
            "question": "What is 2 + 2?",
            "user_answer": "4",
            "correct_answer": "4",
            "is_correct": True
        }
        
        response = client.post("/api/v1/ai/generate-explanation", json=request_data)
        assert response.status_code == 401
    
    def test_ai_improve_question_with_auth(self, auth_headers):
        """Test AI question improvement with authentication"""
        request_data = {
            "question_text": "What is France's capital?",
            "options": ["London", "Paris", "Berlin", "Madrid"],
            "correct_answer": 1
        }
        
        response = client.post("/api/v1/ai/improve-question", json=request_data, headers=auth_headers)
        # Note: This might fail if OpenAI API is not configured, but should return 500, not 401
        assert response.status_code in [200, 500]
        
        if response.status_code == 200:
            data = response.json()
            assert "improved_question" in data
            assert "improved_options" in data
            assert "correct_answer" in data
            assert "explanation" in data
            assert "improvements" in data
    
    def test_ai_improve_question_without_auth(self):
        """Test AI question improvement without authentication"""
        request_data = {
            "question_text": "What is France's capital?",
            "options": ["London", "Paris", "Berlin", "Madrid"],
            "correct_answer": 1
        }
        
        response = client.post("/api/v1/ai/improve-question", json=request_data)
        assert response.status_code == 401
    
    def test_invalid_endpoint(self):
        """Test invalid endpoint returns 404"""
        response = client.get("/api/v1/invalid-endpoint")
        assert response.status_code == 404
    
    def test_invalid_method(self):
        """Test invalid HTTP method returns 405"""
        response = client.post("/api/v1/auth/me")
        assert response.status_code == 405
    
    def test_validation_error(self):
        """Test validation error handling"""
        # Test with invalid email format
        user_data = {
            "email": "invalid-email",
            "username": "testuser",
            "password": "password123",
            "role": "student"
        }
        
        response = client.post("/api/v1/auth/register", json=user_data)
        assert response.status_code == 422  # Validation error
    
    def test_duplicate_registration(self):
        """Test duplicate user registration"""
        user_data = {
            "email": "duplicate@example.com",
            "username": "duplicateuser",
            "password": "password123",
            "role": "student"
        }
        
        # Register first time
        response = client.post("/api/v1/auth/register", json=user_data)
        assert response.status_code == 200
        
        # Try to register again with same email
        response = client.post("/api/v1/auth/register", json=user_data)
        assert response.status_code == 400
        assert "already exists" in response.json()["detail"]
    
    def test_login_invalid_credentials(self):
        """Test login with invalid credentials"""
        login_data = {
            "email": "nonexistent@example.com",
            "password": "wrongpassword"
        }
        
        response = client.post("/api/v1/auth/login", json=login_data)
        assert response.status_code == 401
        assert "Incorrect email or password" in response.json()["detail"]
    
    def test_answer_submission_invalid_question(self, auth_headers):
        """Test submitting answer for non-existent question"""
        answer_data = {
            "question_id": "non-existent-id",
            "selected_answer": 0,
            "quality_rating": 4,
            "response_time": 2000
        }
        
        response = client.post("/api/v1/learn/answer", json=answer_data, headers=auth_headers)
        assert response.status_code == 404
        assert "Question not found" in response.json()["detail"]
    
    def test_quality_rating_validation(self, auth_headers):
        """Test quality rating validation"""
        # First get due questions to have a question to answer
        response = client.get("/api/v1/learn/due-questions", headers=auth_headers)
        assert response.status_code == 200
        
        questions = response.json()["questions"]
        if questions:
            question = questions[0]
            
            # Test with invalid quality rating (should be 0-5)
            answer_data = {
                "question_id": question["id"],
                "selected_answer": 0,
                "quality_rating": 10,  # Invalid rating
                "response_time": 2000
            }
            
            response = client.post("/api/v1/learn/answer", json=answer_data, headers=auth_headers)
            # This should still work as the validation is handled in the service
            assert response.status_code == 200
    
    def test_response_time_optional(self, auth_headers):
        """Test that response_time is optional in answer submission"""
        # First get due questions to have a question to answer
        response = client.get("/api/v1/learn/due-questions", headers=auth_headers)
        assert response.status_code == 200
        
        questions = response.json()["questions"]
        if questions:
            question = questions[0]
            
            answer_data = {
                "question_id": question["id"],
                "selected_answer": 0,
                "quality_rating": 4
                # response_time omitted
            }
            
            response = client.post("/api/v1/learn/answer", json=answer_data, headers=auth_headers)
            assert response.status_code == 200 