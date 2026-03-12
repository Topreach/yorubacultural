from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Proverb(Base):
    __tablename__ = "proverbs"
    
    id = Column(Integer, primary_key=True, index=True)
    yoruba = Column(Text, nullable=False)
    english = Column(Text)
    pronunciation_guide = Column(Text)
    meaning = Column(Text)
    context = Column(Text)
    category = Column(String(50))
    audio_url = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
