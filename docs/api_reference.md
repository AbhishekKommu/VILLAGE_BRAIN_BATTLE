# API Reference

All JSON endpoints except `/api/leaderboard` and `/api/theme` require a logged-in session.

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/questions?count=10` | Random questions (answers hidden) |
| POST | `/api/answer` | Body `{question_id, choice, time_left}` → `{correct, correct_index, points}` |
| POST | `/api/finish` | Body `{points, correct, total}` saves a solo result |
| POST | `/api/rooms` | Create a room → `{code, url}` |
| POST | `/api/rooms/join` | Body `{code}` → `{url}` or 404 |
| GET | `/api/leaderboard` | Top 20 players |
| POST | `/api/theme` | Body `{theme}` sets the theme (cookie + account) |

## Pages
`/`, `/auth/login`, `/auth/register`, `/auth/logout`, `/lobby`, `/play`, `/room/<code>`, `/result`, `/leaderboard`, `/profile`

## Socket.IO events
**Client → server**: `join_game {code}`, `start_game {code}`, `submit_answer {code, choice, time_left}`

**Server → client**: `joined`, `room_update`, `game_started`, `new_question`, `answer_result`, `game_over`, `error_msg`
