from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.models.odu import Odu, Verse
from app.schemas.odu import OduCreate, OduResponse, VerseResponse
from app.database import get_db

router = APIRouter()

@router.get("/", response_model=List[OduResponse])
async def get_all_odus(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    odu = db.query(Odu).offset(skip).limit(limit).all()
    return odu

@router.get("/{odu_id}", response_model=OduResponse)
async def get_odu(odu_id: int, db: Session = Depends(get_db)):
    odu = db.query(Odu).filter(Odu.id == odu_id).first()
    if not odu:
        raise HTTPException(status_code=404, detail="Odu not found")
    return odu

@router.get("/{odu_id}/verses", response_model=List[VerseResponse])
async def get_odu_verses(odu_id: int, db: Session = Depends(get_db)):
    verses = db.query(Verse).filter(Verse.odu_id == odu_id).all()
    return verses

@router.post("/", response_model=OduResponse)
async def create_odu(odu: OduCreate, db: Session = Depends(get_db)):
    db_odu = Odu(**odu.dict())
    db.add(db_odu)
    db.commit()
    db.refresh(db_odu)
    return db_odu
