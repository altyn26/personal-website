#!/usr/bin/env python3
"""Helper used (by the AI assistant, reviewed by me) to write the six HTML pages from one template.
The committed HTML is the source of truth; run `python3 tools/build_pages.py` only if you change the template.
English fallback text is copied from en.js so HTML and dictionary stay identical; the CSP hash in .htaccess is updated."""
import json, re, html, hashlib, base64, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
V = '5'  # asset version for cache busting (D-13); bump on every release
src = (ROOT / 'assets/js/i18n/en.js').read_text()
EN = json.loads(src[src.index('= {') + 2: src.rindex('}') + 1])

GH = 'https://github.com/altyn26'
REPO = GH + '/personal-website'
FLREPO = GH + '/flutter-2026-altyngul'
MAIL = 'a_baisultanova@kbtu.kz'
TG = 'https://t.me/baisultanovaaa'

HEAD_JS = ('document.documentElement.classList.add("js");try{var t=localStorage.getItem("site-theme");'
           'if(!t&&window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches)t="dark";'
           'if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}')
HEAD_HASH = base64.b64encode(hashlib.sha256(HEAD_JS.encode()).digest()).decode()

def t(k): return html.escape(EN[k])
def T(k, tag='span', cls=None, extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c} data-i18n="{k}"{extra}>{t(k)}</{tag}>'

SIZES = {p.stem: Image.open(p).size for p in (ROOT / 'assets/img').glob('*.webp')}
def I(name, key=None, cls='', lazy=True):
    key = key or f'photo.{name}'
    w, h = SIZES[name]
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="assets/img/{name}.webp" width="{w}" height="{h}" alt="{t(key)}" data-i18n-attr="alt:{key}"{load}>'

# ---- line icons (drawn for this site, 24×24, stroke) ----
ICONS = {
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'arrow-up': '<path d="M12 19V5M6 11l6-6 6 6"/>',
 'ext': '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
 'send': '<path d="M21 3 3 10.5l7 2.5 2.5 7L21 3Z"/><path d="m10 13 4-4"/>',
 'code': '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 'moon': '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"/>',
 'mountain': '<path d="m3 19 6.5-11 4 6.5 2.5-3.5L21 19H3Z"/><path d="m8 10.5 1.5 1.5 1.5-1.5"/>',
 'music': '<path d="M9 18V5l11-2v13"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
 'book': '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5v-15Z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H20v3H6.5A2.5 2.5 0 0 1 4 20.5Z"/>',
 'tv': '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="m8 2 4 4 4-4"/>',
 'path': '<circle cx="6" cy="19" r="2"/><circle cx="18" cy="5" r="2"/><path d="M8 19h7a3.5 3.5 0 0 0 0-7H9a3.5 3.5 0 0 1 0-7h7"/>',
 'sprout': '<path d="M12 20v-8"/><path d="M12 12c0-4-3-6-7-6 0 4 3 6 7 6ZM12 14c0-4 3-7 7-7 0 4-3 7-7 7Z"/>',
 'star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9L12 3Z"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'cap': '<path d="m2 9 10-5 10 5-10 5L2 9Z"/><path d="M6 11v5c3 2 9 2 12 0v-5M22 9v6"/>',
 'chev': '<path d="m9 6 6 6-6 6"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>',
 'close': '<path d="M6 6l12 12M18 6 6 18"/>',
 'left': '<path d="M15 6l-6 6 6 6"/>',
 'right': '<path d="m9 6 6 6-6 6"/>',
 'layers': '<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/>',
 'phone': '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18.5h2"/>',
 'db': '<ellipse cx="12" cy="5.5" rx="7" ry="2.5"/><path d="M5 5.5v13c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-13M5 12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5"/>',
 'tool': '<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.5-7.5a4 4 0 0 1-2-2Z"/>',
 'network': '<rect x="9" y="2.5" width="6" height="5" rx="1"/><rect x="2.5" y="16.5" width="6" height="5" rx="1"/><rect x="15.5" y="16.5" width="6" height="5" rx="1"/><path d="M12 7.5v4.5M5.5 16.5V12h13v4.5"/>',
 'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.6a3.5 3.5 0 0 1 0 6.8M21.5 20a6.5 6.5 0 0 0-4-6"/>',
 'spark': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 'flag': '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 'chart': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/><path d="m4 8 6-4 6 6 5-4"/>',
}
def ic(name, cls='icon'):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false" viewBox="0 0 24 24">{ICONS[name]}</svg>'

