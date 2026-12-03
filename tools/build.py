"""Generate the static support site. Run with Python 3 from any directory."""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://shimingg.github.io/simple-diaryfold-support/"
BRAND = "Simple Diaryfold"
OWNER = "SHIHMING CHIU"
EMAIL = "support669796@gmail.com"
DATE = "2026-12-04"
DEFAULT = "zh-Hant"
LANGUAGES = {
    "ar": "العربية", "bg": "Български", "zh-Hans": "简体中文", "zh-Hant": "繁體中文",
    "hr": "Hrvatski", "da": "Dansk", "nl": "Nederlands", "en": "English", "et": "Eesti",
    "fi": "Suomi", "fr": "Français", "de": "Deutsch", "el": "Ελληνικά", "he": "עברית",
    "hi": "हिन्दी", "id": "Bahasa Indonesia", "ga": "Gaeilge", "it": "Italiano",
    "ja": "日本語", "ko": "한국어", "lv": "Latviešu", "lt": "Lietuvių", "lb": "Lëtzebuergesch",
    "ms": "Bahasa Melayu", "mt": "Malti", "nb": "Norsk bokmål", "pl": "Polski",
    "pt": "Português", "ru": "Русский", "sk": "Slovenčina", "sl": "Slovenščina",
    "es": "Español", "sv": "Svenska", "ta": "தமிழ்", "th": "ไทย", "tr": "Türkçe",
    "uk": "Українська", "vi": "Tiếng Việt",
}
PRIVACY = [
    ("local-data", "local_title", "local"),
    ("backups", "backup_title", "backup"),
    ("deletion", "delete_title", "delete"),
    ("website", "web_title", "web"),
]
SUPPORT = [
    ("writing", "write_q", "write_a"),
    ("transfer", "move_q", "move_a"),
    ("undo", "undo_q", "undo_a"),
    ("troubleshooting", "help_q", "help_a"),
]
KEYS = {"privacy", "support", "language", "contact", "date", "privacy_intro", "faq_intro", "email", "correspondence"}
KEYS.update(key for _, heading, body in PRIVACY + SUPPORT for key in (heading, body))

def path_for(code, page):
    return ("" if code == DEFAULT else code + "/") + page + ".html"

def render(code, page, copy):
    prefix = "" if code == DEFAULT else "../"
    title = copy[page]
    intro = copy["privacy_intro" if page == "privacy" else "faq_intro"]
    nav = " ".join(
        '<a href="' + name + '.html"' + (' aria-current="page"' if name == page else '') + '>'
        + copy[name] + '</a>' for name in ("privacy", "support")
    )
    options = []
    alternatives = []
    for other, native_name in LANGUAGES.items():
        current = ' aria-current="true"' if other == code else ''
        route = path_for(other, page)
        options.append(f'<li><a href="{prefix}{route}" lang="{other}" hreflang="{other}"{current}><bdi>{escape(native_name)}</bdi></a></li>')
        alternatives.append(f'<link rel="alternate" hreflang="{other}" href="{BASE}{route}">')

    anchors, sections = [], []
    for anchor, heading, body in PRIVACY if page == "privacy" else SUPPORT:
        anchors.append(f'<a href="#{anchor}">{copy[heading]}</a>')
        extra = ''
        if anchor == "website":
            extra = (f'<p>{copy["correspondence"]}</p><p class="meta" dir="ltr">'
                     '<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub</a> · '
                     '<a href="https://policies.google.com/privacy">Google</a> · '
                     '<a href="https://www.apple.com/legal/privacy/">Apple</a></p>')
        sections.append(f'<section id="{anchor}"><h2>{copy[heading]}</h2><p>{copy[body]}</p>{extra}</section>')
    contact = copy["contact"]
    anchors.append(f'<a href="#contact">{contact}</a>')
    subject = 'Privacy' if page == 'privacy' else 'Support'
    email = f'<a class="email" href="mailto:{EMAIL}?subject=Simple%20Diaryfold%20{subject}"><bdi>{EMAIL}</bdi></a>'
    extra = f'<p>{copy["email"]}</p>' if page == "support" else f'<p><bdi>{OWNER}</bdi></p>'
    sections.append(f'<section id="contact"><h2>{contact}</h2>{extra}{email}</section>')
    direction = "rtl" if code in {"ar", "he"} else "ltr"
    meta = f'<p class="meta">{copy["date"]} · <time datetime="{DATE}" dir="ltr">{DATE}</time></p>' if page == "privacy" else ''
    return f'''<!doctype html>
<html lang="{code}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · {BRAND}</title>
<meta name="description" content="{intro}">
<link rel="canonical" href="{BASE}{path_for(code, page)}">
<link rel="alternate" hreflang="x-default" href="{BASE}{path_for(DEFAULT, page)}">
{chr(10).join(alternatives)}
<link rel="icon" href="{prefix}assets/diaryfold.png" type="image/png">
<link rel="stylesheet" href="{prefix}assets/site.css">
</head>
<body>
<a class="skip" href="#main">{title}</a>
<header class="mast"><div class="wrap bar">
<a class="brand" href="privacy.html"><img src="{prefix}assets/diaryfold.png" width="38" height="38" alt=""><bdi>{BRAND}</bdi></a>
<nav class="links">{nav}
<details class="picker"><summary>{copy["language"]} · <bdi>{escape(LANGUAGES[code])}</bdi></summary>
<div class="menu"><ul>{''.join(options)}</ul></div></details></nav>
</div></header>
<main class="wrap" id="main" tabindex="-1"><div class="hero"><h1>{title}</h1><p class="lead">{intro}</p>{meta}</div>
<div class="layout"><nav class="contents" aria-label="{title}">{''.join(anchors)}</nav>
<article>{chr(10).join(sections)}</article></div></main>
<footer><div class="wrap bar"><bdi>© {DATE[:4]} {OWNER}</bdi><span>{nav}</span></div></footer>
</body></html>
'''

def build():
    directory = ROOT / "translations"
    actual = {p.stem for p in directory.glob("*.json")}
    if actual != set(LANGUAGES):
        raise ValueError(f"Unexpected translation set: {actual ^ set(LANGUAGES)}")
    for code in LANGUAGES:
        data = json.loads((directory / (code + ".json")).read_text(encoding="utf-8"))
        if set(data) != KEYS or not all(isinstance(v, str) and v.strip() for v in data.values()):
            raise ValueError(f"Invalid translation: {code}")
        copy = {k: escape(v) for k, v in data.items()}
        for page in ("privacy", "support"):
            html = render(code, page, copy)
            dest = ROOT / path_for(code, page)
            dest.parent.mkdir(exist_ok=True)
            dest.write_text(html, encoding="utf-8")
            if page == "privacy":
                (dest.parent / "index.html").write_text(html, encoding="utf-8")

if __name__ == "__main__":
    build()
