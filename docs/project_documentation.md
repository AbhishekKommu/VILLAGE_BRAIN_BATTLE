# Project Documentation

## Architecture
- **App factory** (`backend/app/__init__.py`) wires extensions, blueprints, sockets and the theme context processor.
- **Models**: `Player`, `Question`, `GameRoom`, `Score`, `MatchHistory`.
- **Services** hold business logic (auth, questions, scoring, game results). Routes stay thin.
- **Sockets** (`sockets/events.py`) run live rooms; state is kept in memory in `room_manager.py`.
- **Frontend** is server-rendered Jinja. `base.html` loads the active theme CSS last so it overrides default variables.

## Multiplayer flow
1. `POST /api/rooms` creates a `GameRoom` row and in-memory room.
2. Clients open `/room/<code>` and emit `join_game`.
3. Host emits `start_game`; server sends `new_question` events (answers are never sent to clients).
4. Players emit `submit_answer`; server scores it and replies with `answer_result`.
5. When everyone has answered (or time runs out) the next question is sent. After the last one, `game_over` carries the final standings and results are saved.

## Scoring
`100 + round(50 * time_left / time_limit)` for a correct answer, `0` otherwise.

## Notes for production
- Set a strong `SECRET_KEY` in `.env`.
- Room state is in memory, so run a single worker (or add Redis + a message queue).
- Add CSRF protection (e.g. Flask-WTF) for the HTML forms.
