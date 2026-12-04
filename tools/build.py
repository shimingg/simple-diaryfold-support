"""Generate the static support site. Run with Python 3 from any directory."""
from html import escape
from pathlib import Path
import json
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://shimingg.github.io/simple-diaryfold-support/"
BRAND = "Simple Diaryfold"
OWNER = "SHIHMING CHIU"
EMAIL = "support669796@gmail.com"
DATE = "2026-12-04"
DEFAULT = "zh-Hant"
# Locale code: (English sort name used by the app, label shown in the menu).
LANGUAGES = {
    "zh-Hant": ("Chinese, Traditional", "繁體中文"),
    "zh-Hans": ("Chinese, Simplified", "简体中文"),
    "en": ("English", "English"),
    "ja": ("Japanese", "日本語"),
    "ko": ("Korean", "한국어"),
    "es": ("Spanish", "Español"),
    "fr": ("French", "Français"),
    "th": ("Thai", "ไทย"),
    "vi": ("Vietnamese", "Tiếng Việt"),
    "id": ("Indonesian", "Bahasa Indonesia"),
    "ms": ("Malay", "Bahasa Melayu"),
    "de": ("German", "Deutsch"),
    "it": ("Italian", "Italiano"),
    "pt": ("Portuguese", "Português"),
    "nl": ("Dutch", "Nederlands"),
    "sv": ("Swedish", "Svenska"),
    "da": ("Danish", "Dansk"),
    "fi": ("Finnish", "Suomi"),
    "pl": ("Polish", "Polski"),
    "ru": ("Russian", "Русский"),
    "uk": ("Ukrainian", "Українська"),
    "tr": ("Turkish", "Türkçe"),
    "ar": ("Arabic", "العربية"),
    "he": ("Hebrew", "עברית"),
    "hi": ("Hindi", "हिन्दी"),
    "nb": ("Norwegian Bokmål", "Norsk bokmål"),
    "el": ("Greek", "Ελληνικά"),
    "bg": ("Bulgarian", "Български"),
    "hr": ("Croatian", "Hrvatski"),
    "sk": ("Slovak", "Slovenčina"),
    "sl": ("Slovenian", "Slovenščina"),
    "et": ("Estonian", "Eesti"),
    "lv": ("Latvian", "Latviešu"),
    "lt": ("Lithuanian", "Lietuvių"),
    "mt": ("Maltese", "Malti"),
    "ga": ("Irish", "Gaeilge"),
    "lb": ("Luxembourgish", "Lëtzebuergesch"),
    "ta": ("Tamil", "தமிழ்"),
    "af": ("Afrikaans", "Afrikaans"),
    "sq": ("Albanian", "Shqip"),
    "am": ("Amharic", "አማርኛ"),
    "hy": ("Armenian", "Հայերեն"),
    "as": ("Assamese", "অসমীয়া"),
    "az": ("Azerbaijani", "Azərbaycanca"),
    "eu": ("Basque", "Euskara"),
    "be": ("Belarusian", "Беларуская"),
    "bn": ("Bangla", "বাংলা"),
    "bs": ("Bosnian", "Bosanski (latinica)"),
    "bs-Cyrl": ("Bosnian (Cyrillic)", "Босански (ћирилица)"),
    "my": ("Burmese", "မြန်မာ"),
    "yue": ("Cantonese", "粵語"),
    "ca": ("Catalan", "Català"),
    "ceb": ("Cebuano", "Cebuano"),
    "cs": ("Czech", "Čeština"),
    "prs": ("Dari", "دری"),
    "arz": ("Egyptian Arabic", "مصري"),
    "fo": ("Faroese", "Føroyskt"),
    "fil": ("Filipino", "Filipino"),
    "gl": ("Galician", "Galego"),
    "ka": ("Georgian", "ქართული"),
    "gu": ("Gujarati", "ગુજરાતી"),
    "ha": ("Hausa", "Hausa"),
    "hu": ("Hungarian", "Magyar"),
    "is": ("Icelandic", "Íslenska"),
    "ig": ("Igbo", "Igbo"),
    "jv": ("Javanese", "Basa Jawa"),
    "kn": ("Kannada", "ಕನ್ನಡ"),
    "kk": ("Kazakh", "Қазақша"),
    "km": ("Khmer", "ខ្មែរ"),
    "ckb": ("Kurdish, Sorani", "کوردیی ناوەندی"),
    "ky": ("Kyrgyz", "Кыргызча"),
    "lo": ("Lao", "ລາວ"),
    "mk": ("Macedonian", "Македонски"),
    "mg": ("Malagasy", "Malagasy"),
    "ml": ("Malayalam", "മലയാളം"),
    "mi": ("Māori", "Māori"),
    "mr": ("Marathi", "मराठी"),
    "mn": ("Mongolian", "Монгол"),
    "ne": ("Nepali", "नेपाली"),
    "nn": ("Norwegian Nynorsk", "Norsk nynorsk"),
    "or": ("Odia", "ଓଡ଼ିଆ"),
    "ps": ("Pashto", "پښتو"),
    "fa": ("Persian", "فارسی"),
    "pa": ("Punjabi", "ਪੰਜਾਬੀ"),
    "ro": ("Romanian", "Română"),
    "gd": ("Scottish Gaelic", "Gàidhlig"),
    "sr": ("Serbian", "Српски (ћирилица)"),
    "sr-Latn": ("Serbian (Latin)", "Srpski (latinica)"),
    "si": ("Sinhala", "සිංහල"),
    "so": ("Somali", "Soomaali"),
    "sw": ("Swahili", "Kiswahili"),
    "te": ("Telugu", "తెలుగు"),
    "ur": ("Urdu", "اردو"),
    "uz": ("Uzbek", "O‘zbekcha"),
    "cy": ("Welsh", "Cymraeg"),
    "xh": ("Xhosa", "IsiXhosa"),
    "yo": ("Yoruba", "Yorùbá"),
    "zu": ("Zulu", "IsiZulu"),
}
RTL_LANGUAGES = {"ar", "arz", "ckb", "fa", "he", "prs", "ps", "ur"}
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
KEYS.update({
    "skip", "toc", "faq_heading", "contact_heading", "contact_intro", "email_button",
    "developer", "effective", "apple_privacy", "start_label", "start_value",
    "sync_label", "sync_value", "data_label", "data_value", "email_note", "email_warning",
})
KEYS.update(key for _, heading, body in PRIVACY + SUPPORT for key in (heading, body))

