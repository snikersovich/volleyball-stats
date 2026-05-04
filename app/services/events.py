from sqlalchemy.orm import Session
from app import models


def save_lineup(db: Session, match_id: int, lineup: dict):
    match = db.query(models.Match).filter(models.Match.id == match_id).first()
    if match:
        match.lineup = lineup
        db.commit()
        db.refresh(match)
    return match


def save_match_state(db: Session, match_id: int, state: dict):
    match = db.query(models.Match).filter(models.Match.id == match_id).first()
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


def get_player_stats(db: Session, match_id: int):
    stats = db.query(models.PlayerStat).filter(models.PlayerStat.match_id == match_id).all()
    result = {}
    for ps in stats:
        result[ps.player_id] = {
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
    return result