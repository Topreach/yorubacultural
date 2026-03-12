"""
Extended Odù Insight API Routes
Enhanced endpoints for the complete symbolic guidance experience
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.odu_engine import OduEngine
from app.models.odu_insight import OduInsight, UserGuidanceSession, PractitionerDirectory
from app.models.user import User
from pydantic import BaseModel, EmailStr
from typing import Optional, List
import os
from jose import JWTError, jwt

router = APIRouter(prefix="/api/odu-insight", tags=["odu-insight-extended"])

# Pydantic models for enhanced endpoints
class GuidanceRequestExtended(BaseModel):
    category: str
    emotional_state: Optional[str] = None
    user_description: Optional[str] = None
    language: Optional[str] = "en"  # "en" or "yo"

class SessionResponseExtended(BaseModel):
    session_id: str
    selected_odu: dict
    category: str
    emotional_state: Optional[str]
    timestamp: str
    casting_animation_data: dict

class ReflectionRequest(BaseModel):
    session_id: str
    language: Optional[str] = "en"

class SessionCompletionRequest(BaseModel):
    session_id: str
    rating: int  # 1-5
    feedback: Optional[str] = None

class PractitionerVerificationRequest(BaseModel):
    name: str
    title: str
    specialization: str
    location: str
    contact_method: str
    contact_info: str
    years_experience: int
    cultural_lineage: str
    languages_spoken: List[str]
    bio: str

# JWT Authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")
SECRET_KEY = os.getenv("JWT_SECRET", "your-secret-key")
ALGORITHM = "HS256"

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """Get current authenticated user"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise credentials_exception
    
    return user

@router.post("/begin-guidance-extended", response_model=SessionResponseExtended)
async def begin_guidance_extended(
    request: GuidanceRequestExtended,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Begin an enhanced symbolic guidance session with animation data
    """
    try:
        odu_engine = OduEngine(db)
        
        # Create guidance session
        session_data = odu_engine.create_guidance_session(
            user_id=str(current_user.id),
            category=request.category,
            emotion=request.emotional_state,
            description=request.user_description
        )
        
        # Generate casting animation data
        casting_animation_data = {
            "binary_pattern": session_data["selected_odu"]["binary_pattern"],
            "pattern_lines": session_data["selected_odu"]["binary_pattern"].split(" "),
            "odu_name": session_data["selected_odu"]["name_yoruba"],
            "odu_theme": session_data["selected_odu"]["core_theme"],
            "element": session_data["selected_odu"]["element"],
            "direction": session_data["selected_odu"]["direction"],
            "color": session_data["selected_odu"]["color"],
            "animation_sequence": generate_animation_sequence(session_data["selected_odu"]["binary_pattern"])
        }
        
        return SessionResponseExtended(
            session_id=session_data["session_id"],
            selected_odu=session_data["selected_odu"],
            category=session_data["category"],
            emotional_state=session_data.get("emotional_state"),
            timestamp=session_data["timestamp"],
            casting_animation_data=casting_animation_data
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to begin guidance session: {str(e)}"
        )

@router.post("/get-reflection-extended")
async def get_reflection_extended(
    request: ReflectionRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get complete reflection data with enhanced features
    """
    try:
        odu_engine = OduEngine(db)
        
        # Verify session belongs to user
        session = db.query(UserGuidanceSession).filter(
            UserGuidanceSession.id == request.session_id,
            UserGuidanceSession.user_id == str(current_user.id)
        ).first()
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Session not found"
            )
        
        # Get reflection data
        reflection_data = odu_engine.get_odu_reflection(str(session.selected_odu_id))
        
        # Add language-specific enhancements
        if request.language == "yo":
            reflection_data = enhance_yoruba_content(reflection_data)
        
        # Add user pattern analysis
        user_patterns = odu_engine.get_user_patterns(str(current_user.id))
        reflection_data["user_patterns"] = user_patterns
        
        return reflection_data
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get reflection: {str(e)}"
        )

