from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from flask import current_app
from ..services import question_service, scoring_service, game_service
from ..utils.helpers import clamp

game_bp = Blueprint("game", __name__)


@game_bp.route("/")
def index():
    return render_template("index.html")


@game_bp.route("/lobby")
@login_required
def lobby():
    return render_template("game/lobby.html")


@game_bp.route("/play")
@login_required
def play():
    return render_template("game/game.html", mode="solo", code="")


@game_bp.route("/result")
@login_required
def result():
    return render_template(
        "game/result.html",
        points=request.args.get("points", 0, type=int),
        correct=request.args.get("correct", 0, type=int),
        total=request.args.get("total", 0, type=int),
    )


@game_bp.route("/api/questions")
@login_required
def api_questions():
    count = clamp(request.args.get("count", 10, type=int), 1, 20)
    return jsonify(question_service.random_questions(count))


@game_bp.route("/api/answer", methods=["POST"])
@login_required
def api_answer():
    data = request.get_json(silent=True) or {}
    correct_index = question_service.check_answer(data.get("question_id", 0), data.get("choice", -1))
    if correct_index is None:
        return jsonify({"error": "Unknown question"}), 404
    ok = data.get("choice") == correct_index
    limit = current_app.config["QUESTION_TIME"]
    points = scoring_service.calculate(ok, float(data.get("time_left", 0)), limit)
    return jsonify({"correct": ok, "correct_index": correct_index, "points": points})


@game_bp.route("/api/finish", methods=["POST"])
@login_required
def api_finish():
    data = request.get_json(silent=True) or {}
    points = max(0, int(data.get("points", 0)))
    correct = max(0, int(data.get("correct", 0)))
    total = max(0, int(data.get("total", 0)))
    game_service.save_result(current_user.id, points, correct, total, mode="solo")
    return jsonify({"saved": True})
