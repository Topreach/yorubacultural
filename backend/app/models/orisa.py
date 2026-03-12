from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Orisa(Base):
    __tablename__ = "orisa"
    
    id = Column(String(50), primary_key=True, index=True)
    name_yoruba = Column(String(100), nullable=False)
    name_english = Column(String(100))
    epithet = Column(String(200))
    domain = Column(String(100))
    description = Column(Text)
    attributes = Column(JSON)  # List of attributes
    symbols = Column(JSON)     # List of symbols
    colors = Column(JSON)      # List of colors
    numbers = Column(JSON)     # List of sacred numbers
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