@router.post("/complete-session")
async def complete_session(
    request: SessionCompletionRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Complete a guidance session with rating and feedback
    """
    try:
        odu_engine = OduEngine(db)
        
        # Verify session belongs to user
        session = db.query(UserGuidanceSession).filter(
            UserGuidanceSession.id == request.session_id,
            UserGuidanceSession.user_id == str(current_user.id)
        ).first()
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Session not found"
            )
        
        # Complete session
        result = odu_engine.complete_session(request.session_id, request.rating)
        
        # Store feedback if provided
        if request.feedback:
            session.feedback = request.feedback
            db.commit()
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to complete session: {str(e)}"
        )

@router.get("/user-patterns")
async def get_user_patterns(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get user's recurring pattern analysis and learning suggestions
    """
    try:
        odu_engine = OduEngine(db)
        patterns = odu_engine.get_user_patterns(str(current_user.id))
        
        return patterns
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get user patterns: {str(e)}"
        )

@router.get("/odu-library")
async def get_odu_library(
    language: str = "en",
    db: Session = Depends(get_db)
):
    """
    Get browsable library of all 256 Odù
    """
    try:
        odu_engine = OduEngine(db)
        odu_list = odu_engine.get_all_odu_list()
        
        # Add language-specific content
        if language == "yo":
            odu_list = enhance_odu_list_yoruba(odu_list)
        
        return {"odu_list": odu_list}
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get Odù library: {str(e)}"
        )

@router.get("/practitioners")
async def get_practitioners(
    specialization: Optional[str] = None,
    location: Optional[str] = None,
    verification_status: str = "verified",
    db: Session = Depends(get_db)
):
    """
    Get directory of verified traditional practitioners
    """
    try:
        query = db.query(PractitionerDirectory).filter(
            PractitionerDirectory.verification_status == verification_status,
            PractitionerDirectory.is_active == True
        )
        
        if specialization:
            query = query.filter(PractitionerDirectory.specialization == specialization)
        
        if location:
            query = query.filter(PractitionerDirectory.location.ilike(f"%{location}%"))
        
        practitioners = query.all()
        
        return {
            "practitioners": [
                {
                    "id": str(p.id),
                    "name": p.name,
                    "title": p.title,
                    "specialization": p.specialization,
                    "location": p.location,
                    "contact_method": p.contact_method,
                    "contact_info": p.contact_info,
                    "verification_status": p.verification_status,
                    "years_experience": p.years_experience,
                    "cultural_lineage": p.cultural_lineage,
                    "languages_spoken": p.languages_spoken,
                    "bio": p.bio
                }
                for p in practitioners
            ]
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get practitioners: {str(e)}"
        )

@router.post("/verify-practitioner")
async def verify_practitioner(
    request: PractitionerVerificationRequest,
    db: Session = Depends(get_db)
):
    """
    Submit practitioner for verification (public endpoint)
    """
    try:
        # Check if practitioner already exists
        existing = db.query(PractitionerDirectory).filter(
            PractitionerDirectory.name == request.name,
            PractitionerDirectory.contact_info == request.contact_info
        ).first()
        
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Practitioner already exists in system"
            )
        
        # Create new practitioner record
        practitioner = PractitionerDirectory(
            name=request.name,
            title=request.title,
            specialization=request.specialization,
            location=request.location,
            contact_method=request.contact_method,
            contact_info=request.contact_info,
            verification_status="pending",
            years_experience=request.years_experience,
            cultural_lineage=request.cultural_lineage,
            languages_spoken=request.languages_spoken,
            bio=request.bio
        )
        
        db.add(practitioner)
        db.commit()
        
        return {
            "message": "Practitioner submitted for verification",
            "practitioner_id": str(practitioner.id),
            "status": "pending"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to submit practitioner: {str(e)}"
        )

# Helper functions
def generate_animation_sequence(binary_pattern: str) -> List[dict]:
    """Generate animation sequence for binary pattern"""
    lines = binary_pattern.split(" ")
    sequence = []
    
    for i, line in enumerate(lines):
        sequence.append({
            "step": i + 1,
            "pattern": line,
            "marks": line.split(" "),
            "delay": i * 800  # 800ms between each line
        })
    
    return sequence

def enhance_yoruba_content(reflection_data: dict) -> dict:
    """Enhance content with Yoruba language support"""
    # This would integrate with translation service
    # For now, return as-is with language flag
    reflection_data["language"] = "yo"
    return reflection_data

def enhance_odu_list_yoruba(odu_list: List[dict]) -> List[dict]:
    """Enhance Odù list with Yoruba language content"""
    # This would add Yoruba descriptions and content
    return odu_list
