"""
User model for Yoruba Cultural Platform authentication and progress tracking
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base
import uuid
from datetime import datetime
from typing import Optional, List


class User(Base):
    """
    User account for accessing personalized Yoruba cultural content
    """
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4())
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    password_hash = Column(String(255), nullable=False)
    cultural_level = Column(String(20), default="beginner")  # beginner, intermediate, advanced, scholar
    preferences = Column(JSON, default=dict)  # UI preferences, language settings, etc.
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    progress_records = relationship("UserProgress", back_populates=True, cascade="all, delete-orphan")
    saved_odu = relationship("SavedOdu", back_populates=True, cascade="all, delete-orphan")
    achievements = relationship("Achievement", back_populates=True, cascade="all, delete-orphan")
    community_contributions = relationship("CommunityContribution", back_populates=True, cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', level='{self.cultural_level}')>"


class UserProgress(Base):
    """
    Track user learning progress through Yoruba cultural content
    """
    __tablename__ = "user_progress"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4())
    user_id = Column(UUID(as_uuid=True), nullable=False)
    content_type = Column(String(50))  # 'odu', 'proverb', 'orisa', 'festival', etc.
    content_id = Column(String(50))  # ID of the content being tracked
    completed_at = Column(DateTime, nullable=True)
    time_spent = Column(Integer, default=0)  # Time in minutes
    notes = Column(Text, nullable=True)  # User's personal notes
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates=True)
    
    def __repr__(self):
        return f"<Progress(user_id={self.user_id}, type='{self.content_type}', content_id='{self.content_id}')>"


class SavedOdu(Base):
    """
    User's personally saved Odù for quick access
    """
    __tablename__ = "saved_odu"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4())
    user_id = Column(UUID(as_uuid=True), nullable=False)
    odu_id = Column(String(20), nullable=False)  # e.g., "ogbe_ogbe", "oyeku_ogbe"
    saved_at = Column(DateTime, default=datetime.utcnow)
    notes = Column(Text, nullable=True)
    category = Column(String(50))  # User's personal categorization
    
    # Relationships
    user = relationship("User", back_populates=True)
    
    def __repr__(self):
        return f"<SavedOdu(user_id={self.user_id}, odu='{self.odu_id}')>"


class Achievement(Base):
    """
    Achievements and milestones for user learning journey
    """
    __tablename__ = "achievements"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4())
    user_id = Column(UUID(as_uuid=True), nullable=False)
    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    badge_type = Column(String(50))  # 'odu_mastered', 'proverb_expert', 'cultural_scholar', etc.
    earned_at = Column(DateTime, default=datetime.utcnow)
    icon_url = Column(String(255), nullable=True)  # URL to achievement icon
    
    # Relationships
    user = relationship("User", back_populates=True)
    
    def __repr__(self):
        return f"<Achievement(user_id={self.user_id}, title='{self.title}')>"


class CommunityContribution(Base):
    """
    User contributions to the cultural knowledge base
    """
    __tablename__ = "community_contributions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4())
    user_id = Column(UUID(as_uuid=True), nullable=False)
    contribution_type = Column(String(50))  # 'proverb_correction', 'odu_explanation', 'cultural_insight'
    content_id = Column(String(50), nullable=True)  # Reference to content being contributed to
    contribution_text = Column(Text, nullable=False)
    status = Column(String(20), default="pending")  # pending, approved, rejected
    submitted_at = Column(DateTime, default=datetime.utcnow)
    reviewed_at = Column(DateTime, nullable=True)
    reviewer_notes = Column(Text, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates=True)
    
    def __repr__(self):
        return f"<Contribution(user_id={self.user_id}, type='{self.contribution_type}', status='{self.status}')>"
