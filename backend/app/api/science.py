from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db

router = APIRouter()

@router.get("/combinatorics")
async def get_combinatorics_info(db: Session = Depends(get_db)):
    """Get information about Ifá combinatorial mathematics"""
    return {
        "title": "Ifá and Combinatorial Mathematics",
        "overview": {
            "description": "Ifá's 256 Odù represent one of the world's earliest documented binary systems",
            "mathematical_significance": "The system demonstrates sophisticated understanding of combinatorial principles"
        },
        "binary_system": {
            "total_patterns": 256,
            "calculation": "16 major Odù × 16 minor Odù = 256 combinations",
            "binary_representation": "Each Odu represents a unique 8-bit pattern",
            "modern_equivalence": "Similar to modern computing's byte system"
        },
        "mathematical_principles": [
            {
                "principle": "Permutation",
                "ifa_application": "Arrangement of 16 sacred palm nuts",
                "modern_equivalent": "Permutations in discrete mathematics"
            },
            {
                "principle": "Combination",
                "ifa_application": "Selection of Odù patterns",
                "modern_equivalent": "Combinatorial analysis"
            },
            {
                "principle": "Binary Logic",
                "ifa_application": "Open/closed positions of divination chains",
                "modern_equivalent": "Boolean algebra and computing"
            }
        ],
        "historical_significance": {
            "timeline": "Predates modern binary computing by centuries",
            "innovation": "African contribution to mathematical thinking",
            "continuity": "Still practiced in its original form today"
        }
    }

@router.get("/binary-logic")
async def get_binary_logic_info(db: Session = Depends(get_db)):
    """Get information about Ifá binary logic systems"""
    return {
        "title": "Ifá Binary Logic",
        "fundamentals": {
            "description": "Ifá operates on a binary principle similar to modern computing",
            "basic_unit": "Each position can be open (1) or closed (0)",
            "pattern_length": "8 positions per Odu",
            "total_combinations": "2^8 = 256 unique patterns"
        },
        "comparison_with_modern_computing": {
            "ifa_system": "Sacred patterns for spiritual guidance",
            "modern_computing": "Binary patterns for data processing",
            "shared_principle": "Binary representation of complex information",
            "difference": "Purpose and interpretation methodology"
        },
        "practical_applications": [
            {
                "ifa_use": "Divination and spiritual guidance",
                "logic_principle": "Pattern recognition and interpretation"
            },
            {
                "ifa_use": "Decision making systems",
                "logic_principle": "Binary choice trees"
            },
            {
                "ifa_use": "Knowledge preservation",
                "logic_principle": "Efficient information encoding"
            }
        ]
    }

@router.get("/systems-theory")
async def get_systems_theory_info(db: Session = Depends(get_db)):
    """Get information about Ifá systems thinking"""
    return {
        "title": "Ifá and Systems Theory",
        "overview": {
            "description": "Ifá demonstrates sophisticated understanding of complex systems and their interconnections",
            "key_concept": "Holistic approach to understanding reality"
        },
        "systems_principles": [
            {
                "principle": "Interconnectedness",
                "ifa_expression": "All creation is connected through Àṣẹ",
                "modern_equivalent": "Network theory and systems thinking"
            },
            {
                "principle": "Feedback Loops",
                "ifa_expression": "Actions create consequences that return to the actor",
                "modern_equivalent": "Cybernetics and feedback systems"
            },
            {
                "principle": "Emergence",
                "ifa_expression": "Complex patterns emerge from simple binary combinations",
                "modern_equivalent": "Complexity theory and emergent behavior"
            }
        ],
        "applications": [
            "Social organization and governance",
            "Environmental management",
            "Personal development and character formation",
            "Conflict resolution and community harmony"
        ]
    }

@router.get("/cognitive-science")
async def get_cognitive_science_info(db: Session = Depends(get_db)):
    """Get information about Ifá and cognitive science"""
    return {
        "title": "Ifá and Cognitive Science",
        "memory_systems": {
            "oral_tradition": "Sophisticated mnemonic techniques for preserving 256 Odù",
            "pattern_recognition": "Binary patterns aid memory retention",
            "narrative_encoding": "Stories and verses encode complex information"
        },
        "decision_making": {
            "structured_thinking": "Ifá provides systematic approach to complex decisions",
            "pattern_matching": "Current situations matched to historical precedents",
            "probabilistic_thinking": "Multiple possible outcomes considered"
        },
        "learning_theory": {
            "layered_knowledge": "Beginner to advanced levels of understanding",
            "experiential_learning": "Direct practice and observation",
            "community_learning": "Knowledge transmitted through social structures"
        }
    }
