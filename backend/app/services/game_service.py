from ..extensions import db
from ..models import Score, MatchHistory, GameRoom, Player
from sqlalchemy import func, desc


def save_result(player_id, points, correct, total, mode="solo", room_code=None, rank=None):
    db.session.add(Score(player_id=player_id, room_code=room_code, points=points))
    db.session.add(MatchHistory(
        player_id=player_id, mode=mode, room_code=room_code,
        points=points, correct=correct, total=total, rank=rank,
    ))
    db.session.commit()


def set_room_status(code, status):
    room = GameRoom.query.filter_by(code=code).first()
    if room:
        room.status = status
        db.session.commit()


def top_players(limit=20):
    rows = (
        db.session.query(
            Player.username, Player.avatar,
            func.sum(Score.points).label("total"),
            func.count(Score.id).label("games"),
        )
        .join(Score, Score.player_id == Player.id)
        .group_by(Player.id)
        .order_by(desc("total"))
        .limit(limit)
        .all()
    )
    return [
        {"rank": i + 1, "username": r.username, "avatar": r.avatar,
         "points": int(r.total or 0), "games": r.games}
        for i, r in enumerate(rows)
    ]


def player_stats(player_id):
    total = db.session.query(func.coalesce(func.sum(Score.points), 0)).filter_by(player_id=player_id).scalar()
    games = MatchHistory.query.filter_by(player_id=player_id).count()
    best = db.session.query(func.coalesce(func.max(Score.points), 0)).filter_by(player_id=player_id).scalar()
    return {"total": int(total), "games": games, "best": int(best)}
