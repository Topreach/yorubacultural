from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class CulturalEvent(Base):
    __tablename__ = "cultural_events"
    
    id = Column(Integer, primary_key=True, index=True)
    name_yoruba = Column(String(200), nullable=False)
    name_english = Column(String(200))
    event_type = Column(String(50))  # festival, ritual, ceremony
    description = Column(Text)
    season = Column(String(50))
    duration = Column(String(100))
    location = Column(String(200))
    significance = Column(Text)
    practices = Column(JSON)  # List of practices
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
