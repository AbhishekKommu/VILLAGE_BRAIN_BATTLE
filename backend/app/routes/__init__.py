def register_blueprints(app):
    from .auth_routes import auth_bp
    from .game_routes import game_bp
    from .room_routes import room_bp
    from .leaderboard_routes import leaderboard_bp
    from .profile_routes import profile_bp

    for bp in (auth_bp, game_bp, room_bp, leaderboard_bp, profile_bp):
        app.register_blueprint(bp)
