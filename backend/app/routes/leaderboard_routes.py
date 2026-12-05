from flask import Blueprint, render_template, jsonify
from ..services import game_service

leaderboard_bp = Blueprint("leaderboard", __name__)


@leaderboard_bp.route("/leaderboard")
def leaderboard():
    return render_template("social/leaderboard.html", players=game_service.top_players())


@leaderboard_bp.route("/api/leaderboard")
def api_leaderboard():
    return jsonify(game_service.top_players())
