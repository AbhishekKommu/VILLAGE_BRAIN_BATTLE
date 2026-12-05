from flask import request, current_app
from flask_login import current_user
from flask_socketio import emit, join_room

from ..extensions import socketio
from . import room_manager as rm
from ..services import question_service, scoring_service, game_service


def _code(data):
    return ((data or {}).get("code") or "").strip().upper()


def _broadcast_room(code):
    room = rm.get_room(code)
    if room:
        socketio.emit("room_update", {
            "players": rm.standings(room),
            "host_id": room["host_id"],
            "status": room["status"],
        }, to=code)


@socketio.on("join_game")
def on_join(data):
    if not current_user.is_authenticated:
        return emit("error_msg", {"message": "Please log in first."})
    code = _code(data)
    room = rm.get_room(code)
    if not room:
        return emit("error_msg", {"message": "Room not found."})
    if room["status"] != "waiting" and current_user.id not in room["players"]:
        return emit("error_msg", {"message": "This game has already started."})
    join_room(code)
    rm.add_player(room, current_user, request.sid)
    emit("joined", {"code": code, "me": current_user.id, "is_host": room["host_id"] == current_user.id})
    _broadcast_room(code)


@socketio.on("start_game")
def on_start(data):
    code = _code(data)
    room = rm.get_room(code)
    if not room or not current_user.is_authenticated:
        return
    if room["host_id"] != current_user.id or room["status"] != "waiting":
        return
    count = current_app.config["QUESTIONS_PER_GAME"]
    room["questions"] = question_service.random_questions(count, include_answer=True)
    if not room["questions"]:
        return emit("error_msg", {"message": "No questions available."})
    room["status"] = "playing"
    room["index"] = -1
    game_service.set_room_status(code, "playing")
    socketio.emit("game_started", {"total": len(room["questions"])}, to=code)
    _next_question(current_app._get_current_object(), code)


def _next_question(app, code):
    room = rm.get_room(code)
    if not room:
        return
    room["index"] += 1
    for p in room["players"].values():
        p["answered"] = False
    if room["index"] >= len(room["questions"]):
        return _finish(app, code)
    seconds = app.config["QUESTION_TIME"]
    q = room["questions"][room["index"]]
    socketio.emit("new_question", {
        "index": room["index"], "total": len(room["questions"]),
        "time": seconds, "question": question_service.public(q),
    }, to=code)
    _broadcast_room(code)
    socketio.start_background_task(_after_delay, app, code, room["index"], seconds + 2)


def _after_delay(app, code, idx, delay):
    socketio.sleep(delay)
    room = rm.get_room(code)
    if not room or room["status"] != "playing" or room["index"] != idx or room["advanced"] >= idx:
        return
    room["advanced"] = idx
    _next_question(app, code)


@socketio.on("submit_answer")
def on_answer(data):
    if not current_user.is_authenticated:
        return
    code = _code(data)
    room = rm.get_room(code)
    if not room or room["status"] != "playing":
        return
    player = room["players"].get(current_user.id)
    if not player or player["answered"]:
        return
    app = current_app._get_current_object()
    q = room["questions"][room["index"]]
    try:
        choice = int(data.get("choice", -1))
        time_left = float(data.get("time_left", 0))
    except (TypeError, ValueError):
        return
    ok = choice == q["correct"]
    points = scoring_service.calculate(ok, time_left, app.config["QUESTION_TIME"])
    player["score"] += points
    player["correct"] += 1 if ok else 0
    player["answered"] = True
    emit("answer_result", {"correct": ok, "correct_index": q["correct"], "points": points})
    _broadcast_room(code)
    connected = [p for p in room["players"].values() if p["connected"]]
    if connected and all(p["answered"] for p in connected):
        idx = room["index"]
        if room["advanced"] < idx:
            room["advanced"] = idx
            socketio.start_background_task(_advance_soon, app, code, idx)


def _advance_soon(app, code, idx):
    socketio.sleep(3)
    room = rm.get_room(code)
    if room and room["status"] == "playing" and room["index"] == idx:
        _next_question(app, code)


def _finish(app, code):
    room = rm.get_room(code)
    room["status"] = "finished"
    final = rm.standings(room)
    with app.app_context():
        total = len(room["questions"])
        for row in final:
            game_service.save_result(row["id"], row["score"], row["correct"], total,
                                     mode="multi", room_code=code, rank=row["rank"])
        game_service.set_room_status(code, "finished")
    socketio.emit("game_over", {"standings": final}, to=code)


@socketio.on("disconnect")
def on_disconnect():
    code = rm.remove_sid(request.sid)
    if code:
        _broadcast_room(code)
