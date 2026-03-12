from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db

router = APIRouter()

@router.get("/history")
async def get_cultural_history(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    """Get Yoruba cultural history content"""
    return {
        "title": "Yoruba Cultural History",
        "content": [
            {
                "period": "Ancient Times",
                "description": "Origins of Yoruba civilization in Ile-Ife",
                "key_events": ["Founding of Ile-Ife", "Development of city-states"]
            },
            {
                "period": "Classical Period", 
                "description": "Golden age of Yoruba art and culture",
                "key_events": ["Bronze casting", "Terracotta art", "Trade networks"]
            }
        ]
    }

@router.get("/governance")
async def get_governance_systems(db: Session = Depends(get_db)):
    """Get traditional Yoruba governance structures"""
    return {
        "title": "Traditional Yoruba Governance",
        "systems": [
            {
                "name": "Obaship",
                "description": "Monarchical system with Oba as ruler",
                "structure": ["Oba", "Chiefs", "Council of Elders"]
            },
            {
                "name": "Ogboni Society",
                "description": "Judicial and legislative body",
                "functions": ["Justice", "Land management", "Spiritual oversight"]
            }
        ]
    }

@router.get("/festivals")
async def get_festivals(db: Session = Depends(get_db)):
    """Get major Yoruba festivals"""
    return {
        "title": "Yoruba Cultural Festivals",
        "festivals": [
            {
                "name": "Egungun Festival",
                "season": "Annual",
                "purpose": "Ancestral remembrance",
                "duration": "Several days"
            },
            {
                "name": "Osun Festival",
                "season": "August",
                "purpose": "Honoring Osun river goddess",
                "location": "Osogbo"
            }
        ]
    }
