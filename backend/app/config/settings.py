"""
Application Settings and Configuration
"""
from pydantic_settings import BaseSettings
from typing import List, Optional
import os


class Settings(BaseSettings):
    """Application settings"""
    
    # Database Configuration
    database_url: str = "postgresql://user:password@localhost/yoruba_cultural_db"
    database_host: str = "localhost"
    database_port: int = 5432
    database_name: str = "yoruba_cultural_db"
    database_user: str = "user"
    database_password: str = "password"
    
    # Application Security
    secret_key: str = "your-secret-key-here"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    
    # CORS Configuration
    allowed_origins: List[str] = ["http://localhost:3000"]
    
    # AI Engine Configuration
    vector_db_path: str = "./ai-engine/data/vector_store"
    knowledge_graph_path: str = "./ai-engine/data/knowledge_graph"
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    # File Upload Configuration
    max_file_size: int = 10485760  # 10MB
    upload_dir: str = "./uploads"
    allowed_extensions: List[str] = [".txt", ".md", ".json", ".csv", ".wav", ".mp3", ".png", ".jpg", ".jpeg"]
    
    # Redis Configuration
    redis_url: str = "redis://localhost:6379/0"
    redis_password: Optional[str] = None
    
    # Email Configuration
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: Optional[str] = None
    smtp_password: Optional[str] = None
    smtp_tls: bool = True
    
    # Environment
    environment: str = "development"
    debug: bool = True
    log_level: str = "INFO"
    
    # API Configuration
    api_v1_str: str = "/api/v1"
    api_docs_url: str = "/docs"
    api_redoc_url: str = "/redoc"
    
    # Rate Limiting
    rate_limit_requests: int = 100
    rate_limit_window: int = 60
    
    # Security
    bcrypt_rounds: int = 12
    session_secret: str = "your-session-secret-here"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()


def get_database_url() -> str:
    """Get database URL from settings"""
    return settings.database_url


def get_allowed_origins() -> List[str]:
    """Get allowed CORS origins"""
    return settings.allowed_origins


def is_development() -> bool:
    """Check if running in development mode"""
    return settings.environment.lower() == "development"


def is_production() -> bool:
    """Check if running in production mode"""
    return settings.environment.lower() == "production"


def get_upload_path(filename: str) -> str:
    """Get full upload path for a file"""
    return os.path.join(settings.upload_dir, filename)


def is_allowed_file(filename: str) -> bool:
    """Check if file extension is allowed"""
    return any(filename.lower().endswith(ext) for ext in settings.allowed_extensions)


def get_ai_config() -> dict:
    """Get AI engine configuration"""
    return {
        "vector_db_path": settings.vector_db_path,
        "knowledge_graph_path": settings.knowledge_graph_path,
        "embedding_model": settings.embedding_model
    }
