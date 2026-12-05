import os
from app.themes.theme_registry import THEMES, get_theme, is_valid_theme, DEFAULT_THEME

STATIC = os.path.join(os.path.dirname(__file__), "..", "frontend", "static")


def test_five_themes_registered():
    assert len(THEMES) == 5


def test_theme_assets_exist():
    for t in THEMES.values():
        assert os.path.exists(os.path.join(STATIC, "css", "themes", t["css"]))
        assert os.path.exists(os.path.join(STATIC, "images", "backgrounds", t["background"]))


def test_unknown_theme_falls_back():
    assert get_theme("nope")["key"] == DEFAULT_THEME
    assert not is_valid_theme("nope")


def test_set_theme_api_sets_cookie(client):
    r = client.post("/api/theme", json={"theme": "royal-indigo"})
    assert r.status_code == 200
    assert "vbb_theme=royal-indigo" in r.headers.get("Set-Cookie", "")
    page = client.get("/")
    assert b'data-theme="royal-indigo"' in page.data


def test_set_theme_rejects_invalid(client):
    assert client.post("/api/theme", json={"theme": "bad"}).status_code == 400
