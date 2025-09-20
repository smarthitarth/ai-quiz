import pytest
from fastapi.testclient import TestClient
from app.models.user import UserRole
from tests.conftest import client


class TestAuthentication:
    """Test authentication endpoints and functionality"""
    
    def test_register_user_success(self):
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
    
    def test_register_user_duplicate_email(self):
        """Test registration with duplicate email"""
        user_data = {
            "email": "duplicate@example.com",
            "username": "user1",
            "password": "password123",
            "role": "student"
        }
        
        # Register first user
        response = client.post("/api/v1/auth/register", json=user_data)
        assert response.status_code == 200
        
        # Try to register with same email
        user_data["username"] = "user2"
        response = client.post("/api/v1/auth/register", json=user_data)
        
        assert response.status_code == 400
        assert "already exists" in response.json()["detail"]
    
    def test_register_user_duplicate_username(self):
        """Test registration with duplicate username"""
        user_data = {
            "email": "user1@example.com",
            "username": "duplicateuser",
            "password": "password123",
            "role": "student"
        }
        
        # Register first user
        response = client.post("/api/v1/auth/register", json=user_data)
        assert response.status_code == 200
        
        # Try to register with same username
        user_data["email"] = "user2@example.com"
        response = client.post("/api/v1/auth/register", json=user_data)
        
        assert response.status_code == 400
        assert "already exists" in response.json()["detail"]
    
    def test_register_user_invalid_email(self):
        """Test registration with invalid email"""
        user_data = {
            "email": "invalid-email",
            "username": "testuser",
            "password": "password123",
            "role": "student"
        }
        
        response = client.post("/api/v1/auth/register", json=user_data)
        
        assert response.status_code == 422  # Validation error
    
    def test_register_user_teacher_role(self):
        """Test registration with teacher role"""
        user_data = {
            "email": "teacher@example.com",
            "username": "teacher",
            "password": "password123",
            "role": "teacher"
        }
        
        response = client.post("/api/v1/auth/register", json=user_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["role"] == "teacher"
    
    def test_login_user_success(self):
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
    
    def test_login_user_wrong_password(self):
        """Test login with wrong password"""
        # Register user first
        user_data = {
            "email": "wrongpass@example.com",
            "username": "wrongpassuser",
            "password": "password123",
            "role": "student"
        }
        client.post("/api/v1/auth/register", json=user_data)
        
        # Login with wrong password
        login_data = {
            "email": "wrongpass@example.com",
            "password": "wrongpassword"
        }
        
        response = client.post("/api/v1/auth/login", json=login_data)
        
        assert response.status_code == 401
        assert "Incorrect email or password" in response.json()["detail"]
    
    def test_login_user_nonexistent(self):
        """Test login with non-existent user"""
        login_data = {
            "email": "nonexistent@example.com",
            "password": "password123"
        }
        
        response = client.post("/api/v1/auth/login", json=login_data)
        
        assert response.status_code == 401
        assert "Incorrect email or password" in response.json()["detail"]
    
    def test_get_current_user_success(self, auth_headers):
        """Test getting current user with valid token"""
        response = client.get("/api/v1/auth/me", headers=auth_headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "email" in data
        assert "username" in data
        assert "role" in data
        assert "id" in data
    
    def test_get_current_user_invalid_token(self):
        """Test getting current user with invalid token"""
        headers = {"Authorization": "Bearer invalid-token"}
        response = client.get("/api/v1/auth/me", headers=headers)
        
        assert response.status_code == 401
        assert "Could not validate credentials" in response.json()["detail"]
    
    def test_get_current_user_no_token(self):
        """Test getting current user without token"""
        response = client.get("/api/v1/auth/me")
        
        assert response.status_code == 403
        assert "Not authenticated" in response.json()["detail"]
    
    def test_password_hashing(self):
        """Test password hashing functionality"""
        from app.core.security import get_password_hash, verify_password
        
        password = "testpassword123"
        hashed = get_password_hash(password)
        
        # Hash should be different from original password
        assert hashed != password
        
        # Should verify correctly
        assert verify_password(password, hashed)
        
        # Should not verify with wrong password
        assert not verify_password("wrongpassword", hashed)
    
    def test_token_generation_and_validation(self):
        """Test JWT token generation and validation"""
        from app.core.security import create_access_token, verify_token
        
        # Create token
        token_data = {"sub": "test-user-id", "email": "test@example.com"}
        token = create_access_token(data=token_data)
        
        # Token should be a string
        assert isinstance(token, str)
        assert len(token) > 0
        
        # Should verify correctly
        payload = verify_token(token)
        assert payload is not None
        assert payload["sub"] == "test-user-id"
        assert payload["email"] == "test@example.com"
        
        # Should not verify with invalid token
        invalid_payload = verify_token("invalid-token")
        assert invalid_payload is None 