"""
Odù Insight Tests for Yoruba Cultural Platform
Tests symbolic guidance system, AI integration, and cultural safety
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db, Base
from app.models.user import User
from app.models.odu_insight import OduInsight, UserGuidanceSession
import json
import uuid

# Test database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_odu.db"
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
def authenticated_client(client):
    """Create authenticated client for testing"""
    # Register and login user
    user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "TestPassword123!"
    }
    client.post("/api/auth/register", json=user_data)
    login_response = client.post("/api/auth/login", json={
        "username": user_data["username"],
        "password": user_data["password"]
    })
    token = login_response.json()["access_token"]
    
    # Return client with auth headers
    return TestClient(app, headers={"Authorization": f"Bearer {token}"})

@pytest.fixture
def sample_odu_data():
    """Create sample Odù data for testing"""
    return {
        "name_yoruba": "Òg̀bè",
        "name_english": "Ogbe",
        "number": 1,
        "core_theme": "Beginnings & Responsibility",
        "category_tags": ["beginnings", "responsibility", "leadership"],
        "narrative": "A traveler began a journey without consulting the elders...",
        "ethical_focus": "This Odù teaches the importance of humility...",
        "psychology_focus": "This pattern reflects the psychological principle...",
        "cultural_context": "Òg̀bè is the first of the 256 Odù...",
        "binary_pattern": "I I I I I I I I",
        "element": "light",
        "direction": "east",
        "color": "white"
    }

class TestOduInsightAPI:
    """Test Odù Insight API endpoints"""
    
    def test_begin_guidance_session(self, authenticated_client, sample_odu_data):
        """Test starting a guidance session"""
        # Add sample Odù to database
        db = TestingSessionLocal()
        odu = OduInsight(**sample_odu_data)
        db.add(odu)
        db.commit()
        db.close()
        
        # Begin guidance session
        guidance_data = {
            "category": "relationships",
            "emotional_state": "confusion",
            "user_description": "Having relationship issues",
            "language": "en"
        }
        response = authenticated_client.post("/api/odu-insight/begin-guidance-extended", json=guidance_data)
        assert response.status_code == 200
        data = response.json()
        assert "session_id" in data
        assert "selected_odu" in data
        assert "casting_animation_data" in data
        assert data["category"] == "relationships"
    
    def test_get_reflection(self, authenticated_client, sample_odu_data):
        """Test getting reflection data"""
        # Add sample Odù to database
        db = TestingSessionLocal()
        odu = OduInsight(**sample_odu_data)
        db.add(odu)
        db.commit()
        
        # Create session
        session = UserGuidanceSession(
            user_id=uuid.uuid4(),
            category="relationships",
            selected_odu_id=odu.id
        )
        db.add(session)
        db.commit()
        session_id = str(session.id)
        db.close()
        
        # Get reflection
        response = authenticated_client.post("/api/odu-insight/get-reflection-extended", json={
            "session_id": session_id,
            "language": "en"
        })
        assert response.status_code == 200
        data = response.json()
        assert "odu_overview" in data
        assert "narrative_reflection" in data
        assert "ethical_insight" in data
        assert "psychological_interpretation" in data
        assert "reflective_questions" in data
    
    def test_complete_session(self, authenticated_client, sample_odu_data):
        """Test completing a guidance session"""
        # Add sample Odù to database
        db = TestingSessionLocal()
        odu = OduInsight(**sample_odu_data)
        db.add(odu)
        db.commit()
        
        # Create session
        session = UserGuidanceSession(
            user_id=uuid.uuid4(),
            category="relationships",
            selected_odu_id=odu.id
        )
        db.add(session)
        db.commit()
        session_id = str(session.id)
        db.close()
        
        # Complete session
        response = authenticated_client.post("/api/odu-insight/complete-session", json={
            "session_id": session_id,
            "rating": 5,
            "feedback": "Very helpful guidance"
        })
        assert response.status_code == 200
        data = response.json()
        assert "completed successfully" in data["message"]
    
    def test_get_user_patterns(self, authenticated_client):
        """Test getting user pattern analysis"""
        response = authenticated_client.get("/api/odu-insight/user-patterns")
        assert response.status_code == 200
        data = response.json()
        assert "recurring_themes" in data
        assert "learning_suggestions" in data
        assert "total_sessions" in data
    
    def test_get_odu_library(self, authenticated_client):
        """Test getting Odù library"""
        response = authenticated_client.get("/api/odu-insight/odu-library?language=en")
        assert response.status_code == 200
        data = response.json()
        assert "odu_list" in data
        assert isinstance(data["odu_list"], list)

class TestCulturalSafety:
    """Test cultural safety measures"""
    
    def test_no_supernatural_claims(self, authenticated_client, sample_odu_data):
        """Test that responses don't contain supernatural claims"""
        # Add sample Odù to database
        db = TestingSessionLocal()
        odu = OduInsight(**sample_odu_data)
        db.add(odu)
        db.commit()
        
        # Create session
        session = UserGuidanceSession(
            user_id=uuid.uuid4(),
            category="relationships",
            selected_odu_id=odu.id
        )
        db.add(session)
        db.commit()
        session_id = str(session.id)
        db.close()
        
        # Get reflection
        response = authenticated_client.post("/api/odu-insight/get-reflection-extended", json={
            "session_id": session_id,
            "language": "en"
        })
        data = response.json()
        
        # Check for supernatural claims
        supernatural_terms = ["orunmila says", "spirits reveal", "divine prophecy", "supernatural"]
        content = str(data).lower()
        for term in supernatural_terms:
            assert term not in content
    
    def test_educational_framing(self, authenticated_client, sample_odu_data):
        """Test that responses use educational framing"""
        # Add sample Odù to database
        db = TestingSessionLocal()
        odu = OduInsight(**sample_odu_data)
        db.add(odu)
        db.commit()
        
        # Create session
        session = UserGuidanceSession(
            user_id=uuid.uuid4(),
            category="relationships",
            selected_odu_id=odu.id
        )
        db.add(session)
        db.commit()
        session_id = str(session.id)
        db.close()
        
        # Get reflection
        response = authenticated_client.post("/api/odu-insight/get-reflection-extended", json={
            "session_id": session_id,
            "language": "en"
        })
        data = response.json()
        
        # Check for educational framing
        educational_terms = ["educational", "reflection", "symbolic pattern", "wisdom", "character"]
        content = str(data).lower()
        found_educational = any(term in content for term in educational_terms)
        assert found_educational

