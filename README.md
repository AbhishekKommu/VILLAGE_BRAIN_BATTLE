# 🌾 Village Brain Battle

A colourful multiplayer quiz game for the whole village. Play solo or battle friends in live rooms,
earn speed bonuses, climb the leaderboard, and choose from **5 beautiful background colour themes**.

## ✨ Features
- Register / login (bcrypt-hashed passwords)
- Solo practice mode with a 15-second timer per question
- Live multiplayer rooms with 5-letter codes (Flask-SocketIO)
- Scoring: 100 points + up to 50 speed bonus
- Leaderboard, player profile and match history
- **5 background themes** (saved per account + cookie + localStorage)

## 🎨 Themes
| Theme | Mood |
|-------|------|
| 🌅 Village Sunrise | Warm golden morning |
| 🌙 Village Midnight | Starry night, glowing windows |
| 🎃 Harvest Festival | Autumn oranges, lanterns, falling leaves |
| 🌧️ Monsoon Green | Rain and lush green fields |
| 👑 Royal Indigo | Deep purple with golden sparkle |

Switch themes from the **🎨 Theme** menu in the navbar, the home page gallery, or your profile.
See `docs/theme_guide.md` to add your own.

## 🛠 Tech stack
Flask · Flask-SQLAlchemy (SQLite) · Flask-Login · Flask-Bcrypt · Flask-SocketIO · HTML / CSS / JS

## 🚀 Run it
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate      Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python run.py
```
Open http://localhost:5000

## ✅ Run tests
```bash
pip install -r backend/requirements.txt
pytest tests
```

## 📁 Structure
```
VILLAGE_BRAIN_BATTLE/
├── backend/    Flask app (models, routes, services, sockets, themes, utils)
├── frontend/   Jinja templates + static (css, js, images, fonts)
├── database/   schema.sql, seed_questions.sql, migrations/
├── tests/      pytest suites
└── docs/       project documentation, theme guide, API reference
```

## 🎮 How to play multiplayer
1. Login → **Lobby** → **Create room**
2. Share the room code; friends choose **Join a room**
3. Host clicks **Start game**; everyone answers 8 questions; the podium appears at the end

## 🌐 Push to GitHub
```bash
git init
git add .
git commit -m "Village Brain Battle"
git branch -M main
git remote add origin https://github.com/<your-username>/VILLAGE_BRAIN_BATTLE.git
git push -u origin main
```

## 📄 License
MIT
