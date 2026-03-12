"""
Google Authentication Setup for Yoruba Cultural Platform Backend
Add this to your auth router to handle Google OAuth
"""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
import httpx
import jwt
from datetime import datetime, timedelta
import os
from typing import Optional

router = APIRouter()

# Pydantic models
class GoogleAuthRequest(BaseModel):
    code: str
    state: Optional[str] = None
    redirect_uri: str

class GoogleTokenResponse(BaseModel):
    access_token: str
    user: dict
    token_type: str = "bearer"
    expires_in: int

# Google OAuth configuration
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
GOOGLE_TOKEN_URL = "https://oauth2.googleapis.com/token"
GOOGLE_USER_INFO_URL = "https://www.googleapis.com/oauth2/v2/userinfo"
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "your-secret-key")
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_MINUTES = 30

@router.post("/google", response_model=GoogleTokenResponse)
async def google_auth(request: GoogleAuthRequest):
    """
    Handle Google OAuth authentication
    """
    try:
        # Exchange authorization code for access token
        async with httpx.AsyncClient() as client:
            token_response = await client.post(
                GOOGLE_TOKEN_URL,
                data={
                    "client_id": GOOGLE_CLIENT_ID,
                    "client_secret": GOOGLE_CLIENT_SECRET,
                    "code": request.code,
                    "grant_type": "authorization_code",
                    "redirect_uri": request.redirect_uri,
                }
            )
            
            if token_response.status_code != 200:
                raise HTTPException(
                    status_code=400,
                    detail="Failed to exchange authorization code"
                )
            
            token_data = token_response.json()
            access_token = token_data.get("access_token")
            
            if not access_token:
                raise HTTPException(
                    status_code=400,
                    detail="No access token received from Google"
                )

        # Get user information from Google
        async with httpx.AsyncClient() as client:
            user_response = await client.get(
                GOOGLE_USER_INFO_URL,
                headers={"Authorization": f"Bearer {access_token}"}
            )
            
            if user_response.status_code != 200:
                raise HTTPException(
                    status_code=400,
                    detail="Failed to get user information from Google"
                )
            
            user_data = user_response.json()

        # Create or find user in database
        # This is where you would implement your user creation/retrieval logic
        user = await create_or_get_user(user_data)

        # Generate JWT token
        jwt_token = create_jwt_token(user)

        return GoogleTokenResponse(
            access_token=jwt_token,
            user=user,
            expires_in=JWT_EXPIRE_MINUTES * 60
        )

    except httpx.HTTPError as e:
        raise HTTPException(
            status_code=500,
            detail=f"HTTP error occurred: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Authentication error: {str(e)}"
        )

async def create_or_get_user(google_user_data: dict) -> dict:
    """
    Create or retrieve user from database based on Google user data
    This is a placeholder - implement your actual database logic here
    """
    # Extract user information from Google
    google_id = google_user_data.get("id")
    email = google_user_data.get("email")
    name = google_user_data.get("name")
    given_name = google_user_data.get("given_name")
    family_name = google_user_data.get("family_name")
    picture = google_user_data.get("picture")
    
    # TODO: Implement actual database logic
    # 1. Check if user exists by google_id or email
    # 2. If not exists, create new user
    # 3. Update user information if needed
    
    # Placeholder user data
    user = {
        "id": 1,
        "username": email.split("@")[0] if email else "google_user",
        "email": email,
        "name": name,
        "given_name": given_name,
        "family_name": family_name,
        "picture": picture,
        "google_id": google_id,
        "auth_provider": "google",
        "cultural_level": "beginner",
        "created_at": datetime.utcnow().isoformat()
    }
    
    return user

def create_jwt_token(user: dict) -> str:
    """
    Create JWT token for user
    """
    expire = datetime.utcnow() + timedelta(minutes=JWT_EXPIRE_MINUTES)
    payload = {
        "sub": str(user["id"]),
        "email": user["email"],
        "username": user["username"],
        "exp": expire,
        "iat": datetime.utcnow(),
        "auth_provider": "google"
    }
    
    return jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)

# Add these imports to your main auth router:
# from google_auth_setup import router as google_router
# app.include_router(google_router, prefix="/api/auth", tags=["google-auth"])