def language_sort_key(code):
    english_name, _ = LANGUAGES[code]
    letters = unicodedata.normalize("NFD", english_name.casefold())
    return "".join(ch for ch in letters if not unicodedata.combining(ch)), code

MENU_ORDER = sorted(LANGUAGES, key=language_sort_key)

def path_for(code, page):
    return ("" if code == DEFAULT else code + "/") + page + ".html"

def privacy_content(copy):
    cards = "".join(
        f'<div class="summary-card"><span>{copy[key + "_label"]}</span>'
        f'<strong>{copy[key + "_value"]}</strong></div>'
        for key in ("start", "sync", "data")
    )
    anchors = []
    sections = []
    for number, (anchor, heading, body) in enumerate(PRIVACY, start=1):
        label = f'{number}. {copy[heading]}'
        anchors.append(f'<a href="#{anchor}">{label}</a>')
        text = f'<p>{copy[body]}</p>'
        if anchor == "website":
            text += (f'<p>{copy["correspondence"]}</p><p dir="ltr">'
                     '<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noreferrer">GitHub</a> · '
                     '<a href="https://policies.google.com/privacy" rel="noreferrer">Google</a></p>')
        sections.append(f'<section id="{anchor}"><h2>{label}</h2>{text}</section>')

    return f'''<div class="summary-grid">{''.join(cards)}</div>
<div class="layout">
<nav class="toc" aria-label="{copy["toc"]}"><div class="toc-title">{copy["toc"]}</div>{''.join(anchors)}</nav>
<article>
{chr(10).join(sections)}
<dl class="policy-contact" id="contact">
<dt>{copy["developer"]}</dt><dd><bdi>{OWNER}</bdi></dd>
<dt>{copy["contact_heading"]}</dt><dd><a href="mailto:{EMAIL}?subject=Simple%20Diaryfold%20Privacy">{EMAIL}</a></dd>
<dt>{copy["effective"]}</dt><dd><bdi><time datetime="{DATE}">{DATE}</time></bdi></dd>
</dl>
<p><a href="https://www.apple.com/legal/privacy/" rel="noreferrer">{copy["apple_privacy"]}</a> · <a href="support.html">{copy["contact_heading"]}</a></p>
</article></div>'''


