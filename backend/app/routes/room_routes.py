from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash
from flask_login import login_required, current_user
from ..extensions import db
from ..models import GameRoom
from ..sockets import room_manager as rm
from ..utils.helpers import generate_room_code

room_bp = Blueprint("rooms", __name__)


@room_bp.route("/api/rooms", methods=["POST"])
@login_required
def create_room():
    code = generate_room_code()
    while GameRoom.query.filter_by(code=code).first():
        code = generate_room_code()
    db.session.add(GameRoom(code=code, host_id=current_user.id))
    db.session.commit()
    rm.ensure_room(code, current_user.id)
    return jsonify({"code": code, "url": url_for("rooms.room_page", code=code)})


@room_bp.route("/api/rooms/join", methods=["POST"])
@login_required
def join_room_api():
    code = ((request.get_json(silent=True) or {}).get("code") or "").strip().upper()
    room = GameRoom.query.filter_by(code=code).first()
    if not room or room.status != "waiting":
        return jsonify({"error": "Room not found or already started."}), 404
    return jsonify({"url": url_for("rooms.room_page", code=code)})


@room_bp.route("/room/<code>")
@login_required
def room_page(code):
    code = code.upper()
    room = GameRoom.query.filter_by(code=code).first()
    if not room:
        flash("That room does not exist.", "error")
        return redirect(url_for("game.lobby"))
    rm.ensure_room(code, room.host_id)
    return render_template("game/game.html", mode="multi", code=code)
