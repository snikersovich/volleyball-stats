from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(tags=["pages"])
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@router.get("/players", response_class=HTMLResponse)
async def players_page(request: Request):
    return templates.TemplateResponse("players.html", {"request": request})


@router.get("/matches", response_class=HTMLResponse)
async def matches_page(request: Request):
    return templates.TemplateResponse("matches.html", {"request": request})


@router.get("/create-match", response_class=HTMLResponse)
async def create_match_page(request: Request):
    return templates.TemplateResponse("create_match.html", {"request": request})


@router.get("/matches/select", response_class=HTMLResponse)
async def select_match_page(request: Request):
    return templates.TemplateResponse("select_match.html", {"request": request})


@router.get("/match/{match_id}/lineup", response_class=HTMLResponse)
async def lineup_setup(request: Request, match_id: int):
    return templates.TemplateResponse("lineup_setup.html", {"request": request, "match_id": match_id})


@router.get("/match/live", response_class=HTMLResponse)
async def match_live(request: Request):
    return templates.TemplateResponse("match_live.html", {"request": request})


@router.get("/stats", response_class=HTMLResponse)
async def stats_page(request: Request):
    return templates.TemplateResponse("stats.html", {"request": request})


@router.get("/instructions", response_class=HTMLResponse)
async def instructions_page(request: Request):
    return templates.TemplateResponse("instructions.html", {"request": request})


@router.get("/heatmap", response_class=HTMLResponse)
async def heatmap_page(request: Request):
    return templates.TemplateResponse("heatmap.html", {"request": request})