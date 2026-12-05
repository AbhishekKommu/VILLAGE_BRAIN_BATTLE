from flask import Blueprint, render_template, request, jsonify, make_response
from flask_login import login_required, current_user
from ..extensions import db
from ..models import MatchHistory
from ..services import game_service
from ..themes.theme_registry import is_valid_theme

profile_bp = Blueprint("profile", __name__)


@profile_bp.route("/profile")
@login_required
def profile():
    history = (MatchHistory.query.filter_by(player_id=current_user.id)
               .order_by(MatchHistory.played_at.desc()).limit(10).all())
    stats = game_service.player_stats(current_user.id)
    return render_template("social/profile.html", history=history, stats=stats)


@profile_bp.route("/api/theme", methods=["POST"])
def set_theme():
    key = (request.get_json(silent=True) or {}).get("theme")
    if not is_valid_theme(key):
        return jsonify({"error": "Unknown theme"}), 400
    if current_user.is_authenticated:
        current_user.theme = key
        db.session.commit()
    resp = make_response(jsonify({"theme": key}))
    resp.set_cookie("vbb_theme", key, max_age=60 * 60 * 24 * 365, samesite="Lax")
    return resp
