from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
import os

from .database import get_db, init_db
from . import crud
from . import models

# Создаём папки, если их нет
os.makedirs("app/templates", exist_ok=True)
os.makedirs("app/static", exist_ok=True)

app = FastAPI(title="Волейбольная статистика")


# Инициализация БД при запуске
@app.on_event("startup")
def startup():
    init_db()


# Подключаем шаблоны и статику
templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")


# ========== PYDANTIC СХЕМЫ ==========
class PlayerCreate(BaseModel):
    number: int
    name: str
    position: str


class PlayerUpdate(BaseModel):
    number: int
    name: str
    position: str


class MatchCreate(BaseModel):
    team_a_name: str
    team_b_name: str
    date: str
    time: str
    venue: str
    match_format: int = 5
    first_serve: str = "A"


class LineupSave(BaseModel):
    match_id: int
    lineup: dict


class EventSave(BaseModel):
    match_id: int
    player_id: int
    action: str
    result: Optional[str] = None
    quality: Optional[int] = None
    zone: Optional[str] = None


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


# ========== СТРАНИЦЫ (HTML) ==========
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@app.get("/players", response_class=HTMLResponse)
async def players_page(request: Request):
    return templates.TemplateResponse("players.html", {"request": request})


@app.get("/matches", response_class=HTMLResponse)
async def matches_page(request: Request):
    return templates.TemplateResponse("matches.html", {"request": request})


@app.get("/create-match", response_class=HTMLResponse)
async def create_match_page(request: Request):
    return templates.TemplateResponse("create_match.html", {"request": request})


@app.get("/matches/select", response_class=HTMLResponse)
async def select_match_page(request: Request):
    return templates.TemplateResponse("select_match.html", {"request": request})


@app.get("/match/{match_id}/lineup", response_class=HTMLResponse)
async def lineup_setup(request: Request, match_id: int):
    return templates.TemplateResponse("lineup_setup.html", {"request": request, "match_id": match_id})


@app.get("/match/live", response_class=HTMLResponse)
async def match_live(request: Request):
    return templates.TemplateResponse("match_live.html", {"request": request})


@app.get("/stats", response_class=HTMLResponse)
async def stats_page(request: Request):
    return templates.TemplateResponse("stats.html", {"request": request})


@app.get("/instructions", response_class=HTMLResponse)
async def instructions_page(request: Request):
    return templates.TemplateResponse("instructions.html", {"request": request})


@app.get("/heatmap", response_class=HTMLResponse)
async def heatmap_page(request: Request):
    return templates.TemplateResponse("heatmap.html", {"request": request})


# ========== API ЭНДПОИНТЫ ==========
@app.get("/api/players")
async def get_players(db: Session = Depends(get_db)):
    team = crud.get_or_create_team(db, "БГПУ")
    players = crud.get_players(db, team.id)
    return [{"id": p.id, "number": p.number, "name": p.name, "position": p.position} for p in players]


@app.post("/api/players")
async def create_player(player: PlayerCreate, db: Session = Depends(get_db)):
    team = crud.get_or_create_team(db, "БГПУ")
    new_player = crud.create_player(db, team.id, player.number, player.name, player.position)
    return {"id": new_player.id, "number": new_player.number, "name": new_player.name, "position": new_player.position}


@app.put("/api/players/{player_id}")
async def update_player(player_id: int, player: PlayerUpdate, db: Session = Depends(get_db)):
    updated = crud.update_player(db, player_id, player.number, player.name, player.position)
    if not updated:
        raise HTTPException(status_code=404, detail="Player not found")
    return {"id": updated.id, "number": updated.number, "name": updated.name, "position": updated.position}


