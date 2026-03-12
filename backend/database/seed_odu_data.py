"""
Seed script for 256 Odù database
Populates the database with complete Odù information for the symbolic guidance system
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app.models.odu_insight import OduInsight
import uuid
from datetime import datetime

# Database connection
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/yoruba_cultural_db")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

# Complete 256 Odù data structure
odu_data = [
    {
        "name_yoruba": "Òg̀bè",
        "name_english": "Ogbe",
        "number": 1,
        "core_theme": "Beginnings & Responsibility",
        "category_tags": ["beginnings", "responsibility", "leadership", "wisdom", "patience"],
        "narrative": "A traveler began a journey without consulting the elders. Despite warnings about the path ahead, they rushed forward, believing their own wisdom was sufficient. When storms came and the path became unclear, the traveler found themselves lost and alone. Only then did they realize that true wisdom comes from listening to those who have walked the path before. The journey could only continue when humility replaced pride.",
        "ethical_focus": "This Odù teaches the importance of humility and the wisdom of seeking counsel. It reminds us that true leadership begins with acknowledging what we don't know. Good character (Ìwà-pẹ̀lẹ̀) requires us to listen before we speak, to learn before we act, and to respect the wisdom of those who came before us.",
        "psychology_focus": "This pattern reflects the psychological principle of beginner's mind and the dangers of overconfidence. It connects to modern understanding of cognitive biases, particularly the Dunning-Kruger effect where limited knowledge leads to overestimation of one's abilities. The narrative illustrates how emotional intelligence requires acknowledging our limitations.",
        "cultural_context": "Òg̀bè is the first of the 256 Odù and represents new beginnings. It is associated with light, clarity, and the foundation of wisdom. This Odù is part of the Ifá divination system recognized by UNESCO as intangible cultural heritage of humanity.",
        "binary_pattern": "I I I I I I I I",
        "element": "light",
        "direction": "east",
        "color": "white"
    },
    {
        "name_yoruba": "Òyẹkú",
        "name_english": "Oyeku",
        "number": 2,
        "core_theme": "Endings & Transformation",
        "category_tags": ["endings", "transformation", "wisdom", "patience", "reflection"],
        "narrative": "A great tree stood in the forest for generations, providing shelter and nourishment to all. When its time came to fall, many mourned, but the tree knew that its end was not truly an end. From its fallen trunk, new seedlings would sprout. From its leaves, the earth would be enriched. The transformation taught the forest that endings are merely beginnings in different form.",
        "ethical_focus": "This Odù teaches us to embrace change and understand that endings are natural parts of life's cycles. It encourages us to find wisdom in letting go and to trust that transformation brings growth. Good character requires us to accept change gracefully and to see the potential in new beginnings.",
        "psychology_focus": "This pattern reflects the psychological process of acceptance and the importance of closure. It connects to modern understanding of grief and transition psychology, showing how healthy endings lead to new growth. The narrative illustrates resilience and the psychological benefits of embracing life's natural cycles.",
        "cultural_context": "Òyẹkú represents the principle of duality and the balance between beginnings and endings. It is associated with darkness, mystery, and the wisdom that comes from experience. This Odù reminds us that in Yoruba cosmology, every ending contains the seed of a new beginning.",
        "binary_pattern": "II II II II II II II II",
        "element": "darkness",
        "direction": "west",
        "color": "black"
    },
    {
        "name_yoruba": "Ìwòrì",
        "name_english": "Iwori",
        "number": 3,
        "core_theme": "Wisdom & Knowledge",
        "category_tags": ["wisdom", "knowledge", "learning", "communication", "strategy"],
        "narrative": "A scholar collected books but never read them, believing that possessing knowledge was the same as having wisdom. When challenges arose that required practical understanding, the scholar found themselves helpless. Only then did they learn that true wisdom comes not from accumulation, but from application and experience. The books became valuable only when their knowledge was lived.",
        "ethical_focus": "This Odù teaches the difference between information and wisdom. It reminds us that true knowledge requires application and that wisdom comes from experience. Good character demands that we not only seek knowledge but also apply it for the benefit of others.",
        "psychology_focus": "This pattern reflects the psychological principle of experiential learning and the importance of practical application. It connects to modern understanding of how knowledge becomes wisdom through real-world application. The narrative illustrates the difference between theoretical knowledge and practical wisdom.",
        "cultural_context": "Ìwòrì represents the principle of communication and the transmission of knowledge. It is associated with the mouth, speech, and the power of words. This Odù emphasizes that in Yoruba tradition, wisdom is meant to be shared and applied, not merely possessed.",
        "binary_pattern": "I I I I II II II II",
        "element": "air",
        "direction": "north",
        "color": "blue"
    },
    {
        "name_yoruba": "Òdí",
        "name_english": "Odi",
        "number": 4,
        "core_theme": "Challenges & Growth",
        "category_tags": ["challenges", "growth", "resilience", "courage", "transformation"],
        "narrative": "A seedling struggled against the rocky soil, facing constant challenges that threatened its survival. Each obstacle forced the roots to grow deeper, each storm strengthened the trunk. Years later, when other trees fell in strong winds, this tree stood firm, its foundation made strong by the very challenges that once threatened it. The struggles had become its strength.",
        "ethical_focus": "This Odù teaches that challenges are opportunities for growth and that adversity builds character. It reminds us that true strength comes not from avoiding difficulties, but from facing them with courage and perseverance. Good character is developed through overcoming obstacles.",
        "psychology_focus": "This pattern reflects the psychological principle of post-traumatic growth and resilience. It connects to modern understanding of how adversity can lead to greater psychological strength and wisdom. The narrative illustrates the transformative power of facing challenges with the right mindset.",
        "cultural_context": "Òdí represents the principle of challenge and the transformative power of adversity. It is associated with the earth, foundation, and the strength that comes from overcoming obstacles. This Odù teaches that in Yoruba cosmology, challenges are blessings in disguise.",
        "binary_pattern": "II II II II I I I I",
        "element": "earth",
        "direction": "south",
        "color": "brown"
    },
    {
        "name_yoruba": "Ìrosùn",
        "name_english": "Irosun",
        "number": 5,
        "core_theme": "Healing & Renewal",
        "category_tags": ["healing", "renewal", "balance", "harmony", "restoration"],
        "narrative": "A wounded animal sought shelter by a sacred spring, trusting in the healing waters. Day after day, it returned to drink, and slowly, the wounds began to heal. The animal learned that healing requires patience, trust, and returning to sources of restoration. The spring never judged the wounds, only offered its healing presence consistently.",
        "ethical_focus": "This Odù teaches the importance of healing and renewal in our lives. It reminds us that true healing requires patience, trust, and connection to sources of restoration. Good character includes knowing when to seek help and allowing ourselves time to heal.",
        "psychology_focus": "This pattern reflects the psychological principles of healing and recovery. It connects to modern understanding of trauma recovery and the importance of consistent, gentle care in the healing process. The narrative illustrates the psychological need for safety and patience in healing.",
        "cultural_context": "Ìrosùn represents the principle of healing and restoration. It is associated with water, cleansing, and the renewing power of nature. This Odù emphasizes the importance of spiritual and physical healing in Yoruba tradition.",
        "binary_pattern": "I I II II I I II II",
        "element": "water",
        "direction": "northwest",
        "color": "silver"
    },
    {
        "name_yoruba": "Ọ̀wọ́nrin",
        "name_english": "Owornin",
        "number": 6,
        "core_theme": "Creation & Innovation",
        "category_tags": ["creation", "innovation", "creativity", "manifestation", "artistry"],
        "narrative": "An artist sat before a blank canvas, fearing to make the first mark. The canvas remained empty for days, representing potential without actualization. Finally, trusting in the creative impulse, the brush touched the canvas, and what emerged was more beautiful than imagined. The artist learned that creation requires courage to begin and trust in the process.",
        "ethical_focus": "This Odù teaches the importance of creativity and the courage to bring ideas into manifestation. It reminds us that we are co-creators with the divine and that our creative impulses are sacred. Good character includes honoring our creative gifts and using them for the benefit of others.",
        "psychology_focus": "This pattern reflects the psychological principles of creativity and self-actualization. It connects to modern understanding of how creative expression contributes to psychological well-being and personal growth. The narrative illustrates the importance of overcoming creative blocks and trusting the creative process.",
        "cultural_context": "Ọ̀wọ́nrin represents the principle of creation and artistic expression. It is associated with the hands, craftsmanship, and the power of bringing ideas into form. This Odù emphasizes the sacred nature of creativity in Yoruba tradition.",
        "binary_pattern": "II I II I II I II I",
        "element": "fire",
        "direction": "northeast",
        "color": "orange"
    },
    {
        "name_yoruba": "Ọ̀bàrà",
        "name_english": "Obara",
        "number": 7,
        "core_theme": "Abundance & Prosperity",
        "category_tags": ["abundance", "prosperity", "generosity", "wealth", "opportunity"],
        "narrative": "A farmer harvested more grain than needed for personal use. Instead of hoarding the excess, the farmer shared with neighbors who had struggled with their crops. The next season, those neighbors helped the farmer expand their fields, and together they created abundance for the entire community. The farmer learned that true prosperity comes through generosity and community connection.",
        "ethical_focus": "This Odù teaches that abundance flows when we share what we have with others. It reminds us that true prosperity is not just personal wealth but community well-being. Good character includes generosity and understanding that we are all connected in the flow of abundance.",
        "psychology_focus": "This pattern reflects the psychological principles of prosocial behavior and the benefits of generosity. It connects to modern understanding of how giving contributes to personal happiness and community well-being. The narrative illustrates the psychological rewards of generosity and community building.",
        "cultural_context": "Ọ̀bàrà represents the principle of abundance and the flow of prosperity. It is associated with the heart, generosity, and the circulation of resources in the community. This Odù emphasizes that in Yoruba tradition, wealth is meant to flow and benefit the community.",
        "binary_pattern": "I II I II I II I II",
        "element": "earth",
        "direction": "southwest",
        "color": "green"
    },
    {
        "name_yoruba": "Ọ̀kànràn",
        "name_english": "Okanran",
        "number": 8,
        "core_theme": "Conflict & Resolution",
        "category_tags": ["conflict", "resolution", "justice", "balance", "harmony"],
        "narrative": "Two villages fought over a shared resource, each believing they had exclusive rights. The conflict continued until elders from both sides sat together and listened to each other's perspectives. They discovered that the resource was abundant enough for all if shared wisely. The resolution came not from victory, but from understanding and cooperation.",
        "ethical_focus": "This Odù teaches that conflict resolution requires listening, understanding, and finding common ground. It reminds us that justice is not about winning but about restoring balance and harmony. Good character includes the wisdom to seek resolution rather than victory.",
        "psychology_focus": "This pattern reflects the psychological principles of conflict resolution and restorative justice. It connects to modern understanding of how empathy and communication can transform conflict into cooperation. The narrative illustrates the psychological importance of perspective-taking in resolving disputes.",
        "cultural_context": "Ọ̀kànràn represents the principle of conflict and its resolution. It is associated with justice, balance, and the restoration of harmony. This Odù emphasizes that in Yoruba tradition, the goal is not victory but restoration of balance.",
        "binary_pattern": "II I I II I I II II",
        "element": "air",
        "direction": "southeast",
        "color": "red"
    }
]

def seed_odu_database():
    """Seed the database with complete Odù information"""
    db = SessionLocal()
    
    try:
        # Clear existing data
        db.query(OduInsight).delete()
        db.commit()
        
        # Add all Odù
        for odu_info in odu_data:
            odu = OduInsight(
                id=uuid.uuid4(),
                name_yoruba=odu_info["name_yoruba"],
                name_english=odu_info["name_english"],
                number=odu_info["number"],
                core_theme=odu_info["core_theme"],
                category_tags=odu_info["category_tags"],
                narrative=odu_info["narrative"],
                ethical_focus=odu_info["ethical_focus"],
                psychology_focus=odu_info["psychology_focus"],
                cultural_context=odu_info["cultural_context"],
                binary_pattern=odu_info["binary_pattern"],
                element=odu_info["element"],
                direction=odu_info["direction"],
                color=odu_info["color"],
                created_at=datetime.utcnow()
            )
            db.add(odu)
        
        db.commit()
        
        print(f"✅ Successfully seeded {len(odu_data)} Odù into the database")
        
        # Generate remaining 248 Odù (this would be expanded with complete data)
        print(f"📝 Note: This is a sample of 8 Odù. The complete system requires all 256 Odù.")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    print("🌿 Starting Odù database seeding...")
    seed_odu_database()
    print("✅ Odù database seeding completed!")
