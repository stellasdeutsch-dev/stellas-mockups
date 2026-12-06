"""Собирает сайт для оценки мокапов Stellas: главная, страница на каждый мокап, итоги, лендинг.

Запуск: python3 build.py  (картинки уже лежат в img/)
"""
import json
import os
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
DEMO = "https://stellasdeutsch-dev.github.io/stellas-demo/"
FIGMA = "https://www.figma.com/design/81FAl9NwIT5gjdGB7X6MCy/mockups"

SCREEN = {
    "a-main": "A0–A2: главная", "b-main": "B1–C1: главная",
    "a-main-2": "A0–A2: главная, ниже", "b-main-2": "B1–C1: главная, ниже",
    "a-main-srs": "A0–A2: система повторений", "b-main-srs": "B1–C1: система повторений",
    "a-grammar": "A0–A2: грамматика", "b-grammar": "B1–C1: грамматика",
    "a-lex": "A0–A2: лексика", "b-lex": "B1–C1: лексика",
    "a-newlex": "A0–A2: новая лексика", "b-newlex": "B1–C1: новая лексика",
    "a-roadmap": "A0–A2: дорожная карта", "b-roadmap": "B1–C1: дорожная карта",
    "a-exam": "A0–A2: экзамен", "b-exam": "B1–C1: экзамен",
    "a-reading": "A0–A2: чтение", "b-words": "B1–C1: слова",
}

PHONES = {1: "1 телефон", 2: "2 телефона", 3: "3 телефона", 4: "4 телефона"}
X = {
    1: [["plan"], ["progress"], ["grammar"], ["review"], ["roadmap"]],
    2: [["plan", "progress"], ["grammar", "review"], ["roadmap", "lexicon"], ["level-test", "start"], ["exercise", "profile"]],
    3: [["plan", "progress", "grammar"], ["roadmap", "lexicon", "level-test", "start"], ["level-test", "start", "exercise"],
        ["profile", "games", "library"], ["plan", "progress", "grammar"]],
    4: [["plan", "progress", "grammar", "review"], ["roadmap", "lexicon", "level-test", "start"],
        ["exercise", "profile", "games", "library"], ["plan", "progress", "grammar", "review"],
        ["roadmap", "lexicon", "level-test", "start"]],
}

MOCKUPS = []
for n in (1, 2, 3, 4):
    for i, screens in enumerate(X[n], 1):
        MOCKUPS.append({"slug": f"iphone-x{n}-{i}", "device": "iphone",
                        "title": f"iPhone · {PHONES[n]} · вариант {i}", "screens": screens,
                        "figma": f"iphone / Iphone - x{n} · Stellas / Shot {i}"})
