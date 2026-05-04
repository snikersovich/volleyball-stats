from sqlalchemy.orm import Session
from app import models


def create_match(db: Session, match_data: dict):
    match = models.Match(**match_data)
    db.add(match)
    db.commit()
    db.refresh(match)
    return match


def get_matches(db: Session):
    return db.query(models.Match).all()


def get_match(db: Session, match_id: int):
    return db.query(models.Match).filter(models.Match.id == match_id).first()