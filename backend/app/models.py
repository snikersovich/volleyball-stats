from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    role = Column(String)
    name = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


class Team(Base):
    __tablename__ = "teams"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)


class Player(Base):
    __tablename__ = "players"
    id = Column(Integer, primary_key=True, index=True)
    team_id = Column(Integer, ForeignKey("teams.id"))
    number = Column(Integer)
    name = Column(String)
    position = Column(String)


class Match(Base):
    __tablename__ = "matches"
    id = Column(Integer, primary_key=True, index=True)
    team_a_id = Column(Integer, ForeignKey("teams.id"), nullable=True)
    team_b_id = Column(Integer, ForeignKey("teams.id"), nullable=True)
    team_a_name = Column(String)
    team_b_name = Column(String)
    date = Column(String)
    time = Column(String)
    venue = Column(String)
    match_format = Column(Integer, default=5)
    first_serve = Column(String, default='A')
    status = Column(String, default='scheduled')
    lineup = Column(JSON, nullable=True)  # <--- ДОБАВЛЕНО
    current_set = Column(Integer, default=1)
    sets_won_a = Column(Integer, default=0)
    sets_won_b = Column(Integer, default=0)
    current_score_a = Column(Integer, default=0)
    current_score_b = Column(Integer, default=0)
    serving_team = Column(String, default='A')
    timeouts_a = Column(Integer, default=2)
    timeouts_b = Column(Integer, default=2)
    created_at = Column(DateTime, default=datetime.utcnow)


class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, index=True)
    match_id = Column(Integer, ForeignKey("matches.id"))
    player_id = Column(Integer, ForeignKey("players.id"))
    action = Column(String)
    result = Column(String, nullable=True)
    quality = Column(Integer, nullable=True)
    zone = Column(String, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)


class PlayerStat(Base):
    __tablename__ = "player_stats"
    id = Column(Integer, primary_key=True, index=True)
    player_id = Column(Integer, ForeignKey("players.id"))
    match_id = Column(Integer, ForeignKey("matches.id"))
    attacks = Column(Integer, default=0)
    attack_points = Column(Integer, default=0)
    attack_errors = Column(Integer, default=0)
    blocks = Column(Integer, default=0)
    block_points = Column(Integer, default=0)
    serves = Column(Integer, default=0)
    serve_points = Column(Integer, default=0)
    serve_errors = Column(Integer, default=0)
    receptions = Column(Integer, default=0)
    reception_good = Column(Integer, default=0)
    reception_errors = Column(Integer, default=0)
    reception_quality_total = Column(Integer, default=0)
    digs = Column(Integer, default=0)
    dig_good = Column(Integer, default=0)
    dig_errors = Column(Integer, default=0)
    dig_quality_total = Column(Integer, default=0)
    sets = Column(Integer, default=0)
    set_perfect = Column(Integer, default=0)
    set_normal = Column(Integer, default=0)
    set_bad = Column(Integer, default=0)