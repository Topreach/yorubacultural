from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Odu(Base):
    __tablename__ = "odus"
    
    id = Column(Integer, primary_key=True, index=True)
    number = Column(Integer, unique=True, index=True)  # 1-256
    name_yoruba = Column(String(100), nullable=False)
    name_english = Column(String(100))
    description = Column(Text)
    symbolism = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    verses = relationship("Verse", back_populates="odu")
    
class Verse(Base):
    __tablename__ = "verses"
    
    id = Column(Integer, primary_key=True, index=True)
    odu_id = Column(Integer, ForeignKey("odus.id"))
    verse_number = Column(Integer)
    text_yoruba = Column(Text, nullable=False)
    text_english = Column(Text)
    pronunciation_guide = Column(Text)
    interpretation = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    odu = relationship("Odu", back_populates="verses")
