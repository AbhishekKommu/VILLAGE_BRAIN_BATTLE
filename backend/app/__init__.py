"""Village Brain Battle - application factory."""
import os
from flask import Flask, request
from flask_login import current_user

from .config import Config
from .extensions import db, socketio, login_manager, bcrypt

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def create_app(config_class=Config):
    app = Flask(
        __name__,
        template_folder=os.path.join(ROOT_DIR, "frontend", "templates"),
        static_folder=os.path.join(ROOT_DIR, "frontend", "static"),
        static_url_path="/static",
    )
    app.config.from_object(config_class)

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to enter the village."
    socketio.init_app(app, cors_allowed_origins="*", async_mode="threading")

    from .models import Player

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(Player, int(user_id))

    from .routes import register_blueprints
    register_blueprints(app)

    from .sockets import events  # noqa: F401  (registers socket handlers)

    from .themes.theme_registry import THEMES, get_theme

    @app.context_processor
    def inject_theme():
        key = request.cookies.get("vbb_theme")
        if current_user.is_authenticated and current_user.theme:
            key = current_user.theme
        return {"themes": THEMES, "current_theme": get_theme(key)}

    with app.app_context():
        db.create_all()
        from .services.question_service import seed_if_empty
        seed_if_empty()

    return app
