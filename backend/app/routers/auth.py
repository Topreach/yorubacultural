"""
Authentication routes for Yoruba Cultural Platform
Handles user registration, login, profile management, and cultural level assessment
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.auth_service import AuthService
from app.models.user import User
from pydantic import BaseModel, EmailStr
from typing import Optional
import os
from jose import JWTError, jwt


router = APIRouter(prefix="/api/auth", tags=["authentication"])

# Pydantic models for request/response validation
class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    cultural_answers: Optional[dict] = None


class UserLogin(BaseModel):
    username: str
    password: str


class CulturalAssessment(BaseModel):
    question_id: str
    answer: str


class UserPreferences(BaseModel):
    language: Optional[str] = "en"
    theme: Optional[str] = "light"
    notifications: Optional[bool] = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class UserProfile(BaseModel):
    id: str
    username: str
    email: str
    cultural_level: str
    preferences: dict
    created_at: str
    updated_at: str


class ProgressRecord(BaseModel):
    content_type: str
    content_id: str
    completed_at: Optional[str]
    time_spent: int
    notes: Optional[str]


class AchievementData(BaseModel):
    id: str
    title: str
    description: str
    badge_type: str
    earned_at: str
    icon_url: str


class SavedOduData(BaseModel):
    id: str
    odu_id: str
    saved_at: str
    notes: Optional[str]
    category: Optional[str]


# JWT Configuration
SECRET_KEY = os.getenv("JWT_SECRET", "your-secret-key-here")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """Get current authenticated user"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )
    
    return user


@router.post("/register", response_model=dict)
async def register_user(user_data: UserRegister, db: Session = Depends(get_db)):
    """Register new user with cultural level assessment"""
    auth_service = AuthService(db)
    result = auth_service.register_user(
        username=user_data.username,
        email=user_data.email,
        password=user_data.password,
        cultural_answers=user_data.cultural_answers
    )
    
    if "error" in result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=result["error"]
        )
    
    return result


@router.post("/login", response_model=TokenResponse)
async def login_user(user_data: UserLogin, db: Session = Depends(get_db)):
    """Authenticate user and return access token"""
    auth_service = AuthService(db)
    result = auth_service.authenticate_user(
        username=user_data.username,
        password=user_data.password
    )
    
    if "error" in result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=result["error"]
        )
    
    return TokenResponse(
        access_token=result["access_token"],
        token_type="bearer",
        expires_in=1800  # 30 minutes
    )


@router.get("/profile", response_model=UserProfile)
async def get_user_profile(current_user: User = Depends(get_current_user)):
    """Get current user profile with progress and achievements"""
    auth_service = AuthService(current_user.db_session)
    profile_data = auth_service.get_user_profile(str(current_user.id))
    
    if not profile_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User profile not found"
        )
    
    return UserProfile(**profile_data)


@router.put("/preferences", response_model=dict)
async def update_preferences(
    preferences: UserPreferences,
    current_user: User = Depends(get_current_user)
):
    """Update user preferences"""
    auth_service = AuthService(current_user.db_session)
    result = auth_service.update_user_preferences(
        user_id=str(current_user.id),
        preferences=preferences.dict()
    )
    
    if "error" in result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=result["error"]
        )
    
    return result


@router.post("/assess-culture", response_model=dict)
async def assess_cultural_level(
    assessment: CulturalAssessment,
    current_user: User = Depends(get_current_user)
):
    """Assess and upgrade user's cultural level"""
    auth_service = AuthService(current_user.db_session)
    result = auth_service.assess_cultural_level(assessment.dict())
    
    if "error" in result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=result["error"]
        )
    
    return result


@router.post("/upgrade-level", response_model=dict)
async def upgrade_cultural_level(
    current_user: User = Depends(get_current_user)
):
    """Upgrade user's cultural level"""
    auth_service = AuthService(current_user.db_session)
    result = auth_service.upgrade_cultural_level(
        user_id=str(current_user.id),
        new_level="advanced"  # This could be parameterized
    )
    
    if "error" in result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=result["error"]
        )
    
    return result


@router.get("/cultural-questions", response_model=dict)
async def get_cultural_questions():
    """Get cultural assessment questions"""
    return {
        "questions": [
            {
                "id": "odu_structure",
                "question": "How many principal Odù are there?",
                "answer": "16",
                "weight": 10,
                "options": ["8", "12", "16", "20", "256"]
            },
            {
                "id": "yoruba_basics",
                "question": "What does 'Àjọ́fọ́' mean?",
                "answer": "blessing/good fortune",
                "weight": 15,
                "options": ["good fortune", "blessing", "divine favor", "prosperity"]
            },
            {
                "id": "ifá_basics",
                "question": "Who is the chief divination system?",
                "answer": "Ifá/Orunmila",
                "weight": 20,
                "options": ["Ifá", "Orunmila", "Babalawo", "Eerindinlogun"]
            },
            {
                "id": "proverb_knowledge",
                "question": "Complete: 'Àkọ́ni kì í ṣe ẹlẹ́ṣin'",
                "answer": "A brave person is not a slave",
                "weight": 25,
                "options": ["slave", "brave person", "free person", "courageous"]
            },
            {
                "id": "cultural_values",
                "question": "What is the most important Yoruba value?",
                "answer": "Character (Ìwà)",
                "weight": 30,
                "options": ["Respect", "Wisdom", "Character", "Community", "Family"]
            }
        ]
    }


@router.get("/levels", response_model=dict)
async def get_cultural_levels():
    """Get available cultural levels and requirements"""
    return {
        "levels": [
            {
                "id": "beginner",
                "name": "Beginner",
                "description": "New to Yoruba culture, learning basic greetings and proverbs",
                "requirements": {
                    "min_score": 0,
                    "recommended_content": ["basic_proverbs", "greetings", "yoruba_alphabet"]
                }
            },
            {
                "id": "intermediate",
                "name": "Intermediate",
                "description": "Familiar with Yoruba traditions, can understand basic Odù concepts",
                "requirements": {
                    "min_score": 25,
                    "recommended_content": ["principal_odu", "proverb_explanations", "cultural_history"]
                }
            },
            {
                "id": "advanced",
                "name": "Advanced",
                "description": "Deep understanding of Yoruba spirituality and cultural practices",
                "requirements": {
                    "min_score": 50,
                    "recommended_content": ["combination_odu", "ifá_practices", "cultural_analysis"]
                }
            },
            {
                "id": "scholar",
                "name": "Scholar",
                "description": "Expert knowledge of Yoruba culture, suitable for teaching and research",
                "requirements": {
                    "min_score": 80,
                    "recommended_content": ["all_odu", "academic_research", "cultural_preservation"]
                }
            }
        ]
    }
