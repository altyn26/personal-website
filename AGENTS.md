# AGENTS.md — instructions for AI coding agents

## Scope
Static three-language (kk/ru/en) personal website of Altyngul Baisultanova for KBTU Software Engineering TSIS #01. Requirements: `docs/01-requirements.md` (FR-xx, NFR-xx, US-xx, AC-xx). Design: `docs/03-design.md`.

Out of scope: authentication, databases, server-side code, analytics, cookies, CDNs, CSS/JS frameworks, build tools.

## Commands
- Serve locally: `python3 -m http.server 8000`
- Dictionary key check: see README "Edit content"
- There is no build or install step.

## Conventions
- Plain HTML5, CSS and ES5-compatible JavaScript in IIFEs; no modules (the site must work from `file://`).
- **All visible text** goes into `assets/js/i18n/kk.js`, `ru.js` and `en.js` with identical keys. In HTML use `data-i18n="key"` for text and `data-i18n-attr="attr:key;attr2:key2"` for attributes. Never hard-code visible text without a key.
- Key naming: `<area>.<item>[.<part>]`, e.g. `course.db.t`, `form.err.email`, `meta.<page>.title`.
- Every `<img>` needs `width`, `height` and a translated `alt`. Photos are WebP, ≤ 1100 px, with no metadata.
- Styles live in `assets/css/style.css`; use the CSS variables in `:root`. Text must keep a contrast of ≥ 4.5:1.
- Any new animation must be disabled by the `prefers-reduced-motion` block.
- Colours only through the CSS variables in `:root` and `:root[data-theme="dark"]`; check both themes.
- The inline `<head>` script must match the CSP hash in `.htaccess`.
- Never insert user input into HTML (`innerHTML`); use `textContent` and `encodeURIComponent`.
- Fonts must cover all Kazakh letters: Ә Ғ Қ Ң Ө Ұ Ү Һ І.

## Optional images
- Book covers and posters are switched on only in `assets/js/media.js` (`show: true`, with `source`). Never download or add third-party images; the owner adds files she has rights to.
- Page-specific scripts (e.g. `media.js`, `contact.js`) must load before `ui.js`.

## Releases
- Bump the asset version `?v=N` in every page's CSS/JS links on each release (the host caches CSS/JS for 7 days).
- Deploy only `.htaccess`, `*.html` and `assets/` to `htdocs/` (without `*.md`).

## Content rules (privacy, honesty)
- Do not invent achievements, projects, grades, dates or quotes. If content is missing, ask the owner.
- Never publish: phone numbers, home address, student ID, grades, documents, photos of other people.
- No secrets in the repository (FTP passwords, API keys).

## Acceptance
A change is done when it is responsive at 360 px and 1366 px with no horizontal scroll, has no console errors, the key check passes in all three languages, the keyboard path works, and the related AC in `docs/01-requirements.md` still passes.
