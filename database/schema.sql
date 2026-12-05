-- Village Brain Battle schema (SQLite). Tables are also auto-created by SQLAlchemy.
CREATE TABLE IF NOT EXISTS players (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  username      VARCHAR(30)  NOT NULL UNIQUE,
  email         VARCHAR(120) NOT NULL UNIQUE,
  password_hash VARCHAR(128) NOT NULL,
  theme         VARCHAR(40)  DEFAULT 'village-sunrise',
  avatar        VARCHAR(10)  DEFAULT '🧑‍🌾',
  created_at    DATETIME     DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS questions (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  text          VARCHAR(300) NOT NULL,
  option_a      VARCHAR(120) NOT NULL,
  option_b      VARCHAR(120) NOT NULL,
  option_c      VARCHAR(120) NOT NULL,
  option_d      VARCHAR(120) NOT NULL,
  correct_index INTEGER      NOT NULL CHECK (correct_index BETWEEN 0 AND 3),
  category      VARCHAR(40)  DEFAULT 'General',
  difficulty    VARCHAR(10)  DEFAULT 'easy'
);

CREATE TABLE IF NOT EXISTS game_rooms (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  code       VARCHAR(8) NOT NULL UNIQUE,
  host_id    INTEGER    NOT NULL REFERENCES players(id),
  status     VARCHAR(12) DEFAULT 'waiting',
  created_at DATETIME    DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS scores (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  player_id  INTEGER NOT NULL REFERENCES players(id),
  room_code  VARCHAR(8),
  points     INTEGER DEFAULT 0,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_scores_player ON scores(player_id);

CREATE TABLE IF NOT EXISTS match_history (
  id        INTEGER PRIMARY KEY AUTOINCREMENT,
  player_id INTEGER NOT NULL REFERENCES players(id),
  mode      VARCHAR(10) DEFAULT 'solo',
  room_code VARCHAR(8),
  points    INTEGER DEFAULT 0,
  correct   INTEGER DEFAULT 0,
  total     INTEGER DEFAULT 0,
  rank      INTEGER,
  played_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_history_player ON match_history(player_id);