MOCKUPS += [
    {"slug": "iphone16plus", "device": "iphone", "title": "iPhone 16 Plus · тёмный и светлый фон", "screens": ["plan", "progress"], "figma": "iphone / iPhone 16 Plus Lineup · Stellas"},
    {"slug": "iphone16", "device": "iphone", "title": "iPhone 16 · тёмный и светлый фон", "screens": ["grammar", "review"], "figma": "iphone / iPhone 16 Lineup · Stellas"},
    {"slug": "ipad-1", "device": "ipad", "title": "iPad Pro · горизонтально", "screens": ["plan"], "figma": "ipad / iPad Pro · Stellas"},
    {"slug": "ipad-2", "device": "ipad", "title": "iPad Pro · вертикально", "screens": ["progress"], "figma": "ipad / iPad Pro · Stellas"},
    {"slug": "ipad-3", "device": "ipad", "title": "iPad Pro · два вертикальных", "screens": ["grammar", "review"], "figma": "ipad / iPad Pro · Stellas"},
    {"slug": "ipad-4", "device": "ipad", "title": "iPad Pro · крупно, горизонтально", "screens": ["roadmap"], "figma": "ipad / iPad Pro · Stellas"},
    {"slug": "ipad-5", "device": "ipad", "title": "iPad Pro · крупно, вертикально", "screens": ["lexicon"], "figma": "ipad / iPad Pro · Stellas"},
    {"slug": "ipad-6", "device": "ipad", "title": "iPad Pro · горизонтальный и вертикальный", "screens": ["plan", "progress"], "figma": "ipad / iPad Pro · Stellas"},
    {"slug": "ipad-combo", "device": "ipad", "title": "iPad Pro · четыре планшета", "screens": ["grammar", "review", "roadmap", "lexicon"], "figma": "ipad / iPad Pro - Combo · Stellas"},
    {"slug": "ipadpro-land", "device": "ipad", "title": "iPad Pro 12.9 · горизонтально, с тенью", "screens": ["plan"], "figma": "ipad / iPad Pro (landscape) · Stellas"},
    {"slug": "ipadpro-port", "device": "ipad", "title": "iPad Pro 12.9 · вертикально, с тенью", "screens": ["progress"], "figma": "ipad / iPad Pro (portrait) · Stellas"},
    {"slug": "ipadmini-port", "device": "ipad", "title": "iPad mini · вертикально", "screens": ["grammar"], "figma": "ipad / iPad Mini (portrait) · Stellas"},
    {"slug": "ipadmini-land", "device": "ipad", "title": "iPad mini · горизонтально", "screens": ["review"], "figma": "ipad / iPad Mini (landscape) · Stellas"},
    {"slug": "mac-tilt", "device": "mac", "title": "MacBook Pro · в наклоне", "screens": ["plan"], "figma": "macbook / MacBook · Stellas"},
    {"slug": "mac-scene", "device": "mac", "title": "MacBook Air · анфас на светлом фоне", "screens": ["progress"], "figma": "macbook / Scene · Stellas"},
    {"slug": "mac-front", "device": "mac", "title": "MacBook Pro · анфас без фона", "screens": ["review"], "figma": "macbook / Macbook · Stellas"},
    {"slug": "mac-air-dark", "device": "mac", "title": "MacBook Air · тёмный фон", "screens": ["roadmap"], "figma": "macbook / Macbook Air - Dark Background · Stellas"},
    {"slug": "mac-air-light", "device": "mac", "title": "MacBook Air · светлый фон", "screens": ["lexicon"], "figma": "macbook / Macbook Air - Light Background · Stellas"},
    {"slug": "mac-pro-light", "device": "mac", "title": "MacBook Pro · светлый фон", "screens": ["plan"], "figma": "macbook / Macbook Pro - Light Background · Stellas"},
    {"slug": "mac-pro-dark", "device": "mac", "title": "MacBook Pro · тёмный фон", "screens": ["progress"], "figma": "macbook / Macbook Pro - Dark Background · Stellas"},
    {"slug": "ipad-air-2020", "device": "ipad", "title": "iPad Air 2020 · пять цветов", "screens": [], "figma": "ipad / iPad Air (2020) · Stellas"},
    {"slug": "ipad-air-2022", "device": "ipad", "title": "iPad Air 2022 · пять цветов", "screens": [], "figma": "ipad / iPad Air (2022) · Stellas"},
    {"slug": "ipad-air-2025", "device": "ipad", "title": "iPad Air 2025 · четыре цвета", "screens": [], "figma": "ipad / iPad Air (2025) · Stellas"},
    {"slug": "ipad-air-flat", "device": "ipad", "title": "iPad Air · плоский и контурный", "screens": [], "figma": "ipad / iPad Air Flat & Outline · Stellas"},
    {"slug": "ipad-set", "device": "ipad", "title": "iPad · набор компонентов", "screens": [], "figma": "ipad / iPad · Stellas"},
    {"slug": "ipad-screens", "device": "ipad", "title": "iPad · экраны 1366 и 1024", "screens": [], "figma": "ipad / ipad screen · Stellas"},
    {"slug": "mac-air-m2", "device": "mac", "title": "MacBook Air M2 · четыре цвета", "screens": [], "figma": "macbook / MacBook Air M2 · Stellas"},
    {"slug": "mac-air-m3", "device": "mac", "title": "MacBook Air M3 · четыре цвета", "screens": [], "figma": "macbook / MacBook Air M3 · Stellas"},
    {"slug": "mac-air-m4", "device": "mac", "title": "MacBook Air M4 · четыре цвета", "screens": [], "figma": "macbook / MacBook Air M4 · Stellas"},
]
DEVICE = {"iphone": "iPhone", "ipad": "iPad", "mac": "MacBook"}
# Какие страницы Notion Stellas стоят на экранах каждого мокапа
NOTION_SCREENS = {"iphone-x1-1": ["a-main"], "iphone-x1-2": ["b-grammar"], "iphone-x1-3": ["a-lex"], "iphone-x1-4": ["b-main-2"], "iphone-x1-5": ["a-roadmap"], "iphone-x2-1": ["b-main-2", "a-roadmap"], "iphone-x2-2": ["b-newlex", "a-grammar"], "iphone-x2-3": ["b-main", "a-exam"], "iphone-x2-4": ["b-lex", "a-main-srs"], "iphone-x2-5": ["b-roadmap", "a-newlex"], "iphone-x3-1": ["a-grammar", "b-main", "a-exam"], "iphone-x3-2": ["b-lex", "a-main-srs", "b-roadmap", "a-newlex"], "iphone-x3-3": ["b-exam", "a-main-2", "b-words"], "iphone-x3-4": ["a-reading", "b-main-srs", "a-main"], "iphone-x3-5": ["b-grammar", "a-lex", "b-main-2"], "iphone-x4-1": ["b-lex", "a-main-srs", "b-roadmap", "a-newlex"], "iphone-x4-2": ["b-exam", "a-main-2", "b-words", "a-reading"], "iphone-x4-3": ["b-main-srs", "a-main", "b-grammar", "a-lex"], "iphone-x4-4": ["b-main-2", "a-roadmap", "b-newlex", "a-grammar"], "iphone-x4-5": ["b-main", "a-exam", "b-lex", "a-main-srs"], "iphone16plus": ["a-main", "b-grammar"], "iphone16": ["b-main", "a-lex"], "ipad-1": ["a-roadmap"], "ipad-2": ["a-main"], "ipad-3": ["a-roadmap", "b-newlex"], "ipad-4": ["b-main"], "ipad-5": ["b-grammar"], "ipad-6": ["a-newlex", "a-lex"], "ipad-combo": ["b-roadmap", "b-lex", "b-main"], "ipadpro-land": ["a-grammar"], "ipadpro-port": ["a-grammar"], "ipadmini-port": ["a-grammar"], "ipadmini-land": ["b-roadmap"], "mac-tilt": ["a-main"], "mac-scene": ["a-main"], "mac-front": ["b-main"], "mac-air-dark": ["a-grammar"], "mac-air-light": ["b-roadmap"], "mac-pro-light": ["b-main"], "mac-pro-dark": ["a-lex"], "ipad-air-2020": ["a-main", "b-grammar", "a-lex", "b-main", "a-roadmap"], "ipad-air-2022": ["b-main", "a-roadmap", "b-newlex", "a-grammar", "b-lex"], "ipad-air-flat": ["a-grammar", "b-lex"], "ipad-air-2025": ["a-newlex", "a-main", "b-grammar", "a-lex"], "ipad-set": ["b-roadmap", "b-lex", "a-grammar", "b-grammar", "a-lex"], "ipad-screens": ["a-roadmap", "a-main"], "mac-air-m4": ["a-main", "b-grammar", "a-roadmap", "b-main"], "mac-air-m2": ["b-main", "a-grammar", "b-roadmap", "a-lex"], "mac-air-m3": ["a-lex", "b-lex", "a-newlex", "a-main"]}
for _m in MOCKUPS:
    _m["screens"] = NOTION_SCREENS[_m["slug"]]