def support_content(copy):
    questions = [
        f'<details id="{anchor}"><summary>{copy[question]}</summary>'
        f'<div class="answer"><p>{copy[answer]}</p></div></details>'
        for anchor, question, answer in SUPPORT
    ]
    return f'''<div class="support-layout">
<div><h2>{copy["faq_heading"]}</h2><div class="faq">{chr(10).join(questions)}</div></div>
<aside class="panel contact" id="contact">
<h2>{copy["contact_heading"]}</h2><p>{copy["contact_intro"]}</p>
<a class="button" href="mailto:{EMAIL}?subject=Simple%20Diaryfold%20Support">{copy["email_button"]}</a>
<p class="email"><bdi>{EMAIL}</bdi></p>
<div class="note"><p>{copy["email_note"]}</p></div><p class="small">{copy["email_warning"]}</p>
</aside></div>'''


def render(code, page, copy):
    prefix = "" if code == DEFAULT else "../"
    title = copy[page]
    intro = copy["privacy_intro" if page == "privacy" else "faq_intro"]
    nav = "".join(
        '<a href="' + name + '.html"' + (' aria-current="page"' if name == page else '') + '>'
        + copy[name] + '</a>' for name in ("privacy", "support")
    )
    options = []
    alternatives = [f'<link rel="alternate" hreflang="{other}" href="{BASE}{path_for(other, page)}">' for other in LANGUAGES]
    for other in MENU_ORDER:
        _, native_name = LANGUAGES[other]
        current = ' aria-current="true"' if other == code else ''
        route = path_for(other, page)
        options.append(f'<a href="{prefix}{route}" lang="{other}" hreflang="{other}"{current}><bdi>{escape(native_name)}</bdi></a>')
    direction = "rtl" if code in RTL_LANGUAGES else "ltr"
    content = privacy_content(copy) if page == "privacy" else support_content(copy)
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
<link rel="stylesheet" href="{prefix}assets/site.css?v=2">
</head>
<body>
<a class="skip" href="#main">{copy["skip"]}</a>
<header><div class="wrap header-inner">
<a class="brand" href="privacy.html"><img src="{prefix}assets/diaryfold.png" alt="" width="44" height="44"><bdi>{BRAND}</bdi></a>
<div class="header-links"><nav class="document-links">{nav}</nav>
<details class="language-menu"><summary>{copy["language"]} · <bdi>{escape(LANGUAGES[code][1])}</bdi></summary>
<nav class="language-options" aria-label="{copy["language"]}">{''.join(options)}</nav>
</details></div></div></header>
<main class="wrap" id="main" tabindex="-1">
<div class="hero"><div class="eyebrow">{BRAND}</div><h1>{title}</h1><p class="lead">{intro}</p></div>
{content}
</main>
<footer><div class="wrap footer-inner"><bdi>{BRAND}</bdi><nav class="footer-links">{nav}</nav></div></footer>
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
