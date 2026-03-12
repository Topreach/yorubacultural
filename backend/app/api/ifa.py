from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db

router = APIRouter()

@router.get("/introduction")
async def get_ifa_introduction(db: Session = Depends(get_db)):
    """Get introduction to Ifa system"""
    return {
        "title": "Ifá: The Sacred Oracle System",
        "overview": {
            "description": "Ifá is a Yoruba system of divination and philosophy representing one of Africa's most sophisticated intellectual traditions",
            "unesco_status": "UNESCO Intangible Cultural Heritage (2008)",
            "components": [
                "256 Odù (sacred patterns)",
                "Divination system",
                "Philosophical framework",
                "Ethical guidelines"
            ]
        },
        "core_concepts": [
            {
                "name": "Ìwàpẹ̀lẹ́",
                "translation": "Balanced Character",
                "importance": "Foundational virtue in Ifá ethics"
            },
            {
                "name": "Àṣẹ",
                "translation": "Divine Life Force",
                "importance": "Power to make things happen"
            },
            {
                "name": "Ori",
                "translation": "Personal Destiny",
                "importance": "Individual's spiritual consciousness"
            }
        ]
    }

@router.get("/structure")
async def get_ifa_structure(db: Session = Depends(get_db)):
    """Get Ifa structural information"""
    return {
        "title": "Structure of Ifá System",
        "odu_system": {
            "total_odu": 256,
            "major_odu": 16,
            "minor_odu": 240,
            "binary_nature": "Each Odu represents a unique binary pattern"
        },
        "divination_tools": [
            {
                "name": "Ikin",
                "description": "Sacred palm nuts",
                "quantity": 16,
                "use": "Primary divination method"
            },
            {
                "name": "Opele",
                "description": "Divination chain",
                "quantity": 1,
                "use": "Secondary/quick divination"
            },
            {
                "name": "Opon Ifá",
                "description": "Divination tray",
                "quantity": 1,
                "use": "Sacred surface for casting"
            }
        ],
        "practitioners": [
            {
                "title": "Babalawo",
                "role": "Father of Secrets",
                "function": "Ifá priest and diviner"
            },
            {
                "title": "Iyanifa",
                "role": "Mother of Secrets", 
                "function": "Female Ifá priestess"
            }
        ]
    }

@router.get("/philosophy")
async def get_ifa_philosophy(db: Session = Depends(get_db)):
    """Get Ifá philosophical principles"""
    return {
        "title": "Ifá Philosophy",
        "principles": [
            {
                "name": "Balance and Harmony",
                "description": "All things exist in dynamic balance",
                "application": "Personal and social ethics"
            },
            {
                "name": "Interconnectedness",
                "description": "All creation is interconnected",
                "application": "Environmental and social responsibility"
            },
            {
                "name": "Character Development",
                "description": "Good character is the foundation of success",
                "application": "Personal development and leadership"
            }
        ],
        "scientific_connections": [
            {
                "field": "Binary Mathematics",
                "connection": "Ifá's 256 patterns mirror binary systems",
                "significance": "Ancient computational thinking"
            },
            {
                "field": "Systems Theory",
                "connection": "Holistic view of interconnected systems",
                "significance": "Complex systems understanding"
            }
        ]
    }