for _m in MOCKUPS:
    _m["title"] = _m["title"].replace(" · ", "\u00a0· ")

# Свои иконки (простые контуры, один стиль на весь сайт)
ICON = {
    "grid": '<path d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"/>',
    "page": '<path d="M4 5h16v14H4z"/><path d="M4 9h16"/><path d="M8 13h5M8 16h8"/>',
    "chart": '<path d="M5 19V9M12 19V5M19 19v-7"/><path d="M3 19h18"/>',
    "left": '<path d="M15 5l-7 7 7 7"/>',
    "right": '<path d="M9 5l7 7-7 7"/>',
    "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    "tablet": '<rect x="4.5" y="2.5" width="15" height="19" rx="2"/><path d="M11 18.5h2"/>',
    "laptop": '<rect x="5" y="5" width="14" height="10" rx="1.5"/><path d="M2.5 18.5h19"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "maybe": '<path d="M9.2 9a3 3 0 1 1 3.8 2.9c-.6.2-1 .8-1 1.4v.7"/><path d="M12 17.5v.5"/>',
    "no": '<path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/>',
    "download": '<path d="M12 4v11M7.5 10.5L12 15l4.5-4.5"/><path d="M5 19.5h14"/>',
    "copy": '<rect x="8.5" y="8.5" width="11" height="11" rx="2"/><path d="M15.5 8.5V6a1.5 1.5 0 0 0-1.5-1.5H6A1.5 1.5 0 0 0 4.5 6v8A1.5 1.5 0 0 0 6 15.5h2.5"/>',
    "reset": '<path d="M4.5 12a7.5 7.5 0 1 0 2.2-5.3"/><path d="M4.5 4.5v4h4"/>',
    "figma": '<path d="M9 3h3v6H9a3 3 0 0 1 0-6zM12 3h3a3 3 0 0 1 0 6h-3zM9 9h3v6H9a3 3 0 0 1 0-6zM15 9a3 3 0 1 1 0 6 3 3 0 0 1 0-6zM9 15h3v3a3 3 0 1 1-3-3z"/>',
    "play": '<path d="M8 5.5v13l10-6.5z"/>',
    "route": '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h7a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h7"/>',
    "cards": '<rect x="3.5" y="7" width="12" height="13" rx="2"/><path d="M8 4h10.5a2 2 0 0 1 2 2v11"/>',
    "book": '<path d="M12 6.5C10 5 7 4.5 4 5v13c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5V5c-3-.5-6 0-8 1.5z"/><path d="M12 6.5v13"/>',
    "calendar": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/><path d="M8.5 14.5l2 2 4-4"/>',
    "star": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.9l-5.2 2.8 1-5.9L3.5 9.7l5.9-.8z"/>',
}


