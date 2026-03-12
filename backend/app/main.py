from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import culture, orisa, ifa, odu, proverbs, science, diaspora, language
from app.api import proverbs_community
from app.routers import auth, odu_insight
from app.middleware.error_handler import (
    ErrorHandlingMiddleware, 
    RateLimitMiddleware, 
    SecurityHeadersMiddleware
)
import structlog

logger = structlog.get_logger()

app = FastAPI(
    title="Yoruba Cultural Platform API",
    description="Digital Yoruba Knowledge Infrastructure API",
    version="1.0.0"
)

# Add middleware in correct order
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(RateLimitMiddleware, calls=100, period=60)
app.add_middleware(ErrorHandlingMiddleware)

# CORS middleware (last)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["authentication"])
app.include_router(odu_insight.router, prefix="/api/odu-insight", tags=["odu-insight"])
app.include_router(culture.router, prefix="/api/culture", tags=["culture"])
app.include_router(orisa.router, prefix="/api/orisa", tags=["orisa"])
app.include_router(ifa.router, prefix="/api/ifa", tags=["ifa"])
app.include_router(odu.router, prefix="/api/odu", tags=["odu"])
app.include_router(proverbs.router, prefix="/api/proverbs", tags=["proverbs"])
app.include_router(proverbs_community.router, prefix="/api/proverbs", tags=["proverbs-community"])
app.include_router(science.router, prefix="/api/science", tags=["science"])
app.include_router(diaspora.router, prefix="/api/diaspora", tags=["diaspora"])
app.include_router(language.router, prefix="/api/language", tags=["language"])

# Error logging endpoint
@app.post("/api/errors")
async def log_error(error_data: dict):
    """Endpoint for client-side error logging"""
    logger.error("client_error", **error_data)
    return {"status": "logged"}

@app.get("/")
async def root():
    return {"message": "Yoruba Cultural Platform API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
