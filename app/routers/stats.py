from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import stats as stats_service

router = APIRouter(prefix="/api", tags=["stats"])


@router.get("/overall-stats")
async def get_overall_stats(db: Session = Depends(get_db)):
    return stats_service.get_overall_stats(db)