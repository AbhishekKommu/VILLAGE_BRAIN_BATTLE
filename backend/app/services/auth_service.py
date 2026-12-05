from ..extensions import db
from ..models import Player
from ..utils.validators import valid_username, valid_email, valid_password


def register_player(username, email, password):
    """Returns (player, error)."""
    username = (username or "").strip()
    email = (email or "").strip().lower()
    if not valid_username(username):
        return None, "Username must be 3-20 letters, numbers or underscores."
    if not valid_email(email):
        return None, "Please enter a valid email address."
    if not valid_password(password):
        return None, "Password must be at least 6 characters."
    if Player.query.filter_by(username=username).first():
        return None, "That username is already taken."
    if Player.query.filter_by(email=email).first():
        return None, "That email is already registered."
    player = Player(username=username, email=email)
    player.set_password(password)
    db.session.add(player)
    db.session.commit()
    return player, None


def authenticate(identifier, password):
    identifier = (identifier or "").strip()
    player = Player.query.filter(
        (Player.username == identifier) | (Player.email == identifier.lower())
    ).first()
    if player and player.check_password(password or ""):
        return player
    return None