class TestAIIntegration:
    """Test AI integration features"""
    
    def test_ai_enhanced_reflection_fallback(self, authenticated_client, sample_odu_data):
        """Test AI fallback when OpenAI is not available"""
        # Add sample Odù to database
        db = TestingSessionLocal()
        odu = OduInsight(**sample_odu_data)
        db.add(odu)
        db.commit()
        
        # Create session
        session = UserGuidanceSession(
            user_id=uuid.uuid4(),
            category="relationships",
            selected_odu_id=odu.id
        )
        db.add(session)
        db.commit()
        session_id = str(session.id)
        db.close()
        
        # Get reflection (should fallback to standard content)
        response = authenticated_client.post("/api/odu-insight/get-reflection-extended", json={
            "session_id": session_id,
            "language": "en"
        })
        assert response.status_code == 200
        data = response.json()
        assert "personalization_level" in data
        # Should be "standard" when AI is not available
        assert data["personalization_level"] in ["standard", "ai_enhanced"]

class TestPractitionerDirectory:
    """Test practitioner directory functionality"""
    
    def test_get_practitioners(self, authenticated_client):
        """Test getting verified practitioners"""
        response = authenticated_client.get("/api/odu-insight/practitioners")
        assert response.status_code == 200
        data = response.json()
        assert "practitioners" in data
        assert isinstance(data["practitioners"], list)
    
    def test_verify_practitioner(self, client):
        """Test practitioner verification submission"""
        practitioner_data = {
            "name": "Test Practitioner",
            "title": "Bàbáláwo",
            "specialization": "Ifá divination",
            "location": "Ile-Ife, Nigeria",
            "contact_method": "email",
            "contact_info": "test@example.com",
            "years_experience": 10,
            "cultural_lineage": "Ile-Ife tradition",
            "languages_spoken": ["Yoruba", "English"],
            "bio": "Experienced practitioner of traditional Ifá wisdom"
        }
        response = client.post("/api/odu-insight/verify-practitioner", json=practitioner_data)
        assert response.status_code == 200
        data = response.json()
        assert "submitted for verification" in data["message"]
        assert "practitioner_id" in data

class TestErrorHandling:
    """Test error handling in Odù Insight"""
    
    def test_invalid_session_id(self, authenticated_client):
        """Test handling of invalid session ID"""
        response = authenticated_client.post("/api/odu-insight/get-reflection-extended", json={
            "session_id": "invalid-session-id",
            "language": "en"
        })
        assert response.status_code == 404
    
    def test_invalid_rating(self, authenticated_client):
        """Test handling of invalid rating value"""
        response = authenticated_client.post("/api/odu-insight/complete-session", json={
            "session_id": str(uuid.uuid4()),
            "rating": 10,  # Invalid rating (should be 1-5)
            "feedback": "Test feedback"
        })
        assert response.status_code == 422

if __name__ == "__main__":
    pytest.main([__file__])
