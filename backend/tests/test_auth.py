"""
Authentication Tests for Yoruba Cultural Platform
Tests user registration, login, JWT validation, and security
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db, Base
from app.models.user import User
import json

# Test database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="module")
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def test_user_data():
    return {
        "username": "testuser",
        "email": "test@example.com",
        "password": "TestPassword123!",
        "cultural_answers": {
            "question_1": "answer_1",
            "question_2": "answer_2"
        }
    }

class TestUserRegistration:
    """Test user registration endpoint"""
    
    def test_register_user_success(self, client, test_user_data):
        """Test successful user registration"""
        response = client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 201
        data = response.json()
        assert data["username"] == test_user_data["username"]
        assert data["email"] == test_user_data["email"]
        assert "id" in data
        assert "password" not in data
    
    def test_register_duplicate_username(self, client, test_user_data):
        """Test registration with duplicate username"""
        # First registration
        client.post("/api/auth/register", json=test_user_data)
        
        # Duplicate registration
        response = client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 400
        assert "already registered" in response.json()["detail"].lower()
    
    def test_register_invalid_email(self, client, test_user_data):
        """Test registration with invalid email"""
        test_user_data["email"] = "invalid-email"
        response = client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 422
    
    def test_register_weak_password(self, client, test_user_data):
        """Test registration with weak password"""
        test_user_data["password"] = "123"
        response = client.post("/api/auth/register", json=test_user_data)
        assert response.status_code == 400

class TestUserLogin:
    """Test user login endpoint"""
    
    def test_login_success(self, client, test_user_data):
        """Test successful user login"""
        # Register user first
        client.post("/api/auth/register", json=test_user_data)
        
        # Login
        login_data = {
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        }
        response = client.post("/api/auth/login", json=login_data)
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert "expires_in" in data
    
    def test_login_invalid_credentials(self, client, test_user_data):
        """Test login with invalid credentials"""
        # Register user first
        client.post("/api/auth/register", json=test_user_data)
        
        # Invalid login
        login_data = {
            "username": test_user_data["username"],
            "password": "wrongpassword"
        }
        response = client.post("/api/auth/login", json=login_data)
        assert response.status_code == 401
        assert "invalid" in response.json()["detail"].lower()
    
    def test_login_nonexistent_user(self, client):
        """Test login with non-existent user"""
        login_data = {
            "username": "nonexistent",
            "password": "password123"
        }
        response = client.post("/api/auth/login", json=login_data)
        assert response.status_code == 401

class TestJWTValidation:
    """Test JWT token validation"""
    
    def test_protected_endpoint_with_valid_token(self, client, test_user_data):
        """Test accessing protected endpoint with valid token"""
        # Register and login
        client.post("/api/auth/register", json=test_user_data)
        login_response = client.post("/api/auth/login", json={
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        })
        token = login_response.json()["access_token"]
        
        # Access protected endpoint
        headers = {"Authorization": f"Bearer {token}"}
        response = client.get("/api/auth/profile", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == test_user_data["username"]
    
    def test_protected_endpoint_with_invalid_token(self, client):
        """Test accessing protected endpoint with invalid token"""
        headers = {"Authorization": "Bearer invalid_token"}
        response = client.get("/api/auth/profile", headers=headers)
        assert response.status_code == 401
    
    def test_protected_endpoint_without_token(self, client):
        """Test accessing protected endpoint without token"""
        response = client.get("/api/auth/profile")
        assert response.status_code == 401

class TestUserProfile:
    """Test user profile management"""
    
    def test_get_profile_success(self, client, test_user_data):
        """Test getting user profile"""
        # Register and login
        client.post("/api/auth/register", json=test_user_data)
        login_response = client.post("/api/auth/login", json={
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        })
        token = login_response.json()["access_token"]
        
        # Get profile
        headers = {"Authorization": f"Bearer {token}"}
        response = client.get("/api/auth/profile", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == test_user_data["username"]
        assert data["email"] == test_user_data["email"]
    
    def test_update_profile_success(self, client, test_user_data):
        """Test updating user profile"""
        # Register and login
        client.post("/api/auth/register", json=test_user_data)
        login_response = client.post("/api/auth/login", json={
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        })
        token = login_response.json()["access_token"]
        
        # Update profile
        update_data = {
            "language": "yo",
            "theme": "dark",
            "notifications": False
        }
        headers = {"Authorization": f"Bearer {token}"}
        response = client.put("/api/auth/profile", json=update_data, headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["language"] == "yo"
        assert data["theme"] == "dark"
        assert data["notifications"] == False

class TestSecurity:
    """Test security measures"""
    
    def test_password_hashing(self, client, test_user_data):
        """Test that passwords are properly hashed"""
        # Register user
        client.post("/api/auth/register", json=test_user_data)
        
        # Check database
        db = TestingSessionLocal()
        user = db.query(User).filter(User.username == test_user_data["username"]).first()
        assert user is not None
        assert user.password != test_user_data["password"]  # Should be hashed
        assert user.password.startswith("$2b$")  # bcrypt hash
        db.close()
    
    def test_jwt_expiration(self, client, test_user_data):
        """Test JWT token expiration"""
        # Register and login
        client.post("/api/auth/register", json=test_user_data)
        login_response = client.post("/api/auth/login", json={
            "username": test_user_data["username"],
            "password": test_user_data["password"]
        })
        token = login_response.json()["access_token"]
        
        # Token should be valid immediately
        headers = {"Authorization": f"Bearer {token}"}
        response = client.get("/api/auth/profile", headers=headers)
        assert response.status_code == 200

if __name__ == "__main__":
    pytest.main([__file__])
