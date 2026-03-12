"""
Ifá Service - Business logic for Ifá content management
"""
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc, asc
from app.models.ifa import IfaChapter, IfaVerse
from app.schemas.ifa import IfaChapterCreate, IfaVerseCreate
from app.database import get_db
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class IfaService:
    """Service for managing Ifá content"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def get_ifa_introduction(self) -> Dict[str, Any]:
        """Get Ifá introduction content"""
        try:
            # This would typically come from database or content files
            # For now, return structured introduction
            introduction = {
                "title": "Ifá: Introduction to the Sacred Oracle System",
                "overview": "Ifá is a Yoruba system of divination and a complex philosophical framework that represents one of Africa's most sophisticated intellectual traditions.",
                "core_components": {
                    "oracle_system": "256 Odù (sacred patterns/chapters)",
                    "divination_process": ["Àwẹ̀lẹ́", "Ikin", "Opon Ifá", "Àgbá Ifá"],
                    "philosophical_foundation": ["Ìwàpẹ̀lẹ́", "Àṣẹ", "Ori", "Egungun"]
                },
                "cultural_significance": {
                    "unesco_heritage": "2008",
                    "living_tradition": "Oral tradition spanning millennia",
                    "philosophical_system": "Complete philosophical system",
                    "ethical_framework": "Framework for community life"
                },
                "modern_relevance": [
                    "Guides personal and community decisions",
                    "Preserves Yoruba language and wisdom",
                    "Influences diaspora spiritual practices",
                    "Inspires academic research in comparative philosophy"
                ]
            }
            
            logger.info("Retrieved Ifá introduction")
            return introduction
            
        except Exception as e:
            logger.error(f"Error retrieving Ifá introduction: {str(e)}")
            raise
    
    async def get_odu_structure(self) -> Dict[str, Any]:
        """Get the structure of the 256 Odù system"""
        try:
            structure = {
                "total_odu": 256,
                "principal_odu": 16,
                "combinatorial_structure": "16 × 16 combinations",
                "binary_representation": True,
                "principal_odu_list": [
                    "Ọgbẹ̀", "Òyèkú", "Ìwòrì", "Òsún",
                    "Ìròsùn", "Ọ̀wárá", "Ọ̀dì", "Òfún",
                    "Ògúndá", "Ọ̀sá", "Ìká", "Òtúúrúpọn",
                    "Òtúá", "Ìrẹ̀tẹ̀", "Ọ̀sẹ̀", "Òfún"
                ],
                "mathematical_properties": {
                    "base_system": "Binary (16 × 16)",
                    "information_theory": "8-bit information encoding",
                    "combinatorial_mathematics": "Permutation and combination principles"
                }
            }
            
            logger.info("Retrieved Odù structure information")
            return structure
            
        except Exception as e:
            logger.error(f"Error retrieving Odù structure: {str(e)}")
            raise
    
    async def get_odu_chapters(
        self,
        skip: int = 0,
        limit: int = 100,
        principal_odu: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[IfaChapter]:
        """Get Odù chapters with filtering options"""
        query = self.db.query(IfaChapter)
        
        # Apply filters
        if principal_odu:
            query = query.filter(IfaChapter.principal_odu == principal_odu)
        
        if search:
            query = query.filter(
                or_(
                    IfaChapter.title.ilike(f"%{search}%"),
                    IfaChapter.yoruba_title.ilike(f"%{search}%"),
                    IfaChapter.description.ilike(f"%{search}%"),
                    IfaChapter.meaning.ilike(f"%{search}%")
                )
            )
        
        chapters = query.offset(skip).limit(limit).order_by(asc(IfaChapter.chapter_number)).all()
        
        logger.info(f"Retrieved {len(chapters)} Odù chapters")
        return chapters
    
    async def get_odu_by_id(self, chapter_id: int) -> Optional[IfaChapter]:
        """Get a specific Odù chapter by ID"""
        chapter = self.db.query(IfaChapter).filter(IfaChapter.id == chapter_id).first()
        if chapter:
            logger.info(f"Retrieved Odù chapter: {chapter.title}")
        else:
            logger.warning(f"Odù chapter not found: {chapter_id}")
        return chapter
    
    async def get_odu_verses(self, chapter_id: int) -> List[IfaVerse]:
        """Get all verses for a specific Odù chapter"""
        verses = self.db.query(IfaVerse).filter(
            IfaVerse.chapter_id == chapter_id
        ).order_by(asc(IfaVerse.verse_number)).all()
        
        logger.info(f"Retrieved {len(verses)} verses for chapter {chapter_id}")
        return verses
    
    async def create_odu_chapter(
        self, 
        chapter_data: IfaChapterCreate
    ) -> IfaChapter:
        """Create a new Odù chapter"""
        try:
            db_chapter = IfaChapter(
                chapter_number=chapter_data.chapter_number,
                title=chapter_data.title,
                yoruba_title=chapter_data.yoruba_title,
                principal_odu=chapter_data.principal_odu,
                combination_odu=chapter_data.combination_odu,
                element=chapter_data.element,
                direction=chapter_data.direction,
                color=chapter_data.color,
                symbol=chapter_data.symbol,
                description=chapter_data.description,
                meaning=chapter_data.meaning,
                scientific_connections=chapter_data.scientific_connections,
                practical_applications=chapter_data.practical_applications,
                modern_relevance=chapter_data.modern_relevance
            )
            
            self.db.add(db_chapter)
            self.db.commit()
            self.db.refresh(db_chapter)
            
            logger.info(f"Created Odù chapter: {db_chapter.title}")
            return db_chapter
            
        except Exception as e:
            logger.error(f"Error creating Odù chapter: {str(e)}")
            self.db.rollback()
            raise
    
    async def create_odu_verse(
        self,
        chapter_id: int,
        verse_data: IfaVerseCreate
    ) -> IfaVerse:
        """Create a new verse for an Odù chapter"""
        try:
            db_verse = IfaVerse(
                chapter_id=chapter_id,
                verse_number=verse_data.verse_number,
                yoruba_text=verse_data.yoruba_text,
                english_translation=verse_data.english_translation,
                interpretation=verse_data.interpretation,
                cultural_context=verse_data.cultural_context
            )
            
            self.db.add(db_verse)
            self.db.commit()
            self.db.refresh(db_verse)
            
            logger.info(f"Created Odù verse for chapter {chapter_id}")
            return db_verse
            
        except Exception as e:
            logger.error(f"Error creating Odù verse: {str(e)}")
            self.db.rollback()
            raise
    
    async def search_ifa_content(
        self,
        query: str,
        limit: int = 20
    ) -> List[Dict[str, Any]]:
        """Search Ifá content across chapters and verses"""
        try:
            # Search chapters
            chapters = self.db.query(IfaChapter).filter(
                or_(
                    IfaChapter.title.ilike(f"%{query}%"),
                    IfaChapter.yoruba_title.ilike(f"%{query}%"),
                    IfaChapter.description.ilike(f"%{query}%"),
                    IfaChapter.meaning.ilike(f"%{query}%")
                )
            ).limit(limit).all()
            
            # Search verses
            verses = self.db.query(IfaVerse).filter(
                or_(
                    IfaVerse.yoruba_text.ilike(f"%{query}%"),
                    IfaVerse.english_translation.ilike(f"%{query}%"),
                    IfaVerse.interpretation.ilike(f"%{query}%")
                )
            ).limit(limit).all()
            
            results = []
            
            # Add chapter results
            for chapter in chapters:
                results.append({
                    "type": "chapter",
                    "id": chapter.id,
                    "title": chapter.title,
                    "yoruba_title": chapter.yoruba_title,
                    "description": chapter.description[:200] + "..." if len(chapter.description) > 200 else chapter.description,
                    "principal_odu": chapter.principal_odu
                })
            
            # Add verse results
            for verse in verses:
                results.append({
                    "type": "verse",
                    "id": verse.id,
                    "chapter_id": verse.chapter_id,
                    "yoruba_text": verse.yoruba_text[:100] + "..." if len(verse.yoruba_text) > 100 else verse.yoruba_text,
                    "english_translation": verse.english_translation[:100] + "..." if len(verse.english_translation) > 100 else verse.english_translation,
                    "interpretation": verse.interpretation[:150] + "..." if len(verse.interpretation) > 150 else verse.interpretation
                })
            
            logger.info(f"Search for '{query}' returned {len(results)} results")
            return results
            
        except Exception as e:
            logger.error(f"Error searching Ifá content: {str(e)}")
            raise
    
    async def get_ifa_statistics(self) -> Dict[str, Any]:
        """Get statistics about Ifá content"""
        try:
            total_chapters = self.db.query(IfaChapter).count()
            total_verses = self.db.query(IfaVerse).count()
            
            # Count by principal Odù
            principal_odu_count = self.db.query(
                IfaChapter.principal_odu,
                self.db.func.count(IfaChapter.id)
            ).group_by(IfaChapter.principal_odu).all()
            
            statistics = {
                "total_chapters": total_chapters,
                "total_verses": total_verses,
                "principal_odu_distribution": dict(principal_odu_count),
                "completion_percentage": (total_chapters / 256) * 100,
                "last_updated": datetime.utcnow().isoformat()
            }
            
            logger.info("Generated Ifá content statistics")
            return statistics
            
        except Exception as e:
            logger.error(f"Error generating Ifá statistics: {str(e)}")
            raise


# Dependency injection function
def get_ifa_service(db: Session = Depends(get_db)) -> IfaService:
    """Get Ifá service instance"""
    return IfaService(db)
