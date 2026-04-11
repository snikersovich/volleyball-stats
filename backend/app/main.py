from fastapi import FastAPI, Request, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import os

os.makedirs("app/templates", exist_ok=True)
os.makedirs("app/static", exist_ok=True)

app = FastAPI(title="Волейбольная статистика")

templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Моковые данные
teams = {
    1: {"id": 1, "name": "БГПУ", "logo": "🏐"},
    2: {"id": 2, "name": "ДальГАУ", "logo": "🏐"}
}

players = {
    1: {"id": 1, "team_id": 1, "number": 4, "name": "Иванов Иван", "position": "diagonal",
        "position_name": "Диагональный"},
    2: {"id": 2, "team_id": 1, "number": 7, "name": "Петров Пётр", "position": "outside",
        "position_name": "Доигровщик"},
    3: {"id": 3, "team_id": 1, "number": 1, "name": "Сидоров Алексей", "position": "setter",
        "position_name": "Связующий"},
    4: {"id": 4, "team_id": 1, "number": 14, "name": "Соколов Дмитрий", "position": "opposite",
        "position_name": "Диагональный"},
    5: {"id": 5, "team_id": 1, "number": 9, "name": "Козлов Андрей", "position": "middle",
        "position_name": "Центральный блокирующий"},
    6: {"id": 6, "team_id": 1, "number": 5, "name": "Михайлов Сергей", "position": "libero", "position_name": "Либеро"},
}

matches = [
    {"id": 1, "team_a_id": 1, "team_b_id": 2, "date": "2026-04-15", "venue": "Спорткомплекс БГПУ",
     "status": "scheduled"}
]


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@app.get("/players", response_class=HTMLResponse)
async def players_page(request: Request):
    return templates.TemplateResponse("players.html", {"request": request, "players": players})


@app.get("/matches", response_class=HTMLResponse)
async def matches_page(request: Request):
    return templates.TemplateResponse("matches.html", {"request": request, "matches": matches, "teams": teams})


@app.get("/matches/select", response_class=HTMLResponse)
async def select_match(request: Request):
    return templates.TemplateResponse("select_match.html", {
        "request": request,
        "matches": matches,
        "teams": teams
    })


@app.get("/match/{match_id}/lineup", response_class=HTMLResponse)
async def lineup_setup(request: Request, match_id: int, team_a: str = None, team_b: str = None,
                       first_serve: str = None):
    # Если параметры переданы через URL, используем их
    if team_a and team_b:
        # Создаём временный объект матча для шаблона
        match = {"team_a_id": 1, "team_b_id": 2, "team_a_name": team_a, "team_b_name": team_b,
                 "first_serve": first_serve}
        team_a_players = [p for p in players.values() if p["team_id"] == 1]
    else:
        # Fallback на статические данные (для обратной совместимости)
        matches_static = [
            {"id": 1, "team_a_id": 1, "team_b_id": 2, "date": "2026-04-15", "venue": "Спорткомплекс БГПУ",
             "status": "scheduled"}
        ]
        match = next((m for m in matches_static if m["id"] == match_id), None)
        if not match:
            raise HTTPException(status_code=404, detail="Match not found")
        team_a_players = [p for p in players.values() if p["team_id"] == match["team_a_id"]]

    return templates.TemplateResponse("lineup_setup.html", {
        "request": request,
        "match": match,
        "team_a_players": team_a_players,
        "teams": teams
    })


@app.get("/match/live", response_class=HTMLResponse)
async def match_live(request: Request):
    return templates.TemplateResponse("match_live.html", {"request": request})


@app.get("/stats", response_class=HTMLResponse)
async def stats_page(request: Request):
    return templates.TemplateResponse("stats.html", {"request": request})


@app.get("/instructions", response_class=HTMLResponse)
async def instructions_page(request: Request):
    return templates.TemplateResponse("instructions.html", {"request": request})


@app.get("/create-match", response_class=HTMLResponse)
async def create_match_page(request: Request):
    return templates.TemplateResponse("create_match.html", {"request": request})