def icon(name, cls="i"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>')


DEV_ICON = {"iphone": "phone", "ipad": "tablet", "mac": "laptop"}


def head(title, depth, extra=""):
    p = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}style.css">
{extra}
</head>
"""


def topbar(depth, current):
    p = "../" * depth
    links = [("index.html", "Все мокапы", "grid"), ("landing.html", "Лендинг", "page"), ("results.html", "Итоги", "chart")]
    items = "".join(
        f'<a class="nav-link{" is-current" if key == current else ""}" href="{p}{href}"'
        f'{" aria-current=page" if key == current else ""}>{icon(ic)}<span>{label}</span></a>'
        for (href, label, ic), key in zip(links, ["index", "landing", "results"]))
    return f"""<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="{p}index.html"><span class="brand-mark">S</span><span>Stellas · мокапы</span></a>
    <nav class="nav" aria-label="Разделы">{items}</nav>
  </div>
</header>
"""


def foot(depth):
    p = "../" * depth
    return f"""<footer class="foot">
  <div class="wrap foot-in">
    <span>Скриншоты: страницы Notion Stellas, снятые под размер каждого устройства. Мокапы: <a href="{FIGMA}">файл Figma</a>.</span>
    <span>Оценки сохраняются только в этом браузере.</span>
  </div>
</footer>
<script src="{p}data.js"></script>
<script src="{p}app.js"></script>
</body>
</html>
"""


def screens_list(m):
    return ", ".join(SCREEN[s] for s in m["screens"])


def card(m, depth=0):
    p = "../" * depth
    return f"""<a class="card" href="{p}m/{m['slug']}.html" data-device="{m['device']}" data-slug="{m['slug']}">
  <span class="card-img"><img src="{p}img/{m['slug']}_stellas.webp" alt="{escape(m['title'])}" loading="lazy" decoding="async"></span>
  <span class="card-body">
    <span class="card-dev">{icon(DEV_ICON[m['device']])}{DEVICE[m['device']]}</span>
    <span class="card-title">{escape(m['title'])}</span>
    <span class="card-meta"><span class="stars-mini" data-stars></span><span class="verdict-badge" data-verdict></span></span>
  </span>