@app.delete("/api/players/{player_id}")
async def delete_player(player_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_player(db, player_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Player not found")
    return {"message": "Player deleted"}


@app.get("/api/matches")
async def get_matches(db: Session = Depends(get_db)):
    matches = crud.get_matches(db)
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


@app.post("/api/matches")
async def create_match(match: MatchCreate, db: Session = Depends(get_db)):
    match_data = match.dict()
    new_match = crud.create_match(db, match_data)
    return {"id": new_match.id, "message": "Match created"}


@app.get("/api/matches/{match_id}")
async def get_match(match_id: int, db: Session = Depends(get_db)):
    match = crud.get_match(db, match_id)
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


@app.put("/api/matches/{match_id}/complete")
async def complete_match(match_id: int, db: Session = Depends(get_db)):
    match = crud.get_match(db, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    match.status = "completed"
    db.commit()
    return {"message": "Match completed"}


@app.post("/api/lineup")
async def save_lineup(data: LineupSave, db: Session = Depends(get_db)):
    match = crud.save_lineup(db, data.match_id, data.lineup)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    return {"message": "Lineup saved"}


@app.get("/api/lineup/{match_id}")
async def get_lineup(match_id: int, db: Session = Depends(get_db)):
    match = crud.get_match(db, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    return {"lineup": match.lineup or {}}


@app.post("/api/events")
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


@app.post("/api/match-state")
async def save_match_state(state: MatchStateSave, db: Session = Depends(get_db)):
    # Сохраняем состояние матча
    crud.save_match_state(db, state.match_id, {
        "current_set": state.current_set,
        "sets_won_a": state.sets_won_a,
        "sets_won_b": state.sets_won_b,
        "current_score_a": state.current_score_a,
        "current_score_b": state.current_score_b,
        "serving_team": state.serving_team,
        "timeouts_a": state.timeouts_a,
        "timeouts_b": state.timeouts_b
    })

    # Сохраняем статистику игроков
    for player_id, stats in state.player_stats.items():
        crud.save_player_stats(db, state.match_id, int(player_id), stats)

    return {"message": "Match state saved"}


@app.get("/api/match-state/{match_id}")
async def get_match_state(match_id: int, db: Session = Depends(get_db)):
    match = crud.get_match(db, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")

    player_stats = db.query(models.PlayerStat).filter(models.PlayerStat.match_id == match_id).all()
    stats_dict = {}
    for ps in player_stats:
        stats_dict[ps.player_id] = {
            "attacks": ps.attacks,
            "attack_points": ps.attack_points,
            "attack_errors": ps.attack_errors,
            "blocks": ps.blocks,
            "block_points": ps.block_points,
            "serves": ps.serves,
            "serve_points": ps.serve_points,
            "serve_errors": ps.serve_errors,
            "receptions": ps.receptions,
            "reception_good": ps.reception_good,
            "reception_errors": ps.reception_errors,
            "reception_quality_total": ps.reception_quality_total,
            "digs": ps.digs,
            "dig_good": ps.dig_good,
            "dig_errors": ps.dig_errors,
            "dig_quality_total": ps.dig_quality_total,
            "sets": ps.sets,
            "set_perfect": ps.set_perfect,
            "set_normal": ps.set_normal,
            "set_bad": ps.set_bad
        }

    return {
        "current_set": match.current_set,
        "sets_won_a": match.sets_won_a,
        "sets_won_b": match.sets_won_b,
        "current_score_a": match.current_score_a,
        "current_score_b": match.current_score_b,
        "serving_team": match.serving_team,
        "timeouts_a": match.timeouts_a,
        "timeouts_b": match.timeouts_b,
        "player_stats": stats_dict
    }


@app.get("/api/overall-stats")
async def get_overall_stats(db: Session = Depends(get_db)):
    all_stats = db.query(models.PlayerStat).all()
    result = {}
    for stat in all_stats:
        if stat.player_id not in result:
            result[stat.player_id] = {
                "attacks": 0, "attack_points": 0, "attack_errors": 0,
                "blocks": 0, "block_points": 0,
                "serves": 0, "serve_points": 0, "serve_errors": 0,
                "receptions": 0, "reception_good": 0, "reception_errors": 0, "reception_quality_total": 0,
                "digs": 0, "dig_good": 0, "dig_errors": 0, "dig_quality_total": 0,
                "sets": 0, "set_perfect": 0, "set_normal": 0, "set_bad": 0
            }
        for key in result[stat.player_id]:
            result[stat.player_id][key] += getattr(stat, key, 0)
    return result