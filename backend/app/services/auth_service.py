"""
Authentication service for Yoruba Cultural Platform
Handles user registration, login, and cultural level assessment
"""
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from passlib.context import CryptContext
from passlib.hash import bcrypt
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from app.models.user import User, UserProgress
import secrets


class AuthService:
    """Authentication and user management service"""
    
    def __init__(self, db: Session):
        self.db = db
        self.pwd_context = CryptContext(schemes=["bcrypt"])
        self.secret_key = secrets.token_url("SECRET_KEY")
        self.algorithm = "HS256"
        self.access_token_expire_minutes = 30
    
    def hash_password(self, password: str) -> str:
        """Hash password using bcrypt"""
        return self.pwd_context.hash(password)
    
    def verify_password(self, password: str, hashed_password: str) -> bool:
        """Verify password against hash"""
        return self.pwd_context.verify(password, hashed_password)
    
    def assess_cultural_level(self, user_answers: Dict[str, Any]) -> str:
        """
        Assess user's cultural knowledge level based on quiz responses
        """
        score = 0
        cultural_questions = {
            "odu_structure": {
                "question": "How many principal Odù are there?",
                "answer": "16",
                "weight": 10
            },
            "yoruba_basics": {
                "question": "What does 'Àṣẹ́' mean?",
                "answer": "Amen/So be it",
                "weight": 15
            },
            "ifá_basics": {
                "question": "Who is the chief divination system?",
                "answer": "Ifá/Orunmila",
                "weight": 20
            }
        }
        
        for category, question_data in cultural_questions.items():
            if user_answers.get(category) == question_data["answer"]:
                score += question_data["weight"]
        
        # Determine cultural level
        if score >= 80:
            return "scholar"
        elif score >= 50:
            return "advanced"
        elif score >= 25:
            return "intermediate"
        else:
            return "beginner"
    
    def create_access_token(self, user_id: str, username: str) -> Dict[str, Any]:
        """Create JWT access token"""
        to_encode = {
            "sub": user_id,
            "username": username,
            "exp": datetime.utcnow() + timedelta(minutes=self.access_token_expire_minutes)
        }
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt
    
    def verify_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Verify JWT token and return payload"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except JWTError:
            return None
    
    def register_user(self, username: str, email: str, password: str, 
                   cultural_answers: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Register new user with cultural level assessment"""
        
        # Check if user already exists
        existing_user = self.db.query(User).filter(
            (User.username == username) | (User.email == email)
        ).first()
        
        if existing_user:
            return {"error": "Username or email already exists"}
        
        # Hash password
        hashed_password = self.hash_password(password)
        
        # Assess cultural level if answers provided
        cultural_level = "beginner"
        if cultural_answers:
            cultural_level = self.assess_cultural_level(cultural_answers)
        
        # Create new user
        new_user = User(
            username=username,
            email=email,
            password_hash=hashed_password,
            cultural_level=cultural_level,
            preferences={
                "language": "en",
                "theme": "light",
                "notifications": True
            }
        )
        
        self.db.add(new_user)
        self.db.commit()
        
        # Create initial progress record
        initial_progress = UserProgress(
            user_id=new_user.id,
            content_type="onboarding",
            content_id="welcome",
            completed_at=datetime.utcnow()
        )
        self.db.add(initial_progress)
        self.db.commit()
        
        return {
            "message": "User registered successfully",
            "user_id": str(new_user.id),
            "cultural_level": cultural_level,
            "access_token": self.create_access_token(str(new_user.id), username)
        }
    
    def authenticate_user(self, username: str, password: str) -> Dict[str, Any]:
        """Authenticate user and return access token"""
        user = self.db.query(User).filter(User.username == username).first()
        
        if not user or not self.verify_password(password, user.password_hash):
            return {"error": "Invalid username or password"}
        
        if not user.is_active:
            return {"error": "Account is deactivated"}
        
        # Create access token
        access_token = self.create_access_token(str(user.id), username)
        
        # Update last login
        user.updated_at = datetime.utcnow()
        self.db.commit()
        
        return {
            "message": "Authentication successful",
            "access_token": access_token,
            "user": {
                "id": str(user.id),
                "username": user.username,
                "email": user.email,
                "cultural_level": user.cultural_level
            }
        }
    
    def get_user_profile(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user profile with progress and achievements"""
        user = self.db.query(User).filter(User.id == user_id).first()
        
        if not user:
            return None
        
        # Get user's progress records
        progress_records = self.db.query(UserProgress).filter(
            UserProgress.user_id == user_id
        ).all()
        
        # Get user's achievements
        achievements = self.db.query(Achievement).filter(
            Achievement.user_id == user_id
        ).all()
        
        # Get saved Odù
        saved_odu = self.db.query(SavedOdu).filter(
            SavedOdu.user_id == user_id
        ).all()
        
        return {
            "user": {
                "id": str(user.id),
                "username": user.username,
                "email": user.email,
                "cultural_level": user.cultural_level,
                "preferences": user.preferences,
                "created_at": user.created_at.isoformat(),
                "updated_at": user.updated_at.isoformat()
            },
            "progress": [
                {
                    "content_type": record.content_type,
                    "content_id": record.content_id,
                    "completed_at": record.completed_at.isoformat() if record.completed_at else None,
                    "time_spent": record.time_spent,
                    "notes": record.notes
                } for record in progress_records
            ],
            "achievements": [
                {
                    "id": str(achievement.id),
                    "title": achievement.title,
                    "description": achievement.description,
                    "badge_type": achievement.badge_type,
                    "earned_at": achievement.earned_at.isoformat(),
                    "icon_url": achievement.icon_url
                } for achievement in achievements
            ],
            "saved_odu": [
                {
                    "id": str(saved_odu.id),
                    "odu_id": saved_odu.odu_id,
                    "saved_at": saved_odu.saved_at.isoformat(),
                    "notes": saved_odu.notes,
                    "category": saved_odu.category
                } for saved_odu in saved_odu
            ]
        }
    
    def update_user_preferences(self, user_id: str, preferences: Dict[str, Any]) -> Dict[str, Any]:
        """Update user preferences"""
        user = self.db.query(User).filter(User.id == user_id).first()
        
        if not user:
            return {"error": "User not found"}
        
        # Update preferences
        if user.preferences:
            user.preferences.update(preferences)
        else:
            user.preferences = preferences
        
        user.updated_at = datetime.utcnow()
        self.db.commit()
        
        return {"message": "Preferences updated successfully"}
    
    def upgrade_cultural_level(self, user_id: str, new_level: str) -> Dict[str, Any]:
        """Upgrade user's cultural level"""
        user = self.db.query(User).filter(User.id == user_id).first()
        
        if not user:
            return {"error": "User not found"}
        
        valid_levels = ["beginner", "intermediate", "advanced", "scholar"]
        if new_level not in valid_levels:
            return {"error": "Invalid cultural level"}
        
        user.cultural_level = new_level
        user.updated_at = datetime.utcnow()
        self.db.commit()
        
        # Create achievement for level upgrade
        achievement = Achievement(
            user_id=user_id,
            title=f"Cultural Level: {new_level.title()}",
            description=f"Successfully advanced to {new_level} level in Yoruba cultural studies",
            badge_type="level_upgrade",
            icon_url=f"/icons/levels/{new_level}.svg"
        )
        self.db.add(achievement)
        self.db.commit()
        
        return {"message": f"Cultural level upgraded to {new_level}"}