NAV = [('home', 'index.html', 'nav.home'), ('education', 'education.html', 'nav.education'),
       ('life', 'life.html', 'nav.life'), ('projects', 'projects.html', 'nav.projects'),
       ('contact', 'contact.html', 'nav.contact')]

def page(name, body, scripts=()):
    nav = '\n'.join(f'          <li><a href="{h}"{" aria-current=\"page\"" if n == name else ""} data-i18n="{k}">{t(k)}</a></li>' for n, h, k in NAV)
    extra = ''.join(f'\n  <script src="assets/js/{s}?v={V}" defer></script>' for s in scripts)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t(f"meta.{name}.title")}</title>
  <meta name="description" content="{t(f"meta.{name}.desc")}">
  <meta name="author" content="Altyngul Baisultanova">
  <meta name="theme-color" content="#f8f3ec">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/golos-text-cyrillic-400-normal.woff2" as="font" type="font/woff2" crossorigin>{'\n  <link rel="preload" href="assets/img/hero.webp" as="image" fetchpriority="high">' if name == "home" else ''}
  <link rel="stylesheet" href="assets/css/fonts.css?v={V}">
  <link rel="stylesheet" href="assets/css/style.css?v={V}">
  <script>{HEAD_JS}</script>
  <script src="assets/js/i18n/kk.js?v={V}" defer></script>
  <script src="assets/js/i18n/ru.js?v={V}" defer></script>
  <script src="assets/js/i18n/en.js?v={V}" defer></script>
  <script src="assets/js/i18n.js?v={V}" defer></script>
  <script src="assets/js/ui.js?v={V}" defer></script>{extra}
</head>
<body data-page="{name}">
  <a class="skip-link" href="#main" data-i18n="ui.skip">{t("ui.skip")}</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="index.html"><span class="brand-name">altyngul<b>.</b></span><span class="brand-sub" data-i18n="ui.brandSub">{t("ui.brandSub")}</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
        <span class="burger" aria-hidden="true"></span><span data-i18n="ui.menu">{t("ui.menu")}</span>
      </button>
      <nav id="site-nav" class="site-nav" aria-label="{t("ui.navLabel")}" data-i18n-attr="aria-label:ui.navLabel">
        <ul>
{nav}
        </ul>
      </nav>
      <div class="tools">
        <div class="lang-switch" role="group" aria-label="{t("ui.lang")}" data-i18n-attr="aria-label:ui.lang">
          <button type="button" data-set-lang="kk" lang="kk" aria-pressed="false">ҚАЗ</button>
          <button type="button" data-set-lang="ru" lang="ru" aria-pressed="false">РУС</button>
          <button type="button" data-set-lang="en" lang="en" aria-pressed="true">ENG</button>
        </div>
        <button class="icon-btn theme-toggle" type="button" aria-pressed="false" aria-label="{t("ui.theme")}" data-i18n-attr="aria-label:ui.theme">{ic("sun", "icon sun")}{ic("moon", "icon moon")}</button>
      </div>
    </div>
  </header>

  <main id="main" tabindex="-1">
{body}
  </main>

  <footer class="site-footer">
    <div class="container footer-grid">
      <div>
        <a class="brand" href="index.html"><span class="brand-name">altyngul<b>.</b></span><span class="brand-sub" data-i18n="ui.brandSub">{t("ui.brandSub")}</span></a>
        <p data-i18n="footer.about">{t("footer.about")}</p>
        <p data-i18n="footer.made">{t("footer.made")}</p>
      </div>
      <div>
        <p class="eyebrow" data-i18n="footer.elsewhere">{t("footer.elsewhere")}</p>
        <ul class="footer-links">
          <li><a href="{GH}" rel="noopener noreferrer" target="_blank">{ic("code")} GitHub</a></li>
          <li><a href="{TG}" rel="noopener noreferrer" target="_blank">{ic("send")} Telegram</a></li>
          <li><a href="mailto:{MAIL}">{ic("mail")} Email</a></li>
        </ul>
      </div>
      <p data-i18n="footer.copy">{t("footer.copy")}</p>
    </div>
  </footer>
  <button class="icon-btn to-top" type="button" aria-label="{t("ui.top")}" data-i18n-attr="aria-label:ui.top">{ic("arrow-up")}</button>