</a>"""


def build_index():
    counts = {d: sum(1 for m in MOCKUPS if m["device"] == d) for d in DEVICE}
    tabs = [("all", f"Все · {len(MOCKUPS)}", "grid")] + [(d, f"{DEVICE[d]} · {counts[d]}", DEV_ICON[d]) for d in DEVICE]
    tabs += [("unrated", "Без оценки", "star")]
    tab_html = "".join(
        f'<button class="chip{" is-on" if k == "all" else ""}" type="button" data-filter="{k}" aria-pressed="{str(k == "all").lower()}">{icon(ic)}<span>{label}</span></button>'
        for k, label, ic in tabs)
    cards = "\n".join(card(m) for m in MOCKUPS)
    html = head("Мокапы Stellas: оценка", 0) + '<body data-page="index">\n' + topbar(0, "index") + f"""
<main class="wrap">
  <section class="intro">
    <h1>Мокапы Stellas</h1>
    <p class="lead">{len(MOCKUPS)} мокапов из файла Figma, заполненных скриншотами Notion Stellas. Открой мокап, сравни с оригиналом, посмотри, как он встанет на лендинг, и поставь оценку.</p>
    <div class="progress-box">
      <div class="progress-text"><b data-rated>0</b> из {len(MOCKUPS)} оценено</div>
      <div class="bar"><span data-bar></span></div>
      <div class="intro-actions">
        <a class="btn btn-primary" href="m/{MOCKUPS[0]['slug']}.html" data-next-unrated>{icon('play')}<span>Начать оценку</span></a>
        <a class="btn" href="landing.html">{icon('page')}<span>Лендинг с мокапами</span></a>
      </div>
    </div>
  </section>
  <div class="chips" role="group" aria-label="Фильтр">{tab_html}</div>
  <section class="grid" data-grid>
{cards}
  </section>
  <p class="empty" data-empty hidden>Здесь пусто: всё уже оценено.</p>
</main>
""" + foot(0)
    open(os.path.join(ROOT, "index.html"), "w").write(html)


def landing_hero(m, depth):
    p = "../" * depth
    return f"""<div class="mini-landing">
  <div class="ml-top"><span class="brand-mark">S</span><span class="ml-name">Stellas</span><span class="ml-btn">Войти</span></div>
  <div class="ml-hero">
    <div class="ml-text">
      <p class="ml-title">Немецкий по плану на каждый день</p>
      <p class="ml-sub">План на неделю, грамматика по уровням, карточки слов и дорожная карта в одном месте.</p>
      <span class="ml-cta">Попробовать</span>
    </div>
    <div class="ml-img"><img src="{p}img/{m['slug']}_stellas.webp" alt="" loading="lazy" decoding="async"></div>
  </div>
</div>"""


def build_mockup_pages():
    os.makedirs(os.path.join(ROOT, "m"), exist_ok=True)
    n = len(MOCKUPS)
    for idx, m in enumerate(MOCKUPS):
        prev_m = MOCKUPS[(idx - 1) % n]
        next_m = MOCKUPS[(idx + 1) % n]
        stars = "".join(
            f'<button class="star" type="button" data-star="{k}" aria-label="{k} из 5">{icon("star")}</button>'
            for k in range(1, 6))
        verdicts = [("yes", "Беру на лендинг", "check"), ("maybe", "Может быть", "maybe"), ("no", "Не подходит", "no")]
        vhtml = "".join(
            f'<button class="chip verdict v-{k}" type="button" data-verdict-btn="{k}" aria-pressed="false">{icon(ic)}<span>{label}</span></button>'
            for k, label, ic in verdicts)
        html = head(f"{m['title']} · мокапы Stellas", 1) + f'<body data-page="mockup" data-slug="{m["slug"]}">\n' + topbar(1, "") + f"""
