"""Server-side registry of available colour themes."""

DEFAULT_THEME = "village-sunrise"

THEMES = {
    "village-sunrise": {
        "key": "village-sunrise",
        "name": "Village Sunrise",
        "emoji": "🌅",
        "tagline": "Warm golden morning over the huts",
        "css": "village-sunrise.css",
        "background": "sunrise-village.svg",
        "swatch": ["#ffd7a0", "#5df711", "#e4572e"],
    },
    "village-midnight": {
        "key": "village-midnight",
        "name": "Village Midnight",
        "emoji": "🌙",
        "tagline": "Starry night, glowing windows",
        "css": "village-midnight.css",
        "background": "midnight-village.svg",
        "swatch": ["#0b1230", "#174ff8", "#d2dffd"],
    },
    "harvest-festival": {
        "key": "harvest-festival",
        "name": "Harvest Festival",
        "emoji": "🎃",  
        "tagline": "Autumn oranges and festival lanterns",
        "css": "harvest-festival.css",
        "background": "harvest-festival.svg",
        "swatch": ["#ffb347", "#d9480f", "#f59f00"],
    },
    "monsoon-green": {
        "key": "monsoon-green",
        "name": "Monsoon Green",
        "emoji": "🌧️",
        "tagline": "Fresh rain, lush green fields",
        "css": "monsoon-green.css",
        "background": "monsoon-green.svg",
        "swatch": ["#b8e6cf", "#1f9d68", "#2b8aa3"],
    },
    "royal-indigo": {
        "key": "royal-indigo",
        "name": "Royal Indigo",
        "emoji": "👑",
        "tagline": "Deep royal purple with golden sparkle",
        "css": "royal-indigo.css",
        "background": "royal-indigo.svg",
        "swatch": ["#2b1666", "#a78bfa", "#f9c74f"],
    },
        "sakura-pink": {
        "key": "sakura-pink", "name": "Sakura Pink", "emoji": "🌸",
        "tagline": "Soft pink blossoms at dawn",
        "css": "sakura-pink.css", "background": "sunrise-village.svg",
        "swatch": ["#ffc2d9", "#e64980", "#be4bdb"],
    },
    "ocean-blue": {
        "key": "ocean-blue", "name": "Ocean Blue", "emoji": "🌊",
        "tagline": "Cool sky blue and sea breeze",
        "css": "ocean-blue.css", "background": "monsoon-green.svg",
        "swatch": ["#74c0fc", "#1c7ed6", "#15aabf"],
    },
    "lavender-dusk": {
        "key": "lavender-dusk", "name": "Lavender Dusk", "emoji": "🔮",
        "tagline": "Magical purple-pink twilight",
        "css": "lavender-dusk.css", "background": "midnight-village.svg",
        "swatch": ["#2a1654", "#e599f7", "#ffd43b"],
    },
    "golden-sand": {
        "key": "golden-sand", "name": "Golden Sand", "emoji": "🏜️",
        "tagline": "Warm golden sunshine",
        "css": "golden-sand.css", "background": "harvest-festival.svg",
        "swatch": ["#ffd8a8", "#e8a317", "#c2410c"],
    },
}


def get_theme(key):
    return THEMES.get(key) or THEMES[DEFAULT_THEME]


def is_valid_theme(key):
    return key in THEMES
