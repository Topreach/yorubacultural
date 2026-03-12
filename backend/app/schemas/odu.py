from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class VerseBase(BaseModel):
    verse_number: int
    text_yoruba: str
    text_english: Optional[str] = None
    pronunciation_guide: Optional[str] = None
    interpretation: Optional[str] = None

class VerseCreate(VerseBase):
    odu_id: int

class VerseResponse(VerseBase):
    id: int
    odu_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class OduBase(BaseModel):
    number: int
    name_yoruba: str
    name_english: Optional[str] = None
    description: Optional[str] = None
    symbolism: Optional[str] = None

class OduCreate(OduBase):
    pass

class OduResponse(OduBase):
    id: int
    created_at: datetime
    verses: List[VerseResponse] = []
    
    class Config:
        from_attributes = True
