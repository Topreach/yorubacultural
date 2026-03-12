"""
Odù Engine for Symbolic Guidance System
Educational reflection system inspired by 256 Odù of Ifá
"""
import random
from typing import Dict, List, Optional, Any
from sqlalchemy.orm import Session
from app.models.odu_insight import OduInsight, UserGuidanceSession, PatternRecurrence
from datetime import datetime


class OduEngine:
    """
    Core engine for selecting and processing Odù for symbolic guidance
    """
    
    def __init__(self, db: Session):
        self.db = db
        self.category_weights = {
            "relationships": {
                "betrayal": 3,
                "communication": 2,
                "loyalty": 2,
                "patience": 3,
                "trust": 2,
                "family": 2
            },
            "health": {
                "healing": 3,
                "prevention": 2,
                "mental_health": 2,
                "physical_wellness": 2,
                "balance": 2
            },
            "career": {
                "leadership": 3,
                "discipline": 2,
                "innovation": 2,
                "collaboration": 2,
                "ambition": 2
            },
            "destiny_confusion": {
                "clarity": 3,
                "purpose": 3,
                "direction": 2,
                "calling": 2,
                "uncertainty": 2
            },
            "spiritual_unrest": {
                "peace": 3,
                "connection": 2,
                "faith": 2,
                "ritual": 2,
                "meditation": 2
            },
            "repeated_failure": {
                "persistence": 3,
                "learning": 2,
                "strategy": 2,
                "adaptation": 2,
                "resilience": 2
            },
            "fear_anxiety": {
                "courage": 3,
                "calm": 2,
                "confidence": 2,
                "security": 2,
                "trust": 2
            },
            "financial_struggle": {
                "prosperity": 3,
                "opportunity": 2,
                "discipline": 2,
                "generosity": 2,
                "abundance": 2
            },
            "leadership_issues": {
                "responsibility": 3,
                "wisdom": 2,
                "justice": 2,
                "service": 2,
                "guidance": 2
            }
        }
    
    def select_odu_by_category(self, category: str, emotion: Optional[str] = None) -> OduInsight:
        """
        Select Odù based on category and emotional state
        Uses weighted random selection for appropriate themes
        """
        # Get all Odù from database
        all_odu = self.db.query(OduInsight).all()
        
        # Filter by category tags
        category_odu = []
        category_weights = self.category_weights.get(category, {})
        
        for odu in all_odu:
            odu_tags = odu.category_tags if isinstance(odu.category_tags, list) else []
            
            # Calculate relevance score
            relevance_score = 0
            for tag in odu_tags:
                if tag.lower() in category_weights:
                    relevance_score += category_weights[tag.lower()]
            
            if relevance_score > 0:
                category_odu.append((odu, relevance_score))
        
        if not category_odu:
            # Fallback to random if no category match
            return random.choice(all_odu)
        
        # Weighted random selection based on relevance
        selected_odu = self._weighted_random_choice(category_odu)
        
        # Track pattern recurrence
        self._track_pattern_recurrence(selected_odu, category)
        
        return selected_odu
    
    def _weighted_random_choice(self, odu_list: List[tuple]) -> OduInsight:
        """
        Select Odù using weighted random choice
        """
        if not odu_list:
            raise ValueError("No Odù provided for selection")
        
        total_weight = sum(weight for _, weight in odu_list)
        if total_weight == 0:
            # Equal probability if all weights are zero
            return random.choice([odu for odu, _ in odu_list])
        
        random_weight = random.uniform(0, total_weight)
        current_weight = 0
        
        for odu, weight in odu_list:
            current_weight += weight
            if random_weight <= current_weight:
                return odu
        
        # Fallback to last item
        return odu_list[-1][0]
    
    def _track_pattern_recurrence(self, odu: OduInsight, category: str):
        """
        Track recurring themes in user sessions
        """
        # Extract main themes from Odù
        odu_tags = odu.category_tags if isinstance(odu.category_tags, list) else []
        
        for tag in odu_tags:
            existing_pattern = self.db.query(PatternRecurrence).filter(
                PatternRecurrence.theme_category == tag.lower()
            ).first()
            
            if existing_pattern:
                existing_pattern.occurrence_count += 1
                existing_pattern.last_occurrence = datetime.utcnow()
                existing_pattern.updated_at = datetime.utcnow()
                
                # Generate learning suggestion after 3+ occurrences
                if existing_pattern.occurrence_count >= 3:
                    existing_pattern.learning_suggestion = (
                        f"You frequently encounter themes of {tag}. "
                        f"Consider exploring our advanced learning path on {tag} and {category}."
                    )
            else:
                new_pattern = PatternRecurrence(
                    theme_category=tag.lower(),
                    occurrence_count=1,
                    last_occurrence=datetime.utcnow(),
                    learning_suggestion=None
                )
                self.db.add(new_pattern)
        
        self.db.commit()
    
    def create_guidance_session(self, user_id: str, category: str, 
                             emotion: Optional[str] = None, 
                             description: Optional[str] = None) -> Dict[str, Any]:
        """
        Create a new guidance session for the user
        """
        # Select appropriate Odù
        selected_odu = self.select_odu_by_category(category, emotion)
        
        # Create session record
        session = UserGuidanceSession(
            user_id=user_id,
            category=category,
            emotional_state=emotion,
            selected_odu_id=selected_odu.id,
            user_description=description
        )
        
        self.db.add(session)
        self.db.commit()
        
        return {
            "session_id": str(session.id),
            "selected_odu": {
                "id": str(selected_odu.id),
                "name_yoruba": selected_odu.name_yoruba,
                "name_english": selected_odu.name_english,
                "number": selected_odu.number,
                "core_theme": selected_odu.core_theme,
                "binary_pattern": selected_odu.binary_pattern,
                "element": selected_odu.element,
                "direction": selected_odu.direction,
                "color": selected_odu.color
            },
            "category": category,
            "emotional_state": emotion,
            "timestamp": session.created_at.isoformat()
        }
    
    def get_odu_reflection(self, odu_id: str) -> Dict[str, Any]:
        """
        Get complete reflection data for selected Odù
        """
        odu = self.db.query(OduInsight).filter(OduInsight.id == odu_id).first()
        
        if not odu:
            return {"error": "Odù not found"}
        
        return {
            "odu_overview": {
                "name_yoruba": odu.name_yoruba,
                "name_english": odu.name_english,
                "number": odu.number,
                "core_theme": odu.core_theme,
                "element": odu.element,
                "direction": odu.direction,
                "color": odu.color,
                "binary_pattern": odu.binary_pattern
            },
            "narrative_reflection": odu.narrative,
            "ethical_insight": odu.ethical_focus,
            "psychological_interpretation": odu.psychology_focus,
            "cultural_context": odu.cultural_context,
            "reflective_questions": self._generate_reflective_questions(odu),
            "science_connection": self._generate_science_connection(odu)
        }
    
    def _generate_reflective_questions(self, odu: OduInsight) -> List[str]:
        """
        Generate reflective questions based on Odù themes
        """
        base_questions = [
            "What responsibility might you be avoiding in this situation?",
            "Are you reacting emotionally instead of strategically?",
            "Who have you refused to listen to recently?",
            "How can you demonstrate more patience in this challenge?",
            "What character development is this situation calling for?"
        ]
        
        # Customize based on Odù themes
        theme_questions = []
        if odu.category_tags:
            for tag in odu.category_tags:
                if tag.lower() == "patience":
                    theme_questions.append("How might impatience be limiting your growth?")
                elif tag.lower() == "leadership":
                    theme_questions.append("What kind of leader are you being called to become?")
                elif tag.lower() == "wisdom":
                    theme_questions.append("What wisdom are you overlooking in this situation?")
                elif tag.lower() == "courage":
                    theme_questions.append("What fear is preventing you from taking action?")
        
        # Combine and return unique questions
        all_questions = list(set(base_questions + theme_questions))
        random.shuffle(all_questions)
        return all_questions[:5]  # Return 5 questions
    
    def _generate_science_connection(self, odu: OduInsight) -> Dict[str, str]:
        """
        Generate modern scientific insights connected to Odù patterns
        """
        connections = {
            "pattern_recognition": (
                f"The binary pattern {odu.binary_pattern} mirrors how modern computers "
                "process information through binary systems, showing ancient Yoruba understanding "
                "of fundamental information structures."
            ),
            "cognitive_bias": (
                f"This Odù's emphasis on {odu.core_theme.lower()} connects to "
                "modern cognitive psychology's understanding of decision-making patterns "
                "and behavioral biases."
            ),
            "emotional_regulation": (
                f"The ethical focus on character development aligns with "
                "neuroscience research on emotional regulation and the importance of "
                "self-discipline in achieving goals."
            ),
            "systems_thinking": (
                f"The interconnected themes in this Odù reflect modern "
                "systems theory, where understanding relationships between elements "
                "leads to better decision-making."
            )
        }
        
        return connections
    
    def get_user_patterns(self, user_id: str) -> Dict[str, Any]:
        """
        Get user's recurring pattern analysis
        """
        patterns = self.db.query(PatternRecurrence).filter(
            PatternRecurrence.theme_category != None
        ).all()
        
        recurring_themes = []
        learning_suggestions = []
        
        for pattern in patterns:
            if pattern.occurrence_count >= 3:
                recurring_themes.append({
                    "theme": pattern.theme_category,
                    "count": pattern.occurrence_count,
                    "last_occurrence": pattern.last_occurrence.isoformat()
                })
                
                if pattern.learning_suggestion:
                    learning_suggestions.append({
                        "theme": pattern.theme_category,
                        "suggestion": pattern.learning_suggestion
                    })
        
        return {
            "recurring_themes": recurring_themes,
            "learning_suggestions": learning_suggestions,
            "total_sessions": len(patterns)
        }
    
    def complete_session(self, session_id: str, rating: int) -> Dict[str, Any]:
        """
        Mark a guidance session as completed with user rating
        """
        session = self.db.query(UserGuidanceSession).filter(
            UserGuidanceSession.id == session_id
        ).first()
        
        if not session:
            return {"error": "Session not found"}
        
        session.completed_at = datetime.utcnow()
        session.reflection_rating = rating
        self.db.commit()
        
        return {"message": "Session completed successfully"}
    
    def get_all_odu_list(self) -> List[Dict[str, Any]]:
        """
        Get list of all 256 Odù for browsing
        """
        odu_list = self.db.query(OduInsight).order_by(OduInsight.number).all()
        
        return [
            {
                "id": str(odu.id),
                "name_yoruba": odu.name_yoruba,
                "name_english": odu.name_english,
                "number": odu.number,
                "core_theme": odu.core_theme,
                "element": odu.element,
                "direction": odu.direction,
                "color": odu.color,
                "category_tags": odu.category_tags
            }
            for odu in odu_list
        ]
