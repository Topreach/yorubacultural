from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db

router = APIRouter()

@router.get("/")
async def get_diaspora_overview(db: Session = Depends(get_db)):
    """Get overview of Yoruba diaspora"""
    return {
        "title": "Yoruba Diaspora: Global Influence",
        "overview": {
            "description": "The global spread of Yoruba culture through migration, slavery, and voluntary movement",
            "estimated_population": "30+ million people of Yoruba descent worldwide",
            "major_regions": ["Americas", "Caribbean", "Europe", "Asia"]
        },
        "historical_context": {
            "transatlantic_slave_trade": "16th-19th centuries forced migration",
            "voluntary_migration": "20th-21st centuries economic and educational migration",
            "cultural_preservation": "Maintenance of traditions in new environments"
        }
    }

@router.get("/brazil")
async def get_brazil_info(db: Session = Depends(get_db)):
    """Get Yoruba influence in Brazil"""
    return {
        "country": "Brazil",
        "yoruba_influence": {
            "religion": "Candomblé - syncretic religion combining Yoruba deities with Catholic saints",
            "language": "Yoruba words in Brazilian Portuguese",
            "culture": "Music, dance, and culinary traditions"
        },
        "key_locations": [
            {
                "city": "Salvador, Bahia",
                "significance": "Center of Afro-Brazilian culture",
                "yoruba_elements": "Candomblé houses, traditional festivals"
            },
            {
                "city": "Rio de Janeiro",
                "significance": "Urban Yoruba cultural expressions",
                "yoruba_elements": "Samba schools with Yoruba themes"
            }
        ],
        "notable_practices": [
            {
                "practice": "Candomblé",
                "description": "Yoruba-derived religion with Orisa worship",
                "yoruba_terms": ["Orisa", "Axé", "Babalorixá"]
            },
            {
                "practice": "Capoeira",
                "description": "Martial art with Yoruba spiritual elements",
                "yoruba_influence": "Ritual movements and music"
            }
        ]
    }

@router.get("/cuba")
async def get_cuba_info(db: Session = Depends(get_db)):
    """Get Yoruba influence in Cuba"""
    return {
        "country": "Cuba",
        "yoruba_influence": {
            "religion": "Santería (Lukumí) - Yoruba religion syncretized with Catholicism",
            "language": "Lukumí language derived from Yoruba",
            "music": "Rhythms and instruments in Cuban music"
        },
        "key_practices": [
            {
                "practice": "Santería",
                "description": "Afro-Cuban religion based on Yoruba traditions",
                "deities": "Orisa known as Santos",
                "rituals": "Ceremonies, drumming, dance"
            },
            {
                "practice": "Batá Drumming",
                "description": "Sacred drumming tradition for Orisa",
                "yoruba_origin": "Traditional Yoruba percussion"
            }
        ],
        "cultural_contributions": [
            "Religious syncretism models",
            "Musical rhythms and instruments",
            "Language preservation efforts",
            "Academic study of African diaspora"
        ]
    }

@router.get("/caribbean")
async def get_caribbean_info(db: Session = Depends(get_db)):
    """Get Yoruba influence in Caribbean"""
    return {
        "region": "Caribbean",
        "countries": ["Trinidad and Tobago", "Jamaica", "Haiti", "Puerto Rico"],
        "yoruba_influence": {
            "trinidad_tobago": {
                "religion": "Shango Baptist (Orisha faith)",
                "practices": "Drumming, dancing, spirit possession",
                "yoruba_elements": "Orisa worship, Yoruba terminology"
            },
            "jamaica": {
                "influence": "Kumina and other spiritual practices",
                "yoruba_elements": "Drumming patterns, spiritual concepts"
            },
            "haiti": {
                "connection": "Vodou similarities with Yoruba practices",
                "shared_elements": "Spirit concepts, ritual practices"
            }
        },
        "shared_cultural_elements": [
            "Drumming traditions",
            "Spirit possession practices",
            "Ancestral veneration",
            "Healing practices"
        ]
    }

@router.get("/timeline")
async def get_diaspora_timeline(db: Session = Depends(get_db)):
    """Get timeline of Yoruba diaspora"""
    return {
        "title": "Yoruba Diaspora Timeline",
        "periods": [
            {
                "period": "Pre-16th Century",
                "description": "Yoruba civilization in West Africa",
                "key_events": ["Ile-Ife founding", "Oyo Empire establishment"]
            },
            {
                "period": "16th-19th Centuries",
                "description": "Transatlantic Slave Trade",
                "key_events": [
                    "First Yoruba enslaved people arrive in Americas",
                    "Establishment of Yoruba communities in Brazil, Cuba, Caribbean",
                    "Cultural preservation through religion and language"
                ]
            },
            {
                "period": "19th-20th Centuries",
                "description": "Post-slavery and early independence",
                "key_events": [
                    "Return migrations to Africa",
                    "Establishment of Yoruba cultural organizations",
                    "Academic study of Yoruba traditions"
                ]
            },
            {
                "period": "21st Century",
                "description": "Global recognition and digital preservation",
                "key_events": [
                    "UNESCO recognition of Ifá",
                    "Digital archiving projects",
                    "Global Yoruba cultural renaissance"
                ]
            }
        ]
    }
