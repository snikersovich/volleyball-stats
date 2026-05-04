from pydantic import BaseModel
from typing import Optional


# ========== СХЕМЫ ДЛЯ ИГРОКОВ ==========
class PlayerCreate(BaseModel):
    number: int
    name: str
    position: str


class PlayerUpdate(BaseModel):
    number: int
    name: str
    position: str


class PlayerResponse(BaseModel):
    id: int
    number: int
    name: str
    position: str


# ========== СХЕМЫ ДЛЯ МАТЧЕЙ ==========
class MatchCreate(BaseModel):
    team_a_name: str
    team_b_name: str
    date: str
    time: str
    venue: str
    match_format: int = 5
    first_serve: str = "A"


class MatchResponse(BaseModel):
    id: int
    team_a_name: str
    team_b_name: str
    date: str
    time: str
    venue: str
    match_format: int
    first_serve: str
    status: str


# ========== СХЕМЫ ДЛЯ РАССТАНОВКИ ==========
class LineupSave(BaseModel):
    match_id: int
    lineup: dict


# ========== СХЕМЫ ДЛЯ СОБЫТИЙ ==========
class EventSave(BaseModel):
    match_id: int
    player_id: int
    action: str
    result: Optional[str] = None
    quality: Optional[int] = None
    zone: Optional[str] = None


# ========== СХЕМЫ ДЛЯ СОСТОЯНИЯ МАТЧА ==========
class MatchStateSave(BaseModel):
    match_id: int
    current_set: int
    sets_won_a: int
    sets_won_b: int
    current_score_a: int
    current_score_b: int
    serving_team: str
    timeouts_a: int
    timeouts_b: int
    player_stats: dict