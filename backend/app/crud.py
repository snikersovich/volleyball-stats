from sqlalchemy.orm import Session
from . import models


# === TEAMS ===
def get_or_create_team(db: Session, name: str):
    team = db.query(models.Team).filter(models.Team.name == name).first()
    if not team:
        team = models.Team(name=name)
        db.add(team)
        db.commit()
        db.refresh(team)
    return team


# === PLAYERS ===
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


# === MATCHES ===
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


def save_lineup(db: Session, match_id: int, lineup: dict):
    match = get_match(db, match_id)
    if match:
        match.lineup = lineup
        db.commit()
        db.refresh(match)
    return match


def save_match_state(db: Session, match_id: int, state: dict):
    match = get_match(db, match_id)
    if match:
        match.current_set = state.get('current_set', 1)
        match.sets_won_a = state.get('sets_won_a', 0)
        match.sets_won_b = state.get('sets_won_b', 0)
        match.current_score_a = state.get('current_score_a', 0)
        match.current_score_b = state.get('current_score_b', 0)
        match.serving_team = state.get('serving_team', 'A')
        match.timeouts_a = state.get('timeouts_a', 2)
        match.timeouts_b = state.get('timeouts_b', 2)
        db.commit()
        db.refresh(match)
    return match


# === STATS ===
def save_player_stats(db: Session, match_id: int, player_id: int, stats: dict):
    player_stat = db.query(models.PlayerStat).filter(
        models.PlayerStat.match_id == match_id,
        models.PlayerStat.player_id == player_id
    ).first()
    if not player_stat:
        player_stat = models.PlayerStat(match_id=match_id, player_id=player_id)
        db.add(player_stat)
    for key, value in stats.items():
        if hasattr(player_stat, key):
            setattr(player_stat, key, value)
    db.commit()