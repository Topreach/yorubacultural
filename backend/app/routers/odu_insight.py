"""
Odù Insight API Routes
Educational symbolic guidance system inspired by 256 Odù of Ifá
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.odu_engine import OduEngine
from app.models.odu_insight import UserGuidanceSession
from app.models.user import User
from pydantic import BaseModel, EmailStr
from typing import Optional, List
import os
from jose import JWTError, jwt


router = APIRouter(prefix="/api/odu-insight", tags=["odu-insight"])

# Pydantic models for request/response validation
class GuidanceRequest(BaseModel):
    category: str
    emotional_state: Optional[str] = None
    user_description: Optional[str] = None


class SessionResponse(BaseModel):
    session_id: str
    selected_odu: dict
    category: str
    emotional_state: Optional[str]
    timestamp: str


class ReflectionResponse(BaseModel):
    odu_overview: dict
    narrative_reflection: str
    ethical_insight: str
    psychological_interpretation: str
    cultural_context: str
    reflective_questions: List[str]
    science_connection: dict


class PatternAnalysis(BaseModel):
    recurring_themes: List[dict]
    learning_suggestions: List[dict]
    total_sessions: int


class OduListItem(BaseModel):
    id: str
    name_yoruba: str
    name_english: str
    number: int
    core_theme: str
    element: str
    direction: str
    color: str
    category_tags: List[str]


# JWT Configuration (shared with auth)
SECRET_KEY = os.getenv("JWT_SECRET", "your-secret-key-here")
ALGORITHM = "HS256"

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


@router.post("/begin-guidance", response_model=SessionResponse)
async def begin_guidance_session(
    request: GuidanceRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Begin a new symbolic guidance session"""
    odu_engine = OduEngine(db)
    
    try:
        session_data = odu_engine.create_guidance_session(
            user_id=str(current_user.id),
            category=request.category,
            emotion=request.emotional_state,
            description=request.user_description
        )
        
        return SessionResponse(**session_data)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create guidance session: {str(e)}"
        )


@router.get("/reflection/{odu_id}", response_model=ReflectionResponse)
async def get_odu_reflection(
    odu_id: str,
    db: Session = Depends(get_db)
):
    """Get complete reflection for selected Odù"""
    odu_engine = OduEngine(db)
    
    try:
        reflection_data = odu_engine.get_odu_reflection(odu_id)
        
        if "error" in reflection_data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=reflection_data["error"]
            )
        
        return ReflectionResponse(**reflection_data)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get Odù reflection: {str(e)}"
        )


@router.post("/complete-session/{session_id}")
async def complete_guidance_session(
    session_id: str,
    rating: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Complete a guidance session with user rating"""
    odu_engine = OduEngine(db)
    
    try:
        result = odu_engine.complete_session(session_id, rating)
        
        if "error" in result:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result["error"]
            )
        
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to complete session: {str(e)}"
        )


@router.get("/user-patterns", response_model=PatternAnalysis)
async def get_user_patterns(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's recurring pattern analysis"""
    odu_engine = OduEngine(db)
    
    try:
        patterns_data = odu_engine.get_user_patterns(str(current_user.id))
        return PatternAnalysis(**patterns_data)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get user patterns: {str(e)}"
        )


@router.get("/odu-library", response_model=List[OduListItem])
async def get_odu_library(db: Session = Depends(get_db)):
    """Get complete list of all 256 Odù for educational browsing"""
    odu_engine = OduEngine(db)
    
    try:
        odu_list = odu_engine.get_all_odu_list()
        return [OduListItem(**odu) for odu in odu_list]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get Odù library: {str(e)}"
        )


@router.get("/categories", response_model=dict)
async def get_guidance_categories():
    """Get available guidance categories and emotional states"""
    return {
        "categories": [
            {
                "id": "relationships",
                "name": "Relationships",
                "description": "Challenges in love, family, friendship, and community",
                "emotions": ["anger", "betrayal", "hope", "confusion"]
            },
            {
                "id": "health",
                "name": "Health",
                "description": "Physical, mental, and spiritual well-being concerns",
                "emotions": ["fear", "anxiety", "exhaustion", "hope"]
            },
            {
                "id": "career",
                "name": "Career",
                "description": "Professional growth, leadership, and work challenges",
                "emotions": ["ambition", "frustration", "confidence", "confusion"]
            },
            {
                "id": "destiny_confusion",
                "name": "Destiny & Purpose",
                "description": "Questions about life direction and calling",
                "emotions": ["confusion", "uncertainty", "hope", "anxiety"]
            },
            {
                "id": "spiritual_unrest",
                "name": "Spiritual Growth",
                "description": "Spiritual development and inner peace concerns",
                "emotions": ["restlessness", "seeking", "doubt", "faith"]
            },
            {
                "id": "repeated_failure",
                "name": "Repeated Challenges",
                "description": "Patterns of recurring obstacles and setbacks",
                "emotions": ["frustration", "discouragement", "persistence", "confusion"]
            },
            {
                "id": "fear_anxiety",
                "name": "Fear & Anxiety",
                "description": "Overcoming fear, anxiety, and uncertainty",
                "emotions": ["fear", "anxiety", "panic", "worry"]
            },
            {
                "id": "financial_struggle",
                "name": "Financial Challenges",
                "description": "Money, abundance, and prosperity concerns",
                "emotions": ["worry", "hope", "frustration", "discipline"]
            },
            {
                "id": "leadership_issues",
                "name": "Leadership & Responsibility",
                "description": "Challenges in guidance, decision-making, and responsibility",
                "emotions": ["overwhelm", "doubt", "determination", "confusion"]
            }
        ],
        "emotional_states": [
            {"id": "anger", "name": "Anger", "description": "Feelings of frustration and irritation"},
            {"id": "fear", "name": "Fear", "description": "Feelings of anxiety and worry"},
            {"id": "confusion", "name": "Confusion", "description": "Feelings of uncertainty and lack of clarity"},
            {"id": "hope", "name": "Hope", "description": "Feelings of optimism and expectation"},
            {"id": "betrayal", "name": "Betrayal", "description": "Feelings of being let down or deceived"},
            {"id": "impatience", "name": "Impatience", "description": "Feelings of urgency and frustration with delays"},
            {"id": "exhaustion", "name": "Exhaustion", "description": "Feelings of being tired and overwhelmed"}
        ]
    }


@router.get("/disclaimer", response_model=dict)
async def get_cultural_disclaimer():
    """Get cultural and ethical disclaimer for the guidance feature"""
    return {
        "title": "Educational Symbolic Guidance",
        "disclaimer": (
            "This Odù Insight feature provides educational reflection inspired by the 256 Odù corpus of Ifá. "
            "It is designed for personal growth, philosophical contemplation, and cultural education. "
            "This is NOT a replacement for authentic Ifá divination performed by trained Bàbáláwo or Ìyánífá. "
            "For traditional spiritual guidance and ritual practices, please consult with qualified practitioners. "
            "This system respects the sacred nature of Ifá while making its wisdom accessible for educational purposes."
        ),
        "cultural_context": (
            "The 256 Odù form part of Ifá, a divination system recognized by UNESCO "
            "as intangible cultural heritage of the Yoruba people. This educational tool honors that heritage "
            "while maintaining appropriate boundaries between cultural education and traditional spiritual practice."
        ),
        "ethical_guidelines": [
            "No ritual instructions or prescriptions are provided",
            "No claims of supernatural prophecy or fortune-telling",
            "Focus on ethical character development and personal reflection",
            "Encourages consultation with traditional practitioners when needed",
            "Respects the authority and training of authentic spiritual leaders"
        ]
    }