</body>
</html>
'''

def hero(title_key, lead_key, eyebrow_key):
    return f'''    <section class="page-hero">
      <div class="container">
        {T(eyebrow_key, "p", "eyebrow")}
        {T(title_key, "h1")}
        {T(lead_key, "p", "lead")}
      </div>
    </section>'''

def head(eb, title, lead=None, hid=None, single=False):
    lead_html = T(lead, "p") if lead else ''
    i = f' id="{hid}"' if hid else ''
    return f'''        <div class="section-head{" single" if single or not lead else ""}">
          <div>{T(eb, "p", "eyebrow")}<h2{i} data-i18n="{title}">{t(title)}</h2></div>
          {lead_html}
        </div>'''

def motto():
    return f'''    <section class="section pt-0" aria-label="{t("motto.label")}" data-i18n-attr="aria-label:motto.label">
      <div class="container">
        <figure class="motto reveal">
          {T("motto.label", "p", "eyebrow")}
          <blockquote>{T("motto.text", "p")}</blockquote>
          {T("motto.by", "figcaption")}
        </figure>
      </div>
    </section>'''

# ================= HOME =================
features = [('education.html', 'edu', 'kbtu', 'wide'), ('projects.html', 'work', 'proj-marketplace', 'narrow contain'),
            ('life.html', 'life', 'mountains', 'narrow'), ('contact.html', 'contact', None, 'wide noimg')]
feat_html = '\n'.join(f'''          <a class="card feature lift reveal {cls}" href="{h}">
            {f'<div class="feature-img">{I(img, key=("proj.mk.img" if img.startswith("proj") else None))}</div>' if img else f'<div class="feature-img feature-mail" aria-hidden="true">{ic("mail", "icon icon-xl")}</div>'}
            <div class="feature-body">
              <div><small data-i18n="home.f.{k}.s">{t(f"home.f.{k}.s")}</small>{T(f"home.f.{k}.t", "h3")}</div>
              <span class="arrow-circle" aria-hidden="true">{ic("arrow")}</span>
            </div>
          </a>''' for h, k, img, cls in features)

home = f'''    <section class="hero">
      <div class="container hero-grid">
        <div>
          <h1><span data-i18n="home.hello">{t("home.hello")}</span> <em data-i18n="home.name">{t("home.name")}</em></h1>
          {T("home.tagline", "p", "tagline")}
          {T("home.lead", "p", "lead")}
          <div class="hero-actions">
            <a class="btn btn-primary" href="#about"><span data-i18n="home.btn.about">{t("home.btn.about")}</span>{ic("arrow")}</a>
            <a class="btn btn-outline" href="projects.html" data-i18n="home.btn.work">{t("home.btn.work")}</a>
            <a class="btn btn-outline" href="life.html" data-i18n="home.btn.world">{t("home.btn.world")}</a>
          </div>
        </div>
        <figure class="hero-figure">
          {I("hero", cls="main", lazy=False)}
        </figure>
      </div>
    </section>

    <div class="container">
      <div class="learning">
        {T("home.learning", "strong")}
        <ul class="pill-row">
          <li>{ic("spark")}{T("home.learn.da")}</li>
          <li>{ic("db")}{T("home.learn.sql")}</li>
          <li>{ic("code")}{T("home.learn.py")}</li>
        </ul>
      </div>
    </div>

    <section class="section" id="about" aria-labelledby="about-title">
      <div class="container intro-grid">
        <div>{T("home.about.eyebrow", "p", "eyebrow")}<h2 id="about-title" data-i18n="home.about.title">{t("home.about.title")}</h2></div>
        <div class="intro-text reveal">
          {T("home.about.p1", "p")}
          {T("home.about.p2", "p")}
          <div class="facts">
            <div class="fact"><small data-i18n="home.fact.uni.l">{t("home.fact.uni.l")}</small>{T("home.fact.uni.v")}</div>
            <div class="fact"><small data-i18n="home.fact.major.l">{t("home.fact.major.l")}</small>{T("home.fact.major.v")}</div>
            <div class="fact"><small data-i18n="home.fact.year.l">{t("home.fact.year.l")}</small>{T("home.fact.year.v")}</div>
            <div class="fact"><small data-i18n="home.fact.from.l">{t("home.fact.from.l")}</small>{T("home.fact.from.v")}</div>
          </div>
        </div>
      </div>
    </section>

    <section class="section pt-0" aria-labelledby="explore-title">
      <div class="container">
{head("home.explore.eyebrow", "home.explore.title", "home.explore.lead", "explore-title")}
        <div class="feature-grid">
{feat_html}
        </div>
      </div>
    </section>

