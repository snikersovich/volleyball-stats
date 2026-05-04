from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.database import init_db
from app.routers import pages, players, matches, events, stats
import os

os.makedirs("templates", exist_ok=True)
os.makedirs("static", exist_ok=True)

app = FastAPI(title="Волейбольная статистика")

app.include_router(pages.router)
app.include_router(players.router)
app.include_router(matches.router)
app.include_router(events.router)
app.include_router(stats.router)

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.on_event("startup")
def startup():
    init_db()