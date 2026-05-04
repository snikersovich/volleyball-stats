from sqlalchemy.orm import Session
from app import models


def get_overall_stats(db: Session):
    all_stats = db.query(models.PlayerStat).all()
    result = {}
    for stat in all_stats:
        if stat.player_id not in result:
            result[stat.player_id] = {
                "attacks": 0, "attack_points": 0, "attack_errors": 0,
                "blocks": 0, "block_points": 0,
                "serves": 0, "serve_points": 0, "serve_errors": 0,
                "receptions": 0, "reception_good": 0, "reception_errors": 0,
                "reception_quality_total": 0,
                "digs": 0, "dig_good": 0, "dig_errors": 0, "dig_quality_total": 0,
                "sets": 0, "set_perfect": 0, "set_normal": 0, "set_bad": 0
            }
        for key in result[stat.player_id]:
            result[stat.player_id][key] += getattr(stat, key, 0)
    return result