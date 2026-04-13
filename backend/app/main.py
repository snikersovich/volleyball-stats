from fastapi import FastAPI, Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from .database import get_db, init_db
from . import crud
import os

os.makedirs("app/templates", exist_ok=True)
os.makedirs("app/static", exist_ok=True)

app = FastAPI(title="Волейбольная статистика")


@app.on_event("startup")
def startup():
    init_db()


templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")


# Главная страница
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# Страница входа
@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


# Управление игроками
@app.get("/players", response_class=HTMLResponse)
async def players_page(request: Request, db: Session = Depends(get_db)):
    team = crud.get_or_create_team(db, "БГПУ")
    players = crud.get_players(db, team.id)
    return templates.TemplateResponse("players.html", {"request": request, "players": players})


# Страница матчей
@app.get("/matches", response_class=HTMLResponse)
async def matches_page(request: Request, db: Session = Depends(get_db)):
    matches = crud.get_matches(db)
    return templates.TemplateResponse("matches.html", {"request": request, "matches": matches})


# Создание матча (админ)
@app.get("/create-match", response_class=HTMLResponse)
async def create_match_page(request: Request):
    return templates.TemplateResponse("create_match.html", {"request": request})


# Выбор матча
@app.get("/matches/select", response_class=HTMLResponse)
async def select_match_page(request: Request, db: Session = Depends(get_db)):
    matches = crud.get_matches(db)
    return templates.TemplateResponse("select_match.html", {"request": request, "matches": matches})


# Расстановка
@app.get("/match/{match_id}/lineup", response_class=HTMLResponse)
async def lineup_setup(request: Request, match_id: int, db: Session = Depends(get_db)):
    match = crud.get_match(db, match_id)
    team = crud.get_or_create_team(db, "БГПУ")
    players = crud.get_players(db, team.id)
    return templates.TemplateResponse("lineup_setup.html", {
        "request": request,
        "match": match,
        "team_a_players": players,
        "teams": {"1": {"name": match.team_a_name}, "2": {"name": match.team_b_name}}
    })


# Управление матчем
@app.get("/match/live", response_class=HTMLResponse)
async def match_live(request: Request):
    return templates.TemplateResponse("match_live.html", {"request": request})


# Статистика
@app.get("/stats", response_class=HTMLResponse)
async def stats_page(request: Request):
    return templates.TemplateResponse("stats.html", {"request": request})


# Инструкция
@app.get("/instructions", response_class=HTMLResponse)
async def instructions_page(request: Request):
    return templates.TemplateResponse("instructions.html", {"request": request})

