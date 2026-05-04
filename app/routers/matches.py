from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import matches as matches_service
from app.schemas import MatchCreate

router = APIRouter(prefix="/api/matches", tags=["matches"])


@router.get("/")
async def get_matches(db: Session = Depends(get_db)):
    matches = matches_service.get_matches(db)
    return [{
        "id": m.id,
        "team_a_name": m.team_a_name,
        "team_b_name": m.team_b_name,
        "date": m.date,
        "time": m.time,
        "venue": m.venue,
        "match_format": m.match_format,
        "first_serve": m.first_serve,
        "status": m.status
    } for m in matches]


@router.post("/")
async def create_match(match: MatchCreate, db: Session = Depends(get_db)):
    match_data = match.dict()
    new_match = matches_service.create_match(db, match_data)
    return {"id": new_match.id, "message": "Match created"}


@router.get("/{match_id}")
async def get_match(match_id: int, db: Session = Depends(get_db)):
    match = matches_service.get_match(db, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    return {
        "id": match.id,
        "team_a_name": match.team_a_name,
        "team_b_name": match.team_b_name,
        "date": match.date,
        "time": match.time,
        "venue": match.venue,
        "match_format": match.match_format,
        "first_serve": match.first_serve,
        "status": match.status
    }


@router.put("/{match_id}/complete")
async def complete_match(match_id: int, db: Session = Depends(get_db)):
    match = matches_service.get_match(db, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    match.status = "completed"
    db.commit()
    return {"message": "Match completed"}