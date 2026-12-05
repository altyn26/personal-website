# T4–T5. Implementation and the three-language interface

## Stack and structure
Plain HTML5, CSS and ES5-style JavaScript; no frameworks, no build step, no third-party requests. Six pages share one frame (header with logo, navigation, language and theme switch; `main`; footer). Page HTML was written from one template by `tools/build_pages.py` (a helper; the committed HTML is the source of truth).

| Part | Files | Notes |
|---|---|---|
| Content (3 languages) | `assets/js/i18n/kk.js`, `ru.js`, `en.js` | 287 keys each; English also in HTML as a no-JS fallback |
| Translation engine | `assets/js/i18n.js` | `?lang=` > saved choice > browser language > Kazakh; sets `lang`, title, description |
| Interface | `assets/js/ui.js` | menu, theme, back-to-top, reveal, book dialog, optional images |
| Optional images | `assets/js/media.js`, `assets/images/` | per-item file, on/off switch and source; CSS fallback |
| Contact form | `assets/js/contact.js` | validation in 3 languages, `mailto:` only |
| Styles | `assets/css/style.css`, `fonts.css` | tokens for light/dark, Soft Editorial layout |
| Host config | `.htaccess` | HTTPS, 404, CSP with script hash, caching rules |
| Quality tools | `tools/functional.py`, `tools/shoot.py`, `tools/check_i18n.js` | 33 functional checks, screenshots, dictionary check |

## Initial prompt and first usable output
The initial prompt was my answers to the planning questions (education, courses, hobbies, books, Senate, plans, contacts, style "brighter with animations") plus 20 photos, sent to Claude together with the request to start (AI log, exchange 3). The first usable output is commit `4946568` "first version of the three-language website".

## Commit history (summary)
29 commits on 4–5 December 2026. Commits written with the AI assistant carry a `Co-Authored-By: Claude` line; commit `f59f949` (cover and poster images) is mine alone.

| Phase | Commits | What happened |
|---|---|---|
| Iteration 1 | `8f3a122` … `2e1999b` | Requirements and design, fonts, first version, README/AGENTS, deployment |
| Content fixes | `3d1aa1d` | Projects from my GitHub, Kazakh wording, book description |
| Review and tests | `822bd40` … `6679d32` | Agentic review fixes CR-01…CR-09, test plan, caching defect D-13 |
| Iteration 2 (redesign) | `ed96c85` … `746fe95` | Soft Editorial system, new texts, dark mode, case studies |
| Owner reviews 2b–2d | `8a5fd78` … `ce3bc07` | Photos, Life page rework, Senate collage, optional images, D-16, D-17 |
| My content commit | `f59f949` | Cover and poster images with sources |
| Tests | `94a8e5b` | TC-23 recorded |

## Clean-up of generated code
- Removed: unused gallery, filter and lightbox code and CSS after the gallery was dropped; 9 unused photos; the old fonts (Nunito, Lora) after the redesign.
- No placeholder text: every sentence comes from my answers or was rewritten by me; sections without data were left out (no invented dates, reviews or achievements).
- No secrets: `git grep` for password/secret/key/token finds only documentation words.
- No packages: nothing is installed for the site itself; Playwright and Lighthouse were used only for testing.

## T5. Three languages
- Every visible text, label, button, error message, `alt` text, page title and meta description exists in Kazakh, Russian and English (`node tools/check_i18n.js`: same keys in all three, every HTML key exists, English fallback equals `en.js`).
- The language can be switched on every page; the choice is kept across pages; `<html lang>` changes.
- UTF-8 everywhere; fonts checked with fontTools for all Kazakh letters (Ә Ғ Қ Ң Ө Ұ Ү Һ І). Three font candidates were rejected because they missed letters (Manrope, Fraunces, DM Serif Display).
- Kazakh is my native language: I reviewed the Kazakh text and asked for changes (greeting, buttons, hometown, motto label, drama and anime titles kept in their Russian form).
