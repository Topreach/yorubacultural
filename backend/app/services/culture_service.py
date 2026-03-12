"""
Culture Service - Business logic for cultural content management
"""
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc, asc
from app.models.culture import CulturalEvent
from app.schemas.culture import CulturalEventCreate, CulturalEventUpdate
from app.database import get_db
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class CultureService:
    """Service for managing cultural content"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def get_cultural_events(
        self,
        skip: int = 0,
        limit: int = 100,
        event_type: Optional[str] = None,
        season: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[CulturalEvent]:
        """Get cultural events with filtering options"""
        query = self.db.query(CulturalEvent)
        
        # Apply filters
        if event_type:
            query = query.filter(CulturalEvent.event_type.ilike(f"%{event_type}%"))
        
        if season:
            query = query.filter(CulturalEvent.season.ilike(f"%{season}%"))
        
        if search:
            query = query.filter(
                or_(
                    CulturalEvent.name.ilike(f"%{search}%"),
                    CulturalEvent.description.ilike(f"%{search}%"),
                    CulturalEvent.significance.ilike(f"%{search}%")
                )
            )
        
        # Apply pagination and ordering
        events = query.offset(skip).limit(limit).order_by(desc(CulturalEvent.created_at)).all()
        
        logger.info(f"Retrieved {len(events)} cultural events")
        return events
    
    async def get_cultural_event_by_id(self, event_id: int) -> Optional[CulturalEvent]:
        """Get a specific cultural event by ID"""
        event = self.db.query(CulturalEvent).filter(CulturalEvent.id == event_id).first()
        if event:
            logger.info(f"Retrieved cultural event: {event.name}")
        else:
            logger.warning(f"Cultural event not found: {event_id}")
        return event
    
    async def create_cultural_event(
        self, 
        event_data: CulturalEventCreate
    ) -> CulturalEvent:
        """Create a new cultural event"""
        try:
            db_event = CulturalEvent(
                name=event_data.name,
                yoruba_name=event_data.yoruba_name,
                event_type=event_data.event_type,
                description=event_data.description,
                yoruba_description=event_data.yoruba_description,
                season=event_data.season,
                duration_days=event_data.duration_days,
                location=event_data.location,
                significance=event_data.significance,
                practices=event_data.practices,
                yoruba_practices=event_data.yoruba_practices,
                image_url=event_data.image_url,
                audio_url=event_data.audio_url,
                video_url=event_data.video_url
            )
            
            self.db.add(db_event)
            self.db.commit()
            self.db.refresh(db_event)
            
            logger.info(f"Created cultural event: {db_event.name}")
            return db_event
            
        except Exception as e:
            logger.error(f"Error creating cultural event: {str(e)}")
            self.db.rollback()
            raise
    
    async def update_cultural_event(
        self,
        event_id: int,
        event_data: CulturalEventUpdate
    ) -> Optional[CulturalEvent]:
        """Update an existing cultural event"""
        try:
            db_event = await self.get_cultural_event_by_id(event_id)
            if not db_event:
                return None
            
            # Update fields that are provided
            update_data = event_data.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_event, field, value)
            
            db_event.updated_at = datetime.utcnow()
            self.db.commit()
            self.db.refresh(db_event)
            
            logger.info(f"Updated cultural event: {db_event.name}")
            return db_event
            
        except Exception as e:
            logger.error(f"Error updating cultural event: {str(e)}")
            self.db.rollback()
            raise
    
    async def delete_cultural_event(self, event_id: int) -> bool:
        """Delete a cultural event"""
        try:
            db_event = await self.get_cultural_event_by_id(event_id)
            if not db_event:
                return False
            
            self.db.delete(db_event)
            self.db.commit()
            
            logger.info(f"Deleted cultural event: {db_event.name}")
            return True
            
        except Exception as e:
            logger.error(f"Error deleting cultural event: {str(e)}")
            self.db.rollback()
            raise
    
    async def get_events_by_type(self, event_type: str) -> List[CulturalEvent]:
        """Get all events of a specific type"""
        events = self.db.query(CulturalEvent).filter(
            CulturalEvent.event_type == event_type
        ).order_by(asc(CulturalEvent.name)).all()
        
        logger.info(f"Retrieved {len(events)} events of type: {event_type}")
        return events
    
    async def get_seasonal_events(self, season: str) -> List[CulturalEvent]:
        """Get events for a specific season"""
        events = self.db.query(CulturalEvent).filter(
            CulturalEvent.season == season
        ).order_by(desc(CulturalEvent.created_at)).all()
        
        logger.info(f"Retrieved {len(events)} seasonal events for: {season}")
        return events
    
    async def search_cultural_content(
        self,
        query: str,
        limit: int = 20
    ) -> List[Dict[str, Any]]:
        """Search cultural content across all fields"""
        try:
            events = self.db.query(CulturalEvent).filter(
                or_(
                    CulturalEvent.name.ilike(f"%{query}%"),
                    CulturalEvent.yoruba_name.ilike(f"%{query}%"),
                    CulturalEvent.description.ilike(f"%{query}%"),
                    CulturalEvent.yoruba_description.ilike(f"%{query}%"),
                    CulturalEvent.significance.ilike(f"%{query}%"),
                    CulturalEvent.practices.ilike(f"%{query}%")
                )
            ).limit(limit).all()
            
            results = []
            for event in events:
                results.append({
                    "id": event.id,
                    "name": event.name,
                    "yoruba_name": event.yoruba_name,
                    "event_type": event.event_type,
                    "description": event.description[:200] + "..." if len(event.description) > 200 else event.description,
                    "season": event.season,
                    "location": event.location
                })
            
            logger.info(f"Search for '{query}' returned {len(results)} results")
            return results
            
        except Exception as e:
            logger.error(f"Error searching cultural content: {str(e)}")
            raise
    
    async def get_cultural_statistics(self) -> Dict[str, Any]:
        """Get statistics about cultural content"""
        try:
            total_events = self.db.query(CulturalEvent).count()
            
            # Count by event type
            event_types = self.db.query(
                CulturalEvent.event_type,
                self.db.func.count(CulturalEvent.id)
            ).group_by(CulturalEvent.event_type).all()
            
            # Count by season
            seasons = self.db.query(
                CulturalEvent.season,
                self.db.func.count(CulturalEvent.id)
            ).group_by(CulturalEvent.season).all()
            
            statistics = {
                "total_events": total_events,
                "event_types": dict(event_types),
                "seasons": dict(seasons),
                "last_updated": datetime.utcnow().isoformat()
            }
            
            logger.info("Generated cultural content statistics")
            return statistics
            
        except Exception as e:
            logger.error(f"Error generating statistics: {str(e)}")
            raise


# Dependency injection function
def get_culture_service(db: Session = Depends(get_db)) -> CultureService:
    """Get culture service instance"""
    return CultureService(db)
