from datetime import datetime
from ..extensions import db


class GameRoom(db.Model):
    __tablename__ = "game_rooms"

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(8), unique=True, nullable=False, index=True)
    host_id = db.Column(db.Integer, db.ForeignKey("players.id"), nullable=False)
    status = db.Column(db.String(12), default="waiting")  # waiting/playing/finished
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