{motto()}'''

# ================= EDUCATION =================
courses = ['ea', 'db', 'ads', 'net', 'pp', 'p12']
course_html = '\n'.join(f'''          <details class="card course reveal">
            <summary>
              <span class="num" aria-hidden="true">{i:02d}</span>
              <span>{T(f"course.{c}.t", "h3")}<small data-i18n="course.{c}.s">{t(f"course.{c}.s")}</small></span>
              <span class="plus" aria-hidden="true">{ic("plus")}</span>
            </summary>
            <div class="course-body">
              {T(f"course.{c}.d", "p")}
              {T(f"course.{c}.k", "p", "serif-i")}
            </div>
          </details>''' for i, c in enumerate(courses, 1))
toolkit = ['Python', 'C++', 'Dart', 'SQL', 'PostgreSQL', 'HTML', 'CSS', 'JavaScript', 'Flutter', 'GitHub', 'VS Code']
tool_html = '\n'.join(f'          <li>{ic("tool")}{x}</li>' for x in toolkit)

education = f'''{hero("edu.title", "edu.lead", "edu.eyebrow")}

    <section class="section pt-sm" aria-labelledby="journey-title">
      <div class="container edu-grid">
        <div>
          <h2 id="journey-title" data-i18n="edu.journey">{t("edu.journey")}</h2>
          <ol class="timeline">
            <li class="reveal"><small data-i18n="edu.school.label">{t("edu.school.label")}</small>{T("edu.school.title", "h3")}{T("edu.school.text", "p")}</li>
            <li class="reveal now"><small data-i18n="edu.kbtu.label">{t("edu.kbtu.label")}</small>{T("edu.kbtu.title", "h3")}{T("edu.kbtu.text", "p")}</li>
            <li class="reveal future"><small data-i18n="edu.next.label">{t("edu.next.label")}</small>{T("edu.next.title", "h3")}{T("edu.next.text", "p")}</li>
          </ol>
        </div>
        <figure class="edu-photo reveal">{I("reading", key="edu.photo")}</figure>
      </div>
    </section>

    <section class="section band" aria-labelledby="learned-title">
      <div class="container">
{head("edu.learned.eyebrow", "edu.learned.title", "edu.learned.lead", "learned-title")}
        <div class="grid grid-2">
{course_html}
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="toolkit-title">
      <div class="container">
{head("edu.toolkit.eyebrow", "edu.toolkit.title", None, "toolkit-title")}
        <ul class="pill-row">
{tool_html}
        </ul>
      </div>
    </section>

    <section class="section pt-0" aria-labelledby="beyond-title">
      <div class="container next-chapter">
        <div>{T("edu.beyond.eyebrow", "p", "eyebrow")}<h2 id="beyond-title" data-i18n="edu.beyond.title">{t("edu.beyond.title")}</h2>{T("edu.beyond.lead", "p", "lead serif-i")}</div>
        <article class="card reveal">
          {ic("chart", "icon icon-lg")}
          {T("edu.beyond.card.t", "h3")}
          {T("edu.beyond.card.d", "p")}
          <ul class="tags"><li>Data Analytics</li><li>SQL</li><li>Python</li><li>Business Analytics</li></ul>
        </article>
      </div>
    </section>'''

# ================= LIFE =================
watch = [('drama', 'reply', True), ('drama', 'melon', True), ('anime', 'apo', False), ('anime', 'voice', False), ('anime', 'saka', False)]
posters_html = '\n'.join(
    f'''          <li class="poster poster-{i} reveal"><small data-i18n="watch.{kind}">{t(f"watch.{kind}")}</small>{T(f"watch.{k}.t", "strong")}{T(f"watch.{k}.d", "span") if d else ""}</li>'''
    for i, (kind, k, d) in enumerate(watch, 1))

def tile(cls, icon, k, extra=''):
    return f'''          <article class="tile {cls} reveal">
            {ic(icon, "icon icon-lg")}
            <div>{T(f"tile.{k}.t", "h2")}{T(f"tile.{k}.d", "p")}{extra}</div>
          </article>'''

bento = f'''          <article class="tile photo t-nature reveal">
            {I("mountains")}
            <div>{T("tile.nature.t", "h2")}{T("tile.nature.d", "p")}</div>
          </article>
          <article class="tile t-music blush reveal">
            {ic("music", "icon icon-lg")}
            <div>{T("tile.music.t", "h2")}{T("tile.music.d", "p")}
              <ol class="tracks">
                <li><span class="disc" aria-hidden="true"></span><span><strong>Je Veux</strong><small>ZAZ</small></span></li>
                <li><span class="disc" aria-hidden="true"></span><span><strong>This Is the Life</strong><small>Amy Macdonald</small></span></li>
                <li><span class="disc" aria-hidden="true"></span><span><strong>The Greatest</strong><small>Sia</small></span></li>
              </ol>
            </div>
          </article>
{tile("t-pages sage", "book", "pages", extra=f'<a class="text-link" href="#lib-title"><span data-i18n="lib.eyebrow">{t("lib.eyebrow")}</span>{ic("arrow")}</a>')}
          <article class="tile dark t-stories reveal">
            {ic("tv", "icon icon-lg")}
            <div>{T("tile.stories.t", "h2")}{T("tile.stories.d", "p")}<a class="text-link light" href="#watch-title"><span data-i18n="watch.eyebrow">{t("watch.eyebrow")}</span>{ic("arrow")}</a></div>
          </article>
          <article class="tile photo t-walks reveal">
            {I("park")}
            <div>{T("tile.walks.t", "h2")}{T("tile.walks.d", "p")}</div>
          </article>'''

books_html = '\n'.join(f'''          <button type="button" class="book book-{i} reveal" data-book-id="b{i}" aria-haspopup="dialog">
            <span class="b-title" data-i18n="book.b{i}.t">{t(f"book.b{i}.t")}</span>
            <span class="b-author" data-i18n="book.b{i}.a">{t(f"book.b{i}.a")}</span>
          </button>''' for i in range(1, 5))

senate_k = ''.join(f'<li data-i18n="senate.k{i}">{t(f"senate.k{i}")}</li>' for i in range(1, 5))

collage_items = [('senate-digital', 'digital', 'c1'), ('senate-arena', 'arena', 'c2'), ('senate-flag', 'flag', 'c3'), ('senate-mirror', 'mirror', 'c4'), ('senate-volunteer', 'volunteer', 'c5')]
collage = '\n'.join(f'''          <figure class="{c} reveal">{I(img, key=f"sp.{k}.a")}<figcaption data-i18n="sp.{k}">{t(f"sp.{k}")}</figcaption></figure>''' for img, k, c in collage_items)
ART = {
 'm1': '<circle cx="150" cy="44" r="14"/><path d="M8 140 52 70l22 30 16-20 30 40 28-48 40 68"/><path d="M30 140v-16l-8 0 8-12-6 0 6-10 6 10-6 0 8 12-8 0M176 140v-14l-7 0 7-11-5 0 5-9 5 9-5 0 7 11-7 0"/><path d="M4 150c50-8 110 8 192-2"/>',
 'm2': '<path d="M36 128h128"/><path d="M58 128c0-10 18-14 42-8 24-6 42-2 42 8"/><path d="M100 120V96M58 120c0-10 18-14 42-8 24-6 42-2 42 8V96c0-10-18-14-42-8-24-6-42-2-42 8Z"/><path d="M150 128V58l-22-10"/><path d="M118 44l22-8 6 18-22 8Z"/><path d="M40 128v-22h18v22M43 106c0-6 12-6 12 0"/><path d="M58 112c6 0 8 8 0 8"/>',
 'm3': '<circle cx="100" cy="74" r="26"/><path d="M8 140h184"/><path d="M14 140v-30h16v30M30 140V96h20v44M50 140v-24h14v24M70 140V86h18v54M88 140v-36h22v36M110 140V92h16v48M126 140v-26h18v26M144 140V102h20v38M164 140v-22h22v22"/><path d="M40 46c4-4 8-4 12 0 4-4 8-4 12 0M140 36c3-3 6-3 9 0 3-3 6-3 9 0"/>',
}
moments_html = '\n'.join(f'''          <figure class="moment m-{i} reveal"><svg viewBox="0 0 200 160" class="draw" aria-hidden="true">{ART[f"m{i}"]}</svg><figcaption data-i18n="moments.m{i}">{t(f"moments.m{i}")}</figcaption></figure>''' for i in (1, 2, 3))

LIFE_HERO = f'''    <section class="page-hero life-hero">
      <div class="container life-hero-grid">
        <div>
          {T("life.eyebrow", "p", "eyebrow")}
          {T("life.title", "h1")}
          {T("life.lead", "p", "lead")}
        </div>
        <figure class="life-art" aria-hidden="true">
          <svg viewBox="0 0 320 200" class="draw">
            <circle cx="262" cy="46" r="18"/>
            <path d="M20 168 L104 66 L132 98 L150 78 L174 108 L210 52 L300 168"/>
            <path d="M92 82 L104 92 L116 80 M198 66 L210 78 L224 64"/>
            <path d="M10 178 C 80 168, 160 186, 310 172"/>
            <path d="M40 186 C 90 180, 150 192, 230 184"/>
          </svg>
          <figcaption data-i18n="life.note">{t("life.note")}</figcaption>
        </figure>
      </div>
    </section>'''

life = f'''{LIFE_HERO}

    <section class="section pt-sm" aria-label="{t("life.title")}" data-i18n-attr="aria-label:life.title">
      <div class="container bento">
{bento}
      </div>
    </section>

    <section class="section band" aria-labelledby="lib-title">
      <div class="container">
{head("lib.eyebrow", "lib.title", "lib.lead", "lib-title")}
        <div class="shelf">
{books_html}
        </div>
        <p class="hint">{ic("book")}<span data-i18n="lib.hint">{t("lib.hint")}</span></p>
      </div>
    </section>

    <dialog id="book-dialog" class="book-dialog" aria-labelledby="book-dialog-title">
      <div class="dialog-inner">
        <button type="button" class="icon-btn dialog-close" aria-label="{t("ui.close")}" data-i18n-attr="aria-label:ui.close">{ic("close")}</button>
        {T("lib.eyebrow", "p", "eyebrow")}
        <h2 id="book-dialog-title" data-book="t"></h2>
        <p class="dialog-meta"><span data-book="a"></span><span><span data-i18n="lib.genre">{t("lib.genre")}</span>: <span data-book="g"></span></span></p>
        <p data-book="d"></p>
        <p class="hint" data-book="o"></p>
      </div>
    </dialog>

    <section class="section dark-band" aria-labelledby="watch-title">
      <div class="container">
{head("watch.eyebrow", "watch.title", None, "watch-title")}
        <ul class="posters">
{posters_html}
        </ul>
      </div>
    </section>

    <section class="section" aria-labelledby="senate-title">
      <div class="container senate-grid">
        <div class="reveal">
          {T("senate.eyebrow", "p", "eyebrow")}
          <h2 id="senate-title" data-i18n="senate.title">{t("senate.title")}</h2>
          {T("senate.lead", "p", "lead serif-i")}
          {T("senate.text", "p")}
          <ul class="highlights">
            <li>{ic("spark")}<div>{T("senate.h1.t", "h3")}{T("senate.h1.d", "p")}</div></li>
            <li>{ic("star")}<div>{T("senate.h2.t", "h3")}{T("senate.h2.d", "p")}</div></li>
          </ul>
          <ul class="tags">{senate_k}</ul>
        </div>
        <div class="collage">
{collage}
        </div>
      </div>
    </section>

    <section class="section pt-0" aria-labelledby="moments-title">
      <div class="container">
{head("moments.eyebrow", "moments.title", "moments.lead", "moments-title")}
        <div class="grid grid-3 moments">
{moments_html}
        </div>
      </div>
    </section>'''

# ================= PROJECTS =================
def case(k, img, tech, links):
    link_html = ''.join(f'<a class="text-link" href="{h}" rel="noopener noreferrer" target="_blank"><span data-i18n="{lk}">{t(lk)}</span>{ic("ext")}</a>' for lk, h in links)
    tags = ''.join(f'<li>{x}</li>' for x in tech)
    return f'''        <article class="card case lift reveal">
          <div class="case-shot">{I(img, key=f"proj.{k}.img")}</div>
          <div class="case-body">
            {T(f"proj.{k}.label", "p", "eyebrow")}
            {T(f"proj.{k}.t", "h3")}
            {T(f"proj.{k}.p", "p")}
            <ul class="tags">{tags}</ul>
            <details>
              <summary>{ic("chev")}<span data-i18n="case.open">{t("case.open")}</span></summary>
              <dl class="case-dl">
                <div><dt data-i18n="case.solution">{t("case.solution")}</dt><dd data-i18n="proj.{k}.s">{t(f"proj.{k}.s")}</dd></div>
                <div><dt data-i18n="case.role">{t("case.role")}</dt><dd data-i18n="proj.{k}.r">{t(f"proj.{k}.r")}</dd></div>
              </dl>
            </details>
            <div class="case-links">{link_html}</div>
          </div>
        </article>'''

skill_groups = [('prog', 'code'), ('web', 'layers'), ('mobile', 'phone'), ('data', 'db'), ('se', 'tool'), ('is', 'network'), ('soft', 'users')]
skills_html = '\n'.join(f'''          <article class="card reveal"><h3>{ic(i)}<span data-i18n="sk.{k}">{t(f"sk.{k}")}</span></h3>{T(f"sk.{k}.v", "p")}</article>''' for k, i in skill_groups)
road = [('now', 'now'), ('next', ''), ('acad', ''), ('long', '')]
road_html = '\n'.join(f'''          <li class="reveal {c}"><small data-i18n="plans.{k}.l">{t(f"plans.{k}.l")}</small>{T(f"plans.{k}.t", "h3")}{T(f"plans.{k}.d", "p")}</li>''' for k, c in road)
site_tags = ''.join(f'<li>{x}</li>' for x in ['HTML', 'CSS', 'JavaScript', 'i18n', 'UML', 'Testing', 'InfinityFree'])

projects = f'''{hero("proj.title", "proj.lead", "proj.eyebrow")}

    <section class="section pt-sm" aria-labelledby="site-title">
      <div class="container grid">
        <article class="featured reveal">
          <div class="featured-body">
            {T("proj.site.label", "p", "eyebrow")}
            <h2 id="site-title" data-i18n="proj.site.t">{t("proj.site.t")}</h2>
            <dl class="case-facts">
              <div><dt data-i18n="case.problem">{t("case.problem")}</dt><dd data-i18n="proj.site.p">{t("proj.site.p")}</dd></div>
              <div><dt data-i18n="case.solution">{t("case.solution")}</dt><dd data-i18n="proj.site.s">{t("proj.site.s")}</dd></div>
            </dl>
          </div>
          <div class="featured-side">
            <dl class="case-facts">
              <div><dt data-i18n="case.role">{t("case.role")}</dt><dd data-i18n="proj.site.r">{t("proj.site.r")}</dd></div>
              <div><dt data-i18n="case.tech">{t("case.tech")}</dt><dd><ul class="tags">{site_tags}</ul></dd></div>
            </dl>
            <a class="btn btn-primary" href="{REPO}" rel="noopener noreferrer" target="_blank"><span data-i18n="case.code">{t("case.code")}</span>{ic("ext")}</a>
          </div>
        </article>
{case("mk", "proj-marketplace", ["Flask", "SQLite", "pytest", "GitHub Actions"], [("case.code", "https://github.com/imcringeabl/student-marketplace")])}
{case("cc", "proj-chapter", ["Flutter", "Dart"], [("case.code", FLREPO + "/tree/main/chapter_club")])}
{case("sc", "proj-campus", ["Python", "unittest", "HTML"], [("case.code", GH + "/smart-campus")])}
        <div class="grid grid-2">
          <a class="card lift reveal" href="{FLREPO}" rel="noopener noreferrer" target="_blank" style="text-decoration:none;color:inherit">
            {T("proj.fl.label", "p", "eyebrow")}{T("proj.fl.t", "h3")}{T("proj.fl.d", "p")}
          </a>
          <a class="card lift reveal" href="{GH}" rel="noopener noreferrer" target="_blank" style="text-decoration:none;color:inherit">
            <p class="eyebrow">GitHub</p>{T("proj.gh.t", "h3")}{T("proj.gh.d", "p")}<p class="text-link">github.com/altyn26 {ic("ext")}</p>
          </a>
        </div>
      </div>
    </section>

    <section class="section band" aria-labelledby="skills-title">
      <div class="container">
{head("skills.eyebrow", "skills.title", None, "skills-title")}
        <div class="skill-groups">
{skills_html}
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="plans-title">
      <div class="container">
{head("plans.eyebrow", "plans.title", None, "plans-title")}
        <ol class="roadmap">
{road_html}
        </ol>
      </div>
    </section>'''

# ================= CONTACT =================
privacy = '\n'.join(f'            {T(f"privacy.{i}", "li")}' for i in range(1, 6))
def field(name, typ, auto, maxlen):
    inp = (f'<textarea id="{name}" name="{name}" maxlength="{maxlen}" required aria-describedby="{name}-error"></textarea>' if typ == 'textarea'
           else f'<input id="{name}" name="{name}" type="{typ}" autocomplete="{auto}" maxlength="{maxlen}" required aria-describedby="{name}-error">')
    return f'''            <div class="form-row">
              <label for="{name}" data-i18n="form.{name}">{t(f"form.{name}")}</label>
              {inp}
              <p id="{name}-error" class="field-error" aria-live="polite"></p>
            </div>'''

contact = f'''{hero("contact.title", "contact.lead", "contact.eyebrow")}

    <section class="section pt-sm">
      <div class="container contact-grid">
        <div>
          <article class="card vcard reveal">
            {T("contact.card.t", "h2")}
            {T("contact.card.d", "p")}
            <ul class="contact-list">
              <li><a href="mailto:{MAIL}">{ic("mail")}<span><small data-i18n="contact.email">{t("contact.email")}</small><strong>{MAIL}</strong></span></a></li>
              <li><a href="{TG}" rel="noopener noreferrer" target="_blank">{ic("send")}<span><small data-i18n="contact.tg">{t("contact.tg")}</small><strong>@baisultanovaaa</strong></span></a></li>
              <li><a href="{GH}" rel="noopener noreferrer" target="_blank">{ic("code")}<span><small data-i18n="contact.gh">{t("contact.gh")}</small><strong>github.com/altyn26</strong></span></a></li>
            </ul>
          </article>
          <section class="card privacy reveal" aria-labelledby="privacy-title">
            <h2 id="privacy-title" data-i18n="privacy.title">{t("privacy.title")}</h2>
            <ul>
{privacy}
            </ul>
          </section>
        </div>
        <section class="card reveal" aria-labelledby="form-title">
          <h2 id="form-title" data-i18n="form.title">{t("form.title")}</h2>
          <form id="contact-form" novalidate>
{field("name", "text", "name", 80)}
{field("email", "email", "email", 120)}
{field("message", "textarea", "", 2000)}
            <button class="btn btn-primary" type="submit"><span data-i18n="form.submit">{t("form.submit")}</span>{ic("arrow")}</button>
            {T("form.hint", "p", "form-hint")}
            <p id="form-status" class="form-status" role="status" aria-live="polite"></p>
          </form>
        </section>
      </div>
    </section>'''

nf = f'''    <section class="not-found">
      <div class="container">
        <p class="big" aria-hidden="true">404</p>
        <h1 data-i18n="nf.title">{t("nf.title")}</h1>
        {T("nf.text", "p")}
        <a class="btn btn-primary" href="/index.html"><span data-i18n="nf.home">{t("nf.home")}</span>{ic("arrow")}</a>
      </div>
    </section>'''

# inline style attributes are not allowed by the CSP (CR-06): use a class instead
projects = projects.replace(' style="text-decoration:none;color:inherit"', ' data-plain')

pages = {'index.html': ('home', home, ()), 'education.html': ('education', education, ()), 'life.html': ('life', life, ()),
         'projects.html': ('projects', projects, ()), 'contact.html': ('contact', contact, ('contact.js',)), '404.html': ('404', nf, ())}
for fn, (n, b, s) in pages.items():
    out = page(n, b, s)
    if fn == '404.html':
        out = out.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/')
        out = re.sub(r'href="(index|education|life|projects|contact)\.html"', r'href="/\1.html"', out)
    (ROOT / fn).write_text(out)
    print(fn, len(out))

# keep the CSP hash in .htaccess in sync with the inline head script
ht = (ROOT / '.htaccess').read_text()
ht = re.sub(r"'sha256-[^']+'", f"'sha256-{HEAD_HASH}'", ht)
(ROOT / '.htaccess').write_text(ht)
print('CSP hash', HEAD_HASH)
