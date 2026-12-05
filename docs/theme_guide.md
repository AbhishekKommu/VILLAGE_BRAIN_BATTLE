# Theme Guide

Each theme is a CSS pack plus an SVG scene.

## Included themes
`village-sunrise`, `village-midnight`, `harvest-festival`, `monsoon-green`, `royal-indigo`

## How themes work
1. `app/themes/theme_registry.py` lists every theme (name, emoji, swatch colours, css file, background file).
2. `base.html` loads `css/themes/<theme>.css` in a `<link id="theme-css">` after the default styles.
3. A theme overrides CSS custom properties (`--bg-gradient`, `--surface`, `--text`, `--primary`, `--accent`, ...) and sets `body::before { background-image }` to its SVG scene.
4. `js/theme-manager.js` swaps the stylesheet instantly, stores the choice in `localStorage`, and calls `POST /api/theme` to save it in a cookie and on the player's account.

## Add a new theme
1. Copy `frontend/static/css/themes/village-sunrise.css` to `my-theme.css` and change the variables.
2. Add an SVG (1600x900 works well) to `frontend/static/images/backgrounds/` and point `body::before` at it.
3. Add an entry to `THEMES` in `theme_registry.py`.
4. Done. It appears in the navbar menu, home gallery and profile page automatically.

## Variables reference
| Variable | Purpose |
|----------|---------|
| `--bg-gradient` | Page background behind the SVG scene |
| `--surface`, `--surface-2` | Card and input backgrounds |
| `--text`, `--muted` | Text colours |
| `--primary`, `--primary-contrast` | Buttons, highlights and the text on them |
| `--accent` | Secondary highlight |
| `--success`, `--danger` | Correct / wrong answers |
| `--border`, `--shadow`, `--nav-bg` | Chrome styling |