<main class="wrap">
  <div class="crumbs">
    <a href="../index.html">{icon('grid')}<span>Все мокапы</span></a>
    <span class="count">{idx + 1} из {n}</span>
  </div>
  <h1 class="m-title">{escape(m['title'])}</h1>
  <p class="m-meta">{icon(DEV_ICON[m['device']])}<span>Экраны: {screens_list(m)}</span></p>

  <section class="compare">
    <figure class="fig">
      <figcaption>Оригинал</figcaption>
      <div class="fig-img"><img src="../img/{m['slug']}_original.webp" alt="Оригинал мокапа: {escape(m['title'])}" decoding="async"></div>
    </figure>
    <figure class="fig">
      <figcaption>Со Stellas</figcaption>
      <div class="fig-img"><img src="../img/{m['slug']}_stellas.webp" alt="Мокап со Stellas: {escape(m['title'])}" decoding="async"></div>
    </figure>
  </section>

  <section class="rate" aria-label="Оценка">
    <div class="rate-row">
      <div class="stars" role="group" aria-label="Оценка от 1 до 5">{stars}</div>
      <span class="rate-hint" data-rate-hint>Поставь оценку</span>
    </div>
    <div class="chips verdicts" role="group" aria-label="Решение">{vhtml}</div>
    <label class="note-label" for="note">Комментарий</label>
    <textarea id="note" class="note" rows="2" placeholder="Что нравится, что поправить" data-note></textarea>
    <p class="saved" data-saved aria-live="polite"></p>
  </section>

  <section class="on-landing">
    <h2>Как выглядит на лендинге</h2>
    {landing_hero(m, 1)}
  </section>

  <p class="figma-path">{icon('figma')}<span>В Figma: {escape(m['figma'])}</span></p>

  <nav class="pager" aria-label="Соседние мокапы">
    <a class="btn" href="{prev_m['slug']}.html" data-prev>{icon('left')}<span>Предыдущий</span></a>
    <a class="btn btn-primary" href="{next_m['slug']}.html" data-next>{icon('right')}<span>Следующий</span></a>
  </nav>
  <p class="keys">Клавиши: ← → листать, 1–5 оценка.</p>
</main>
""" + foot(1)
        open(os.path.join(ROOT, "m", f"{m['slug']}.html"), "w").write(html)


def build_results():
    html = head("Итоги оценки · мокапы Stellas", 0) + '<body data-page="results">\n' + topbar(0, "results") + f"""
<main class="wrap">
  <section class="intro">
    <h1>Итоги</h1>
    <p class="lead">Мокапы отсортированы по оценке. Сначала те, что ты берёшь на лендинг.</p>
    <div class="intro-actions">
      <button class="btn btn-primary" type="button" data-copy>{icon('copy')}<span>Скопировать итоги</span></button>
      <button class="btn" type="button" data-download>{icon('download')}<span>Скачать JSON</span></button>
      <button class="btn btn-quiet" type="button" data-reset>{icon('reset')}<span>Сбросить оценки</span></button>
    </div>
    <p class="saved" data-saved aria-live="polite"></p>
  </section>
  <section class="summary" data-summary></section>
  <section class="res-list" data-results></section>
</main>
""" + foot(0)
    open(os.path.join(ROOT, "results.html"), "w").write(html)


def build_landing():
    def img(slug, alt, cls=""):
        return f'<img class="{cls}" src="img/{slug}_stellas.webp" alt="{escape(alt)}" decoding="async" loading="lazy">'

    features = [
        ("calendar", "План на неделю", "Выбираешь, сколько дней в неделю заниматься, и видишь, что учить сегодня."),
        ("book", "Грамматика по уровням", "Темы от A1 до C1 с поиском и отметкой, где ты остановился."),
        ("cards", "Карточки слов", "Повторение слов: карточки, заучивание, проверка и пары."),
        ("route", "Дорожная карта", "Уровни и этапы по неделям, в конце уровня контрольная точка."),
    ]
    feat = "".join(f"""<article class="feat">
      <span class="feat-ic">{icon(ic)}</span>
      <h3>{t}</h3>
      <p>{d}</p>
    </article>""" for ic, t, d in features)
    html = head("Stellas: превью лендинга с мокапами", 0) + '<body data-page="landing" class="landing">\n' + topbar(0, "landing") + f"""
