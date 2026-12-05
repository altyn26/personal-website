# Altyngul Baisultanova — personal website

A personal website in Kazakh, Russian and English, built for **Software Engineering — TSIS #01** (KBTU) through a documented AI-assisted ("vibe-coding") workflow.

- **Live site:** https://altyngul.freedev.app
- **Author:** Altyngul Baisultanova, SITE, Information Systems, 3rd year
- **AI assistant:** Claude (Anthropic), in the Claude app — see `docs/ai-log.md`

## Features
- Five pages (Home, Education, Life, Projects & plans, Contact) plus a custom 404 page
- Language switch (ҚАЗ / РУС / ENG) on every page; the choice is remembered; `?lang=kk|ru|en` works in links
- Responsive layout from 320 px, mobile menu, photo gallery with a keyboard-accessible lightbox
- Contact form with validation in three languages; it opens the visitor's mail app (nothing is sent to the server)
- Version 2 ("Soft Editorial"): light/dark theme, case studies, book shelf with dialogs, gallery filters, roadmap
- Animations that turn off when the system "reduce motion" setting is on
- No cookies, analytics, frameworks or third-party requests; fonts are self-hosted

## Structure
```
index.html  education.html  life.html  projects.html  contact.html  404.html
.htaccess                 HTTPS redirect, 404 page, security headers, caching
assets/css/               fonts.css, style.css
assets/js/i18n/           kk.js, ru.js, en.js — all text content
assets/js/                i18n.js (engine), ui.js (menu, reveal, lightbox), contact.js (form)
assets/fonts/             Golos Text, Cormorant Garamond (woff2) + OFL licences
assets/img/               photos (WebP, metadata removed)
assets/images/            optional book covers / posters (see assets/js/media.js)
docs/                     requirements, privacy review, design, UML sources, tests, AI log
```

## Run locally
No build step and no dependencies.
```bash
python3 -m http.server 8000     # then open http://localhost:8000
```
Opening `index.html` directly from disk also works.

## Edit content
All visible text is stored in `assets/js/i18n/{kk,ru,en}.js`, using the same keys in each file. To change a sentence, edit the key in all three files. The English text in the HTML is only a fallback for visitors without JavaScript; keep it the same as `en.js`.

Check that the three dictionaries have the same keys:
```bash
node -e 'global.window={};["kk","ru","en"].forEach(l=>require("./assets/js/i18n/"+l+".js"));const D=window.SITE_I18N,e=Object.keys(D.en);["kk","ru"].forEach(l=>console.log(l,e.filter(k=>!(k in D[l]))))'
```

## Deploy (InfinityFree)
1. Create a free account and a free subdomain in the InfinityFree client area.
2. Turn on the free SSL certificate for the subdomain and wait until it is active.
3. In the File Manager (or over FTP), upload everything **except** `docs/`, `README.md`, `AGENTS.md` and `.git*` into `htdocs/`.
4. Open `https://<subdomain>/` and run the deployed-site tests (`docs/06-testing.md`, added in iteration 2).

## Licences
- Code: MIT (see `LICENSE`)
- Photos in `assets/img/`: © Altyngul Baisultanova, all rights reserved — not covered by the MIT licence
- Fonts: SIL Open Font License 1.1 (`assets/fonts/OFL-*.txt`)
