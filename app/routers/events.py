from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import events as events_service
from app.services import matches as matches_service
from app.schemas import EventSave, MatchStateSave
from app import models

router = APIRouter(prefix="/api", tags=["events"])


@router.post("/events")
async def save_event(event: EventSave, db: Session = Depends(get_db)):
    new_event = models.Event(
        match_id=event.match_id,
        player_id=event.player_id,
        action=event.action,
        result=event.result,
        quality=event.quality,
        zone=event.zone
    )
    db.add(new_event)
    db.commit()
    return {"message": "Event saved"}


@router.get("/lineup/{match_id}")
async def get_lineup(match_id: int, db: Session = Depends(get_db)):
    match = matches_service.get_match(db, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    return {"lineup": match.lineup or {}}


@router.post("/lineup")
async def save_lineup(data: dict, db: Session = Depends(get_db)):
    match_id = data.get("match_id")
    lineup = data.get("lineup")
    if not match_id or not lineup:
        raise HTTPException(status_code=400, detail="Missing match_id or lineup")
    match = events_service.save_lineup(db, match_id, lineup)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    return {"message": "Lineup saved"}


@router.post("/match-state")
async def save_match_state(state: MatchStateSave, db: Session = Depends(get_db)):
    events_service.save_match_state(db, state.match_id, {
        "current_set": state.current_set,
        "sets_won_a": state.sets_won_a,
        "sets_won_b": state.sets_won_b,
        "current_score_a": state.current_score_a,
        "current_score_b": state.current_score_b,
        "serving_team": state.serving_team,
        "timeouts_a": state.timeouts_a,
        "timeouts_b": state.timeouts_b
    })

    for player_id, stats in state.player_stats.items():
        events_service.save_player_stats(db, state.match_id, int(player_id), stats)

    return {"message": "Match state saved"}


@router.get("/match-state/{match_id}")
async def get_match_state(match_id: int, db: Session = Depends(get_db)):
    match = matches_service.get_match(db, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")

    player_stats = events_service.get_player_stats(db, match_id)

    return {
        "current_set": match.current_set,
        "sets_won_a": match.sets_won_a,
        "sets_won_b": match.sets_won_b,
        "current_score_a": match.current_score_a,
        "current_score_b": match.current_score_b,
        "serving_team": match.serving_team,
        "timeouts_a": match.timeouts_a,
        "timeouts_b": match.timeouts_b,
        "player_stats": player_stats
    }