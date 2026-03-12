from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db

router = APIRouter()

@router.get("/")
async def get_proverbs(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    """Get Yoruba proverbs with translations"""
    return {
        "proverbs": [
            {
                "id": 1,
                "yoruba": "Àkọ́ni kì í ṣe ẹlẹ́ṣin",
                "english": "A brave person is not a slave",
                "pronunciation": "Ah-KOH-nee kee ee sheh-eh-SHEEN",
                "meaning": "Courage leads to freedom",
                "context": "Encourages bravery and self-reliance",
                "category": "courage",
                "audio_url": "/media/audio/proverbs/akoni_ki_i_se_esin.mp3"
            },
            {
                "id": 2,
                "yoruba": "Ìwà lẹ́ṣẹ̀",
                "english": "Character is beauty",
                "pronunciation": "EE-wah leh-SHEH",
                "meaning": "Good character is more valuable than physical appearance",
                "context": "Emphasizes moral integrity over external beauty",
                "category": "character",
                "audio_url": "/media/audio/proverbs/iwa_lese.mp3"
            },
            {
                "id": 3,
                "yoruba": "Àjọ́wọ́ a fi ọwọ́ ṣe ẹni tí kò ní ọwọ́",
                "english": "A handshake is done with one who has hands",
                "pronunciation": "Ah-JOH-woh ah fee OH-woh sheh EH-nee tee koh NEE OH-woh",
                "meaning": "Cooperation requires mutual capability",
                "context": "Teaches about partnership and mutual respect",
                "category": "cooperation",
                "audio_url": "/media/audio/proverbs/ajowo_a_owo_je_eni.mp3"
            },
            {
                "id": 4,
                "yoruba": "Owó ẹyẹ kò lé d'owó ẹyẹ àkókó",
                "english": "A chick's wing cannot become a full-grown bird's wing overnight",
                "pronunciation": "OH-woh EH-yeh koh leh day OH-woh EH-yeh ah-KOH-koh",
                "meaning": "Growth takes time and patience",
                "context": "Teaches patience and gradual development",
                "category": "patience",
                "audio_url": "/media/audio/proverbs/owo_eye_ko_le_owo_eye_akoko.mp3"
            }
        ],
        "total_count": 4,
        "categories": ["courage", "character", "cooperation", "patience", "wisdom", "family"]
    }

@router.get("/{proverb_id}")
async def get_proverb_details(proverb_id: int, db: Session = Depends(get_db)):
    """Get detailed proverb information"""
    proverbs_db = {
        1: {
            "yoruba": "Àkọ́ni kì í ṣe ẹlẹ́ṣin",
            "english": "A brave person is not a slave",
            "detailed_analysis": {
                "word_breakdown": {
                    "àkọ́ni": "brave person, hero, champion",
                    "kì í ṣe": "is not, never becomes",
                    "ẹlẹ́ṣin": "slave, servant"
                },
                "cultural_context": "In traditional Yoruba society, bravery and courage were highly valued virtues that distinguished free people from those in bondage",
                "modern_application": "This proverb encourages standing up for justice and maintaining personal integrity in the face of oppression",
                "related_concepts": ["courage", "freedom", "dignity", "self-respect"],
                "variations": [
                    "Àkọ́ni ló ń ṣe akọni",
                    "Ẹni tí kò bá ní akọni, a fi ẹ̀pa ń yọ̀"
                ]
            }
        }
    }
    
    if proverb_id not in proverbs_db:
        raise HTTPException(status_code=404, detail="Proverb not found")
    
    return proverbs_db[proverb_id]

@router.get("/category/{category}")
async def get_proverbs_by_category(category: str, skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    """Get proverbs by category"""
    return {
        "category": category,
        "proverbs": [
            {
                "id": 2,
                "yoruba": "Ìwà lẹ́ṣẹ̀",
                "english": "Character is beauty",
                "category": category
            }
        ]
    }
