from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db

router = APIRouter()

@router.get("/")
async def get_all_orisa(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    """Get all Orisa"""
    return {
        "orisa": [
            {
                "id": "orunmila",
                "name_yoruba": "Ọ̀rúnmìlà",
                "name_english": "Orunmila",
                "epithet": "Eleri Ipin",
                "domain": "divination",
                "attributes": ["wisdom", "knowledge", "destiny"],
                "symbols": ["ikin", "opon_ifa", "awe"],
                "colors": ["green", "yellow", "white"],
                "numbers": [16, 256]
            },
            {
                "id": "ogun",
                "name_yoruba": "Ògún",
                "name_english": "Ogun",
                "epithet": "Osin Imole",
                "domain": "iron, technology, war",
                "attributes": ["strength", "technology", "justice"],
                "symbols": ["iron", "machete", "railroad"],
                "colors": ["green", "black"],
                "numbers": [3, 7]
            },
            {
                "id": "obatala",
                "name_yoruba": "Obàtálá",
                "name_english": "Obatala",
                "epithet": "Orisha Nla",
                "domain": "creation, wisdom",
                "attributes": ["peace", "purity", "creation"],
                "symbols": ["white cloth", "cowrie shells", "sacred staff"],
                "colors": ["white"],
                "numbers": [8, 24]
            },
            {
                "id": "osun",
                "name_yoruba": "Ọ̀ṣun",
                "name_english": "Osun",
                "epithet": "Olomo Yooyo",
                "domain": "water, fertility, love",
                "attributes": ["beauty", "fertility", "sweetness"],
                "symbols": ["river", "honey", "copper"],
                "colors": ["yellow", "gold", "amber"],
                "numbers": [5, 11]
            },
            {
                "id": "sango",
                "name_yoruba": "Ṣàngó",
                "name_english": "Sango",
                "epithet": "Oba Koso",
                "domain": "lightning, fire, justice",
                "attributes": ["justice", "power", "passion"],
                "symbols": ["double axe", "fire", "red cloth"],
                "colors": ["red", "white"],
                "numbers": [6, 12]
            },
            {
                "id": "esu",
                "name_yoruba": "Èṣù",
                "name_english": "Esu",
                "epithet": "Elegbara",
                "domain": "messenger, crossroads",
                "attributes": ["communication", "balance", "opportunity"],
                "symbols": ["crossroads", "staff", "cowries"],
                "colors": ["red", "black"],
                "numbers": [21]
            }
        ]
    }

@router.get("/{orisa_id}")
async def get_orisa_details(orisa_id: str, db: Session = Depends(get_db)):
    """Get specific Orisa details"""
    orisa_data = {
        "orunmila": {
            "stories": [
                {
                    "title": "Orunmila and the Creation of Knowledge",
                    "summary": "How Orunmila brought divine knowledge to humanity",
                    "lesson": "Knowledge is sacred and should be preserved"
                }
            ],
            "practices": [
                {
                    "name": "Ifa Divination",
                    "description": "Sacred consultation for guidance",
                    "tools": ["ikin", "opele", "opon ifa"]
                }
            ]
        }
    }
    
    if orisa_id not in orisa_data:
        raise HTTPException(status_code=404, detail="Orisa not found")
    
    return orisa_data[orisa_id]
