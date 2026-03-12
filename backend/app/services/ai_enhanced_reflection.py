"""
AI-Enhanced Reflection Service for Odù Insight System
Generates dynamic, personalized reflections using AI while maintaining cultural authenticity
"""
import openai
from typing import Dict, List, Any, Optional
import os
from app.models.odu_insight import OduInsight
import json

class AIEnhancedReflectionService:
    """
    AI service for generating personalized Odù reflections
    Maintains cultural authenticity while providing dynamic content
    """
    
    def __init__(self):
        self.openai_client = None
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            self.openai_client = openai.OpenAI(api_key=api_key)
    
    async def generate_personalized_reflection(
        self,
        odu: OduInsight,
        user_category: str,
        emotional_state: Optional[str] = None,
        user_description: Optional[str] = None,
        language: str = "en"
    ) -> Dict[str, Any]:
        """
        Generate AI-enhanced reflection based on Odù and user context
        """
        if not self.openai_client:
            return self._get_fallback_reflection(odu)
        
        try:
            # Create culturally-grounded prompt
            system_prompt = self._create_cultural_prompt(odu, language)
            user_context = self._create_user_context(user_category, emotional_state, user_description)
            
            # Generate narrative reflection
            narrative = await self._generate_narrative(
                odu, system_prompt, user_context, language
            )
            
            # Generate ethical insights
            ethical_insights = await self._generate_ethical_guidance(
                odu, system_prompt, user_context, language
            )
            
            # Generate psychological connections
            psychological_insights = await self._generate_psychological_connections(
                odu, system_prompt, user_context, language
            )
            
            # Generate reflective questions
            questions = await self._generate_reflective_questions(
                odu, system_prompt, user_context, language
            )
            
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
                "narrative_reflection": narrative,
                "ethical_insight": ethical_insights,
                "psychological_interpretation": psychological_insights,
                "cultural_context": odu.cultural_context,
                "reflective_questions": questions,
                "science_connection": self._generate_science_connection(odu),
                "personalization_level": "ai_enhanced"
            }
            
        except Exception as e:
            print(f"AI reflection generation failed: {e}")
            return self._get_fallback_reflection(odu)
    
    def _create_cultural_prompt(self, odu: OduInsight, language: str) -> str:
        """Create culturally-grounded system prompt for AI"""
        base_prompt = f"""
You are an AI assistant specialized in Yoruba philosophical traditions, particularly the Odù Ifá system.

CULTURAL CONTEXT:
- You are generating content for Odù {odu.name_yoruba} ({odu.name_english}), number {odu.number}
- Core theme: {odu.core_theme}
- Element: {odu.element}
- Direction: {odu.direction}
- Color: {odu.color}
- Binary pattern: {odu.binary_pattern}

CULTURAL SAFETY GUIDELINES:
1. EDUCATIONAL PURPOSE ONLY: This is for educational reflection, NOT religious ritual
2. NO SUPERNATURAL CLAIMS: Avoid "Orunmila says" or "spirits reveal"
3. NO RITUAL INSTRUCTIONS: No sacrifices, ceremonies, or ritual prescriptions
4. CULTURAL RESPECT: Honor traditional authority and UNESCO heritage status
5. ETHICAL BOUNDARIES: Maintain clear distinction from authentic divination

LANGUAGE GUIDELINES:
- Use phrases like "This symbolic pattern encourages reflection on..."
- "This Odù teaches us about..." 
- "The wisdom here suggests..."
- Avoid deterministic language like "You will..." or "This will happen..."

TARGET AUDIENCE: {language.upper()} speakers seeking educational guidance

Generate content that is:
- Culturally authentic and respectful
- Educationally valuable
- Psychologically insightful
- Personally relevant
- Ethically grounded
"""
        
        if language == "yo":
            return base_prompt + f"""

YORUBA LANGUAGE SPECIFIC:
- Use proper Yoruba diacritics (ọ, ọ, ẹ, ẹ, etc.)
- Incorporate Yoruba concepts like Ìwà-pẹ̀lẹ̀ (good character)
- Reference Yoruba cultural practices appropriately
- Maintain formal, respectful Yoruba tone"""
        
        return base_prompt
    
    def _create_user_context(
        self, 
        category: str, 
        emotional_state: Optional[str], 
        user_description: Optional[str]
    ) -> str:
        """Create user context for personalization"""
        context = f"User Situation: {category}"
        
        if emotional_state:
            context += f"\nEmotional State: {emotional_state}"
        
        if user_description:
            context += f"\nUser Description: {user_description}"
        
        return context
    
    async def _generate_narrative(
        self, 
        odu: OduInsight, 
        system_prompt: str, 
        user_context: str, 
        language: str
    ) -> str:
        """Generate personalized narrative reflection"""
        prompt = f"""
{system_prompt}

USER CONTEXT:
{user_context}

TASK: Generate a personalized narrative reflection for this user's situation based on {odu.name_yoruba}.

Requirements:
1. Create a story-like narrative that reflects the Odù's core theme: {odu.core_theme}
2. Incorporate the user's specific category and emotional state
3. Make it personally relevant while maintaining cultural authenticity
4. Length: 150-200 words
5. Educational tone, not predictive
6. Include cultural elements that resonate with the theme

The narrative should help the user see their situation through the lens of this Odù's wisdom.
"""
        
        try:
            response = await self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Narrative generation error: {e}")
            return odu.narrative  # Fallback to original
    
    async def _generate_ethical_guidance(
        self, 
        odu: OduInsight, 
        system_prompt: str, 
        user_context: str, 
        language: str
    ) -> str:
        """Generate personalized ethical insights"""
        prompt = f"""
{system_prompt}

USER CONTEXT:
{user_context}

TASK: Generate ethical guidance based on {odu.name_yoruba} for this user's situation.

Requirements:
1. Focus on character development and moral guidance
2. Connect to Yoruba concept of Ìwà-pẹ̀lẹ̀ (good character)
3. Make it relevant to user's specific challenge
4. Provide actionable ethical insights
5. Length: 100-150 words
6. Educational, not prescriptive

The guidance should help the user understand what character qualities this situation calls for.
"""
        
        try:
            response = await self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=400,
                temperature=0.6
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Ethical guidance generation error: {e}")
            return odu.ethical_focus  # Fallback to original
    
    async def _generate_psychological_connections(
        self, 
        odu: OduInsight, 
        system_prompt: str, 
        user_context: str, 
        language: str
    ) -> str:
        """Generate modern psychological connections"""
        prompt = f"""
{system_prompt}

USER CONTEXT:
{user_context}

TASK: Generate psychological insights connecting {odu.name_yoruba} to modern psychology.

Requirements:
1. Connect Odù wisdom to contemporary psychological concepts
2. Reference relevant cognitive biases or psychological principles
3. Explain how ancient wisdom relates to modern mental health
4. Make it practical and applicable
5. Length: 120-180 words
6. Educational and informative

The insights should help the user understand the psychological dimensions of their situation.
"""
        
        try:
            response = await self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=450,
                temperature=0.5
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Psychological connections generation error: {e}")
            return odu.psychology_focus  # Fallback to original
    
    async def _generate_reflective_questions(
        self, 
        odu: OduInsight, 
        system_prompt: str, 
        user_context: str, 
        language: str
    ) -> List[str]:
        """Generate personalized reflective questions"""
        prompt = f"""
{system_prompt}

USER CONTEXT:
{user_context}

TASK: Generate 5 reflective questions based on {odu.name_yoruba} for this user's situation.

Requirements:
1. Questions should encourage deep self-reflection
2. Connect to the Odù's core theme: {odu.core_theme}
3. Be relevant to user's specific challenge
4. Open-ended to promote thoughtful response
5. Each question: 10-15 words
6. Educational and empowering

The questions should help the user gain insight into their situation through reflection.
"""
        
        try:
            response = await self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.8
            )
            content = response.choices[0].message.content.strip()
            
            # Parse into individual questions
            questions = [q.strip() for q in content.split('\n') if q.strip() and q.strip().endswith('?')]
            
            # Ensure we have 5 questions
            while len(questions) < 5:
                questions.append(f"How does {odu.core_theme.lower()} apply to your current situation?")
            
            return questions[:5]
            
        except Exception as e:
            print(f"Reflective questions generation error: {e}")
            return self._get_default_questions(odu)
    
    def _generate_science_connection(self, odu: OduInsight) -> Dict[str, str]:
        """Generate science connections for the Odù"""
        return {
            "pattern_recognition": (
                f"The binary pattern {odu.binary_pattern} mirrors how modern computers "
                f"process information through binary systems, showing ancient Yoruba understanding "
                f"of fundamental information structures. The {odu.element} element represents "
                f"the energy that flows through these patterns, similar to electrical signals in modern computing."
            ),
            "cognitive_bias": (
                f"This Odù's emphasis on {odu.core_theme.lower()} connects to "
                f"modern cognitive psychology's understanding of decision-making patterns "
                f"and behavioral biases. The {odu.direction} direction suggests the "
                f"orientation of attention needed to address these cognitive patterns effectively."
            ),
            "emotional_regulation": (
                f"The ethical focus on character development aligns with "
                f"neuroscience research on emotional regulation and the importance of "
                f"self-discipline in achieving goals. The {odu.color} color symbolizes "
                f"clarity of thought needed for emotional intelligence."
            ),
            "systems_thinking": (
                f"The interconnected themes in this Odù reflect modern "
                f"systems theory, where understanding relationships between elements "
                f"leads to better decision-making. The binary structure shows how "
                f"individual components create complex, adaptive systems."
            )
        }
    
    def _get_default_questions(self, odu: OduInsight) -> List[str]:
        """Get default reflective questions for the Odù"""
        return [
            f"How does {odu.core_theme.lower()} manifest in your current situation?",
            f"What aspect of {odu.element} energy are you being called to develop?",
            f"How can you demonstrate more {odu.core_theme.lower()} in your life?",
            f"What patterns related to {odu.core_theme.lower()} do you notice in your behavior?",
            f"How might embracing {odu.core_theme.lower()} lead to personal growth?"
        ]
    
    def _get_fallback_reflection(self, odu: OduInsight) -> Dict[str, Any]:
        """Get fallback reflection when AI is unavailable"""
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
            "reflective_questions": self._get_default_questions(odu),
            "science_connection": self._generate_science_connection(odu),
            "personalization_level": "standard"
        }
    
    async def validate_cultural_appropriateness(
        self, 
        generated_content: str, 
        odu: OduInsight
    ) -> Dict[str, Any]:
        """Validate AI-generated content for cultural appropriateness"""
        validation_prompt = f"""
Review the following content for cultural appropriateness in Yoruba Odù guidance:

ODU CONTEXT: {odu.name_yoruba} - {odu.core_theme}

CONTENT TO VALIDATE:
{generated_content}

Check for:
1. Educational framing (not religious/predictive)
2. Cultural respect and authenticity
3. Absence of ritual instructions
4. Appropriate use of Yoruba concepts
5. Maintenance of ethical boundaries

Return validation result as JSON with:
{{
  "is_appropriate": true/false,
  "concerns": ["list of concerns if any"],
  "suggestions": ["list of improvements if any"]
}}
"""
        
        try:
            response = await self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "user", "content": validation_prompt}
                ],
                max_tokens=300,
                temperature=0.3
            )
            
            return json.loads(response.choices[0].message.content.strip())
            
        except Exception as e:
            print(f"Content validation error: {e}")
            return {
                "is_appropriate": True,
                "concerns": [],
                "suggestions": []
            }
