"""In-memory live state for multiplayer rooms."""
import threading

_rooms = {}
_lock = threading.Lock()


def ensure_room(code, host_id):
    with _lock:
        if code not in _rooms:
            _rooms[code] = {
                "code": code, "host_id": host_id, "status": "waiting",
                "players": {}, "questions": [], "index": -1, "advanced": -1,
            }
        return _rooms[code]


def get_room(code):
    return _rooms.get(code)


def add_player(room, player, sid):
    existing = room["players"].get(player.id)
    if existing:
        existing["sid"] = sid
        existing["connected"] = True
    else:
        room["players"][player.id] = {
            "id": player.id, "name": player.username, "avatar": player.avatar or "🧑‍🌾",
            "score": 0, "correct": 0, "answered": False, "sid": sid, "connected": True,
        }


def remove_sid(sid):
    """Mark the player with this socket id as disconnected. Returns the room code or None."""
    for code, room in _rooms.items():
        for p in room["players"].values():
            if p["sid"] == sid:
                p["connected"] = False
                return code
    return None


def standings(room):
    ranked = sorted(room["players"].values(), key=lambda p: p["score"], reverse=True)
    return [
        {"rank": i + 1, "id": p["id"], "name": p["name"], "avatar": p["avatar"],
         "score": p["score"], "correct": p["correct"], "answered": p["answered"],
         "connected": p["connected"]}
        for i, p in enumerate(ranked)
    ]


def delete_room(code):
    with _lock:
        _rooms.pop(code, None)
