from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import players as players_service
from app.schemas import PlayerCreate, PlayerUpdate, PlayerResponse

router = APIRouter(prefix="/api/players", tags=["players"])


@router.get("/", response_model=list[PlayerResponse])
async def get_players(db: Session = Depends(get_db)):
    team = players_service.get_or_create_team(db, "БГПУ")
    players = players_service.get_players(db, team.id)
    return [{"id": p.id, "number": p.number, "name": p.name, "position": p.position} for p in players]


@router.post("/", response_model=PlayerResponse)
async def create_player(player: PlayerCreate, db: Session = Depends(get_db)):
    team = players_service.get_or_create_team(db, "БГПУ")
    new_player = players_service.create_player(db, team.id, player.number, player.name, player.position)
    return {"id": new_player.id, "number": new_player.number, "name": new_player.name, "position": new_player.position}


@router.put("/{player_id}", response_model=PlayerResponse)
async def update_player(player_id: int, player: PlayerUpdate, db: Session = Depends(get_db)):
    updated = players_service.update_player(db, player_id, player.number, player.name, player.position)
    if not updated:
        raise HTTPException(status_code=404, detail="Player not found")
    return {"id": updated.id, "number": updated.number, "name": updated.name, "position": updated.position}


@router.delete("/{player_id}")
async def delete_player(player_id: int, db: Session = Depends(get_db)):
    deleted = players_service.delete_player(db, player_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Player not found")
    return {"message": "Player deleted"}