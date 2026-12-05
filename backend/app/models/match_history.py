from datetime import datetime
from ..extensions import db


class MatchHistory(db.Model):
    __tablename__ = "match_history"

    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.Integer, db.ForeignKey("players.id"), nullable=False, index=True)
    mode = db.Column(db.String(10), default="solo")  # solo / multi
    room_code = db.Column(db.String(8), nullable=True)
    points = db.Column(db.Integer, default=0)
    correct = db.Column(db.Integer, default=0)
    total = db.Column(db.Integer, default=0)
    rank = db.Column(db.Integer, nullable=True)
    played_at = db.Column(db.DateTime, default=datetime.utcnow)

    player = db.relationship("Player", backref="matches")
