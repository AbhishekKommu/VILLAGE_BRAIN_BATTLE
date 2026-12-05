from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from ..services import auth_service

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("game.lobby"))
    if request.method == "POST":
        player, error = auth_service.register_player(
            request.form.get("username"), request.form.get("email"), request.form.get("password"))
        if error:
            flash(error, "error")
        else:
            login_user(player)
            flash(f"Welcome to the village, {player.username}!", "success")
            return redirect(url_for("game.lobby"))
    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("game.lobby"))
    if request.method == "POST":
        player = auth_service.authenticate(request.form.get("identifier"), request.form.get("password"))
        if player:
            login_user(player)
            nxt = request.args.get("next")
            return redirect(nxt if nxt and nxt.startswith("/") else url_for("game.lobby"))
        flash("Wrong username or password.", "error")
    return render_template("auth/login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("See you again soon!", "success")
    return redirect(url_for("game.index"))