<main>
  <section class="l-hero">
    <div class="wrap l-hero-in">
      <div class="l-hero-text">
        <h1>Немецкий по плану на каждый день</h1>
        <p class="lead">Stellas собирает план, грамматику, слова и дорожную карту в одном приложении. Открываешь и сразу видишь, что учить сегодня.</p>
        <div class="intro-actions">
          <a class="btn btn-primary btn-lg" href="{DEMO}">{icon('play')}<span>Открыть демо</span></a>
          <a class="btn btn-lg" href="#screens">{icon('phone')}<span>Смотреть экраны</span></a>
        </div>
      </div>
      <div class="l-hero-img">{img('iphone-x3-1', 'Три экрана Stellas на iPhone: план, прогресс и грамматика')}</div>
    </div>
  </section>

  <section class="l-sec">
    <div class="wrap">
      <h2>Что внутри</h2>
      <div class="feats">{feat}</div>
    </div>
  </section>

  <section class="l-sec l-split">
    <div class="wrap l-split-in">
      <div class="l-split-img">{img('mac-tilt', 'Stellas на MacBook: план недели')}</div>
      <div class="l-split-text">
        <h2>За ноутбуком: весь план на одном экране</h2>
        <p>Неделя, этапы и следующая тема видны сразу. Слева меню разделов, справа то, чем ты занят сейчас.</p>
      </div>
    </div>
  </section>

  <section class="l-sec l-split l-split-rev" id="screens">
    <div class="wrap l-split-in">
      <div class="l-split-img">{img('iphone-x2-2', 'Грамматика и карточки слов на iPhone')}</div>
      <div class="l-split-text">
        <h2>В телефоне: пять минут в дороге</h2>
        <p>Повторить слова или пройти одну тему можно в метро. Прогресс сохраняется, и в следующий раз продолжаешь с того же места.</p>
      </div>
    </div>
  </section>

  <section class="l-sec l-split">
    <div class="wrap l-split-in">
      <div class="l-split-img">{img('ipad-6', 'Stellas на iPad: план и прогресс')}</div>
      <div class="l-split-text">
        <h2>На планшете: как тетрадь</h2>
        <p>Удобно разбирать грамматику и смотреть свой прогресс в горизонтальном и вертикальном виде.</p>
      </div>
    </div>
  </section>

  <section class="l-sec">
    <div class="wrap">
      <h2>Все экраны</h2>
      <div class="l-wide">{img('iphone-x4-3', 'Четыре экрана Stellas: упражнение, профиль, игры и подборка')}</div>
    </div>
  </section>

  <section class="l-cta">
    <div class="wrap l-cta-in">
      <h2>Посмотри, как это работает</h2>
      <p>В демо можно пройти по всем экранам: план, грамматику, карточки и дорожную карту.</p>
      <a class="btn btn-primary btn-lg" href="{DEMO}">{icon('play')}<span>Открыть демо</span></a>
    </div>
  </section>

  <div class="wrap">
    <p class="l-note">Это превью: на лендинге стоят мокапы <a href="m/iphone-x3-1.html">iPhone · 3 телефона · вариант 1</a>, <a href="m/mac-tilt.html">MacBook Pro · в наклоне</a>, <a href="m/iphone-x2-2.html">iPhone · 2 телефона · вариант 2</a>, <a href="m/ipad-6.html">iPad Pro · горизонтальный и вертикальный</a>, <a href="m/iphone-x4-3.html">iPhone · 4 телефона · вариант 3</a>.</p>
  </div>
</main>
""" + foot(0)
    open(os.path.join(ROOT, "landing.html"), "w").write(html)


def build_data():
    data = [{"slug": m["slug"], "device": m["device"], "title": m["title"], "screens": screens_list(m)} for m in MOCKUPS]
    open(os.path.join(ROOT, "data.js"), "w").write(
        "window.MOCKUPS = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n"
        "window.DEVICE_NAMES = " + json.dumps(DEVICE, ensure_ascii=False) + ";\n")


if __name__ == "__main__":
    missing = [f"{m['slug']}_{k}" for m in MOCKUPS for k in ("original", "stellas")
               if not os.path.exists(os.path.join(ROOT, "img", f"{m['slug']}_{k}.webp"))]
    if missing:
        raise SystemExit("Нет картинок: " + ", ".join(missing))
    build_data()
    build_index()
    build_mockup_pages()
    build_results()
    build_landing()
    print(f"OK: {len(MOCKUPS)} мокапов, {len(MOCKUPS) + 3} страниц")
