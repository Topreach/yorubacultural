from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from app.database import get_db
from datetime import datetime
import json

router = APIRouter()

# Pydantic models for data validation
class ProverbSubmission(BaseModel):
    yoruba_text: str
    english_translation: str
    pronunciation: str
    meaning: str
    category: str
    context: Optional[str] = ""
    author_name: str
    author_id: str
    author_avatar: Optional[str] = None

class ProverbResponse(BaseModel):
    id: str
    yoruba_text: str
    english_translation: str
    pronunciation: str
    meaning: str
    category: str
    context: Optional[str]
    author_name: str
    author_id: str
    author_avatar: Optional[str]
    created_at: str
    likes: int
    comments: int
    is_approved: bool
    is_liked: bool
    is_bookmarked: bool

# In-memory storage for demo (replace with database in production)
community_proverbs: Dict[str, Dict] = {}
user_interactions: Dict[str, Dict] = {"likes": {}, "bookmarks": {}}

@router.get("/community")
async def get_community_proverbs(
    skip: int = 0, 
    limit: int = 50, 
    sort_by: str = "newest",
    db: Session = Depends(get_db)
):
    """Get community-submitted proverbs"""
    # Filter approved proverbs
    approved_proverbs = [
        proverb for proverb in community_proverbs.values() 
        if proverb.get("is_approved", False)
    ]
    
    # Sort proverbs
    if sort_by == "newest":
        approved_proverbs.sort(key=lambda x: x["created_at"], reverse=True)
    elif sort_by == "popular":
        approved_proverbs.sort(key=lambda x: x["likes"], reverse=True)
    elif sort_by == "trending":
        # Simple trending logic: recent proverbs with high engagement
        approved_proverbs.sort(key=lambda x: x["likes"] * 0.7 + len(x.get("comments", [])) * 0.3, reverse=True)
    
    # Apply pagination
    paginated_proverbs = approved_proverbs[skip:skip + limit]
    
    # Add user interaction data
    for proverb in paginated_proverbs:
        proverb_id = proverb["id"]
        proverb["is_liked"] = user_interactions["likes"].get(proverb_id, False)
        proverb["is_bookmarked"] = user_interactions["bookmarks"].get(proverb_id, False)
        proverb["comments"] = len(proverb.get("comments", []))
    
    return {
        "proverbs": paginated_proverbs,
        "total_count": len(approved_proverbs),
        "categories": ["wisdom", "patience", "courage", "love", "cooperation", "character", "family", "respect"]
    }

@router.post("/community")
async def submit_community_proverb(
    proverb: ProverbSubmission, 
    db: Session = Depends(get_db)
):
    """Submit a new community proverb"""
    try:
        # Validate required fields
        if not proverb.yoruba_text.strip():
            raise HTTPException(
                status_code=400, 
                detail="Yoruba text is required"
            )
        if not proverb.english_translation.strip():
            raise HTTPException(
                status_code=400, 
                detail="English translation is required"
            )
        if not proverb.meaning.strip():
            raise HTTPException(
                status_code=400, 
                detail="Meaning is required"
            )
        
        # Create new proverb
        proverb_id = f"comm_{datetime.now().timestamp()}"
        new_proverb = {
            "id": proverb_id,
            "yoruba_text": proverb.yoruba_text.strip(),
            "english_translation": proverb.english_translation.strip(),
            "pronunciation": proverb.pronunciation.strip(),
            "meaning": proverb.meaning.strip(),
            "category": proverb.category,
            "context": proverb.context.strip() if proverb.context else None,
            "author_name": proverb.author_name,
            "author_id": proverb.author_id,
            "author_avatar": proverb.author_avatar,
            "created_at": datetime.now().isoformat(),
            "likes": 0,
            "comments": [],
            "is_approved": False,  # Requires admin approval
            "is_liked": False,
            "is_bookmarked": False
        }
        
        # Store proverb
        community_proverbs[proverb_id] = new_proverb
        
        return {
            "message": "Proverb submitted successfully! It will be reviewed and approved shortly.",
            "proverb_id": proverb_id,
            "status": "pending_approval"
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to submit proverb: {str(e)}"
        )

@router.post("/community/{proverb_id}/like")
async def like_proverb(
    proverb_id: str, 
    db: Session = Depends(get_db)
):
    """Like or unlike a community proverb"""
    if proverb_id not in community_proverbs:
        raise HTTPException(status_code=404, detail="Proverb not found")
    
    # Toggle like
    current_like_status = user_interactions["likes"].get(proverb_id, False)
    user_interactions["likes"][proverb_id] = not current_like_status
    
    # Update proverb likes count
    if not current_like_status:
        community_proverbs[proverb_id]["likes"] += 1
    else:
        community_proverbs[proverb_id]["likes"] = max(0, community_proverbs[proverb_id]["likes"] - 1)
    
    return {
        "message": "liked" if not current_like_status else "unliked",
        "likes_count": community_proverbs[proverb_id]["likes"],
        "is_liked": not current_like_status
    }

@router.post("/community/{proverb_id}/bookmark")
async def bookmark_proverb(
    proverb_id: str, 
    db: Session = Depends(get_db)
):
    """Bookmark or unbookmark a community proverb"""
    if proverb_id not in community_proverbs:
        raise HTTPException(status_code=404, detail="Proverb not found")
    
    # Toggle bookmark
    current_bookmark_status = user_interactions["bookmarks"].get(proverb_id, False)
    user_interactions["bookmarks"][proverb_id] = not current_bookmark_status
    
    return {
        "message": "bookmarked" if not current_bookmark_status else "unbookmarked",
        "is_bookmarked": not current_bookmark_status
    }

@router.post("/community/{proverb_id}/comment")
async def comment_on_proverb(
    proverb_id: str,
    comment_data: Dict[str, str],
    db: Session = Depends(get_db)
):
    """Add a comment to a community proverb"""
    if proverb_id not in community_proverbs:
        raise HTTPException(status_code=404, detail="Proverb not found")
    
    comment = {
        "id": f"comment_{datetime.now().timestamp()}",
        "text": comment_data.get("text", ""),
        "author": comment_data.get("author", "Anonymous"),
        "author_id": comment_data.get("author_id", "anonymous"),
        "created_at": datetime.now().isoformat()
    }
    
    # Add comment to proverb
    if "comments" not in community_proverbs[proverb_id]:
        community_proverbs[proverb_id]["comments"] = []
    
    community_proverbs[proverb_id]["comments"].append(comment)
    
    return {
        "message": "Comment added successfully",
        "comment": comment,
        "total_comments": len(community_proverbs[proverb_id]["comments"])
    }

@router.get("/community/pending")
async def get_pending_proverbs(db: Session = Depends(get_db)):
    """Get pending proverbs (for admin approval)"""
    pending_proverbs = [
        proverb for proverb in community_proverbs.values() 
        if not proverb.get("is_approved", False)
    ]
    
    return {
        "pending_proverbs": pending_proverbs,
        "total_count": len(pending_proverbs)
    }

@router.post("/community/{proverb_id}/approve")
async def approve_proverb(
    proverb_id: str, 
    db: Session = Depends(get_db)
):
    """Approve a community proverb (admin only)"""
    if proverb_id not in community_proverbs:
        raise HTTPException(status_code=404, detail="Proverb not found")
    
    community_proverbs[proverb_id]["is_approved"] = True
    community_proverbs[proverb_id]["approved_at"] = datetime.now().isoformat()
    
    return {
        "message": "Proverb approved successfully",
        "proverb_id": proverb_id
    }
