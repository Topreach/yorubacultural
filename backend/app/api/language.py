from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db

router = APIRouter()

@router.get("/alphabet")
async def get_yoruba_alphabet(db: Session = Depends(get_db)):
    """Get Yoruba alphabet with pronunciation"""
    return {
        "title": "Yoruba Alphabet",
        "consonants": [
            {"letter": "b", "pronunciation": "b as in boy", "example": "bàbá (father)"},
            {"letter": "d", "pronunciation": "d as in dog", "example": "dúró (stop)"},
            {"letter": "f", "pronunciation": "f as in fish", "example": "fẹ́ (want)"},
            {"letter": "g", "pronunciation": "g as in go", "example": "gòkè (mountain)"},
            {"letter": "gb", "pronunciation": "implosive b sound", "example": "gbọ́n (hear)"},
            {"letter": "h", "pronunciation": "h as in hat", "example": "hà (hate)"},
            {"letter": "j", "pronunciation": "j as in jeep", "example": "jẹ́ (eat)"},
            {"letter": "k", "pronunciation": "k as in key", "example": "kíkún (full)"},
            {"letter": "l", "pronunciation": "l as in love", "example": "lá (cut)"},
            {"letter": "m", "pronunciation": "m as in man", "example": "má (don't)"},
            {"letter": "n", "pronunciation": "n as in no", "example": "ní (have)"},
            {"letter": "p", "pronunciation": "p as in pen", "example": "pẹ̀ (lie down)"},
            {"letter": "r", "pronunciation": "flapped r", "example": "rò (think)"},
            {"letter": "s", "pronunciation": "s as in see", "example": "sí (open)"},
            {"letter": "ṣ", "pronunciation": "sh as in shoe", "example": "ṣe (do)"},
            {"letter": "t", "pronunciation": "t as in tea", "example": "tí (that)"},
            {"letter": "w", "pronunciation": "w as in we", "example": "wá (come)"},
            {"letter": "y", "pronunciation": "y as in yes", "example": "yìn (you)"}
        ],
        "vowels": [
            {"letter": "a", "pronunciation": "a as in father", "tones": ["à", "á", "ā"]},
            {"letter": "e", "pronunciation": "e as in bet", "tones": ["è", "é", "ē"]},
            {"letter": "ẹ", "pronunciation": "e as in met", "tones": ["ẹ̀", "ẹ́", "ẹ̄"]},
            {"letter": "i", "pronunciation": "i as in see", "tones": ["ì", "í", "ī"]},
            {"letter": "o", "pronunciation": "o as in go", "tones": ["ò", "ó", "ō"]},
            {"letter": "ọ", "pronunciation": "o as in not", "tones": ["ọ̀", "ọ́", "ọ̄"]},
            {"letter": "u", "pronunciation": "u as in put", "tones": ["ù", "ú", "ū"]}
        ]
    }

@router.get("/tones")
async def get_tone_system(db: Session = Depends(get_db)):
    """Get Yoruba tone system"""
    return {
        "title": "Yoruba Tone System",
        "overview": {
            "description": "Yoruba is a tonal language with three distinct tones that change word meaning",
            "importance": "Tone is as important as vowel/consonant sounds for comprehension"
        },
        "tones": [
            {
                "tone": "High Tone",
                "symbol": "á",
                "mark": "acute accent (´)",
                "pronunciation": "higher pitch",
                "example": "bá (to meet) vs ba (to refuse)"
            },
            {
                "tone": "Mid Tone",
                "symbol": "ā",
                "mark": "macron (¯) or unmarked",
                "pronunciation": "normal pitch",
                "example": "bā (to meet)"
            },
            {
                "tone": "Low Tone",
                "symbol": "à",
                "mark": "grave accent (`)",
                "pronunciation": "lower pitch",
                "example": "bà (to refuse)"
            }
        ],
        "tone_patterns": [
            {
                "pattern": "High-High",
                "example": "bábá (father)",
                "meaning": "paternal figure"
            },
            {
                "pattern": "Low-Low",
                "example": "bàbà (father)",
                "meaning": "paternal figure (alternative)"
            },
            {
                "pattern": "High-Low",
                "example": "ó wà (he/she is present)",
                "meaning": "presence"
            }
        ]
    }

@router.get("/pronunciation-guides")
async def get_pronunciation_guides(db: Session = Depends(get_db)):
    """Get pronunciation guides for common phrases"""
    return {
        "title": "Yoruba Pronunciation Guide",
        "greetings": [
            {
                "phrase": "Ẹ káàárọ̀",
                "translation": "Good morning",
                "pronunciation": "EH kah-AH-roh",
                "notes": "Used until noon"
            },
            {
                "phrase": "Ẹ káàsán",
                "translation": "Good afternoon", 
                "pronunciation": "EH kah-AH-shahn",
                "notes": "Used from noon to evening"
            },
            {
                "phrase": "Ẹ káalẹ́",
                "translation": "Good evening",
                "pronunciation": "EH kah-AH-leh",
                "notes": "Used in evening hours"
            },
            {
                "phrase": "Báwo ni?",
                "translation": "How are you?",
                "pronunciation": "BAH-woh nee",
                "notes": "Common greeting"
            },
            {
                "phrase": "Mo wá dáadáa",
                "translation": "I am fine",
                "pronunciation": "moh WAH DAH-dah",
                "notes": "Standard response"
            }
        ],
        "essential_phrases": [
            {
                "phrase": "Ẹ ṣé",
                "translation": "Thank you",
                "pronunciation": "EH sheh",
                "notes": "Expressing gratitude"
            },
            {
                "phrase": "Jẹ́ kí n sọ̀rò̀",
                "translation": "Let me speak",
                "pronunciation": "jeh KEE n saw-RAW",
                "notes": "Requesting to speak"
            },
            {
                "phrase": "Kí ni orúkọ rẹ?",
                "translation": "What is your name?",
                "pronunciation": "KEE nee oh-ROO-kaw reh",
                "notes": "Asking for name"
            }
        ]
    }

@router.get("/vocabulary")
async def get_vocabulary_categories(db: Session = Depends(get_db)):
    """Get vocabulary by categories"""
    return {
        "title": "Yoruba Vocabulary",
        "categories": [
            {
                "category": "Family",
                "words": [
                    {"yoruba": "bàbá", "english": "father", "pronunciation": "BAH-bah"},
                    {"yoruba": "ìyá", "english": "mother", "pronunciation": "EE-yah"},
                    {"yoruba": "ọmọ", "english": "child", "pronunciation": "OH-moh"},
                    {"yoruba": "ègbọ́n", "english": "sibling", "pronunciation": "ehg-BOHN"}
                ]
            },
            {
                "category": "Numbers",
                "words": [
                    {"yoruba": "okàn", "english": "one", "pronunciation": "oh-KAHN"},
                    {"yoruba": "eéjì", "english": "two", "pronunciation": "eh-EH-jee"},
                    {"yoruba": "ẹ̀ta", "english": "three", "pronunciation": "eh-TAH"},
                    {"yoruba": "ẹ̀rìn", "english": "four", "pronunciation": "eh-REEN"}
                ]
            },
            {
                "category": "Nature",
                "words": [
                    {"yoruba": "orún", "english": "sun", "pronunciation": "oh-ROON"},
                    {"yoruba": "oṣùpá", "english": "moon", "pronunciation": "oh-SHOO-pah"},
                    {"yoruba": "omí", "english": "water", "pronunciation": "oh-MEE"},
                    {"yoruba": "igí", "english": "tree", "pronunciation": "ee-GEE"}
                ]
            }
        ]
    }
