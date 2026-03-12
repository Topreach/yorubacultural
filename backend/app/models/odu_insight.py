"""
Odù Insight Feature Models
Educational symbolic guidance system inspired by 256 Odù of Ifá
"""
from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base
import uuid
from datetime import datetime


class OduInsight(Base):
    """
    Complete Odù database for symbolic guidance system
    """
    __tablename__ = "odu_insights"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4())
    name_yoruba = Column(String(50), nullable=False)  # e.g., "Òg̀bè"
    name_english = Column(String(50), nullable=False)  # e.g., "Ogbe"
    number = Column(Integer, nullable=False)  # 1-256
    core_theme = Column(String(100), nullable=False)  # e.g., "Beginnings & Responsibility"
    category_tags = Column(JSON, nullable=False)  # ["patience", "leadership", "wisdom"]
    narrative = Column(Text, nullable=False)  # Story-like interpretation
    ethical_focus = Column(Text, nullable=False)  # Character lesson explanation
    psychology_focus = Column(Text, nullable=False)  # Modern psychological interpretation
    cultural_context = Column(Text, nullable=False)  # Educational note about heritage
    binary_pattern = Column(String(16), nullable=False)  # "II I II I II I I"
    element = Column(String(20), nullable=False)  # "light", "fire", "water", etc.
    direction = Column(String(20), nullable=False)  # "east", "west", etc.
    color = Column(String(20), nullable=False)  # "white", "black", etc.
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<OduInsight(id={self.id}, name='{self.name_yoruba}', theme='{self.core_theme}')>"


class UserGuidanceSession(Base):
    """
    Track user's symbolic guidance sessions
    """
    __tablename__ = "user_guidance_sessions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4())
    user_id = Column(UUID(as_uuid=True), nullable=False)
    session_date = Column(DateTime, default=datetime.utcnow)
    category = Column(String(50), nullable=False)  # "relationships", "health", etc.
    emotional_state = Column(String(50), nullable=True)  # "anger", "fear", etc.
    selected_odu_id = Column(UUID(as_uuid=True), nullable=True)
    user_description = Column(Text, nullable=True)  # Free-text problem description
    completed_at = Column(DateTime, nullable=True)
    reflection_rating = Column(Integer, nullable=True)  # 1-5 user satisfaction
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    odu_insight = relationship("OduInsight", foreign_keys=[selected_odu_id])
    
    def __repr__(self):
        return f"<GuidanceSession(user_id={self.user_id}, category='{self.category}', odu='{self.selected_odu_id}')>"


class PatternRecurrence(Base):
    """
    Track recurring themes in user's guidance sessions
    """
    __tablename__ = "pattern_recurrences"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4())
    user_id = Column(UUID(as_uuid=True), nullable=False)
    theme_category = Column(String(50), nullable=False)  # "patience", "leadership", etc.
    occurrence_count = Column(Integer, default=1)
    last_occurrence = Column(DateTime, default=datetime.utcnow)
    learning_suggestion = Column(Text, nullable=True)  # Suggested learning path
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<PatternRecurrence(user_id={self.user_id}, theme='{self.theme_category}', count={self.occurrence_count})>"


class PractitionerDirectory(Base):
    """
    Directory of verified traditional practitioners
    """
    __tablename__ = "practitioner_directory"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4())
    name = Column(String(100), nullable=False)
    title = Column(String(100), nullable=True)  # "Bàbáláwo", "Ìyánífá"
    specialization = Column(String(100), nullable=True)  # "Ifá divination", "Herbal medicine"
    location = Column(String(200), nullable=True)
    contact_method = Column(String(100), nullable=True)  # "phone", "email", "website"
    contact_info = Column(String(255), nullable=True)
    verification_status = Column(String(20), default="pending")  # "pending", "verified", "rejected"
    verification_notes = Column(Text, nullable=True)
    years_experience = Column(Integer, nullable=True)
    cultural_lineage = Column(String(200), nullable=True)  # "Ile-Ife tradition", etc.
    languages_spoken = Column(JSON, nullable=True)  # ["Yoruba", "English", etc.]
    bio = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Practitioner(id={self.id}, name='{self.name}', status='{self.verification_status}')>"
