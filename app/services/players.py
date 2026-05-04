from sqlalchemy.orm import Session
from app import models


def get_or_create_team(db: Session, name: str):
    team = db.query(models.Team).filter(models.Team.name == name).first()
    if not team:
        team = models.Team(name=name)
        db.add(team)
        db.commit()
        db.refresh(team)
    return team


def get_players(db: Session, team_id: int):
    return db.query(models.Player).filter(models.Player.team_id == team_id).all()


def create_player(db: Session, team_id: int, number: int, name: str, position: str):
    player = models.Player(team_id=team_id, number=number, name=name, position=position)
    db.add(player)
    db.commit()
    db.refresh(player)
    return player


def update_player(db: Session, player_id: int, number: int, name: str, position: str):
    player = db.query(models.Player).filter(models.Player.id == player_id).first()
    if player:
        player.number = number
        player.name = name
        player.position = position
        db.commit()
        db.refresh(player)
    return player


def delete_player(db: Session, player_id: int):
    player = db.query(models.Player).filter(models.Player.id == player_id).first()
    if player:
        db.delete(player)
        db.commit()
    return player