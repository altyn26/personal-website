# T6. Testing, security and quality

Deployed URL: https://altyngul.freedev.app · Hosting: InfinityFree (free plan) · Release under test: commit after the code-review fixes (see `docs/08-code-review.md`)

Legend: **A** = automated (Playwright + Chrome, `tools/functional.py`, `tools/shoot.py`, `tools/check_i18n.js`, Lighthouse 12), **M** = manual, **U** = test with another person. Status "TODO" = to be run by me on the deployed site; replace it with PASS/FAIL and add the evidence file name.

## 1. Test cases

Automated suite after iteration 2c: **34 / 34** (gallery tests retired; Life page, optional-image and copy-button tests added) functional checks pass (`python3 tools/functional.py`), `node tools/check_i18n.js` → 287 keys × 3 languages, consistent.

| Test ID | Type | AC / NFR | What is tested | Steps | Expected result | Actual result | Status | Evidence |
|---|---|---|---|---|---|---|---|---|
| TC-01 | A | AC-01 | Introduction on first screen | Open `index.html` at 360×640 and 375×740 | Name, ҚБТУ/KBTU, major and year visible without scrolling | Visible | PASS | `shots/mobile-*-index.png` |
| TC-02 | A | AC-02 | Language switch | Click РУС on Home | `html lang="ru"`, Russian title, `aria-pressed="true"` on РУС | As expected | PASS | `functional.py` output |
| TC-03 | A | AC-03 | Language remembered | Choose РУС, open Education | Education opens in Russian | As expected | PASS | `functional.py` output |
| TC-04 | A | FR-03 | `?lang=` parameter and browser default | Open `?lang=en`; open with browser locale kk-KZ and en-US | `?lang` wins; kk browser → kk; en browser → en | As expected | PASS | `functional.py` output |
| TC-05 | A | AC-04, NFR-08 | Kazakh letters in site font | On every Kazakh page run `document.fonts.check()` for Golos Text and Cormorant Garamond with 'ӘҒҚҢӨҰҮҺІ' (v1: Nunito) | true where Kazakh letters are used | true on the 5 main pages (on the 404 page the Kazakh-only subset is not downloaded because its text has no such letters — expected with `unicode-range`) | PASS | `shoot.py` output |
| TC-06 | A | NFR-07, NFR-08 | Translation completeness | `node tools/check_i18n.js` | Same keys in kk/ru/en (v1: 194, final: 287), all HTML keys exist, English fallback = en.js | OK |  PASS | console output |
| TC-07 | A | AC-05, AC-06, AC-08 | Required content present | Open Education, Life, Projects in 3 languages | KBTU, SITE, IS, 3rd year, school, 6 courses; hobbies, music, 4 books, watchlist, Senate; 4 projects, skills, roadmap (final version) | Present; screenshots reviewed | PASS | `shots/desktop-*-*.png` |
| TC-08 *(retired in 2c)* | A | AC-07 | Gallery keyboard control | Focus first photo, Enter, →, Esc | Opens; next photo; closes; focus returns to the photo | As expected | PASS | `functional.py` output |
| TC-09 | A | AC-10 | Form validation | Submit empty form; enter `bad@`; switch language | 3 errors, focus on first invalid field; errors re-translated | As expected | PASS | `functional.py` output |
| TC-10 | A | AC-11, NFR-04 | Valid form | Fill valid data, submit | Success message, `mailto:` opened, no request to the server | As expected | PASS | `functional.py` output |
| TC-11 | A | AC-12, NFR-01 | Responsive layout | 6 pages × 3 languages at 1366 px and 375 px | No horizontal scroll; menu opens/closes | Overflow 0 px everywhere | PASS | `shoot.py` output |
| TC-12 | A | AC-13 | Keyboard path | Press Tab from the top of Contact | First stop "Skip to content"; visible focus outline | As expected | PASS | `functional.py` output |
| TC-13 | A | AC-16 | Reduced motion | Screenshots with `reduced_motion=reduce` | All content visible at once, no animation | As expected | PASS | `shoot.py` (runs with reduced motion) |
| TC-14 | A | NFR-03 | Accessibility audit | Lighthouse mobile, kk, Home/Life/Contact | Accessibility ≥ 95 | 100 / 100 / 100 | PASS | `evidence/lighthouse/after-index-mobile.html` |
| TC-15 | A | NFR-06 | Performance audit | Lighthouse mobile (simulated slow 4G) | Performance ≥ 85 | 89 / 90 / 92 | PASS | `evidence/lighthouse/` |
| TC-16 | A | Robustness | JavaScript turned off | Open Home with JS disabled at 375 px | English content visible; navigation visible | Before fix: blank cards, no nav (CR-01, CR-02). After fix: visible | PASS (after fix) | `evidence/nojs-mobile-before.png`, `functional.py` |
| TC-17 | M | AC-14, NFR-05 | HTTPS | Type `http://altyngul.freedev.app` | Ends on `https://` | Chrome opened `https://` (`.app` is HSTS-preloaded; `.htaccess` 301 is the server fallback) | PASS | screenshot address bar |
| TC-18 | M | AC-15, FR-12 | 404 on host | Open `https://altyngul.freedev.app/abc` | Custom 404 page in the chosen language | Custom page in Russian | PASS | screenshot 404 |
| TC-19 | M | NFR-04 | Only own-domain requests | Deployed site → DevTools → Network → reload Home | Every request goes to `altyngul.freedev.app` | 25 of 26 requests go to the site. The only other one is `gc.kis.v2.scr.kaspersky-labs.com/main.js`, injected into every page by the Kaspersky antivirus on my laptop; it is **blocked by the site's CSP** (red in DevTools). The site itself makes no third-party requests | PASS | screenshots: Network list, Kaspersky request |
| TC-20 | M | NFR-05 | Security headers on host | DevTools → Network → `index.html` → Response Headers | `content-security-policy`, `x-content-type-options`, `x-frame-options` present (or recorded as a hosting limitation if InfinityFree strips them) | Content-Security-Policy and Permissions-Policy present on the host (InfinityFree keeps `mod_headers`). CSP proven active: it blocked the injected antivirus script. Found defect D-13: HTML sent with `Cache-Control: max-age=2592000` (30 days) | PASS (+ D-13) | screenshot Response Headers |
| TC-21 | M | NFR-09 | Firefox / Edge | Open 3 pages, switch languages | Same look and behaviour as Chrome | Microsoft Edge (Windows): same layout and behaviour; language choice kept | PASS | screenshot Edge |
| TC-22 | M | NFR-09, AC-12 | Real phone | Open the site on my phone (iOS Safari or Android Chrome); menu, language, gallery swipe | Works, no horizontal scroll, Kazakh letters correct | iPhone, Telegram in-app browser (WebKit): Kazakh letters correct, menu opens, language switch works, no horizontal scroll; gallery opened (v1) | PASS | iPhone screenshots |
| TC-23 | M | AC-09 | Contact links on host | Click the email and Telegram links | Mail app opens with the address; Telegram opens @baisultanovaaa | Email link opened a new message in my Gmail app addressed to a_baisultanova@kbtu.kz; Telegram link opened my own chat ("Saved Messages") — expected, because I tested from my own account | PASS | — |
| TC-24 | U | US-01…US-07 | Test with another person | Follow `docs/07-user-test.md` | Tasks completed; problems recorded | Participant A (Windows, Kazakh): 6 of 8 tasks answered correctly, 2 not reported; ease 5/5; found P-01 (mailto without a mail app) | PASS (with finding D-18) | chat screenshot |
| TC-25 | M | NFR-05 | Secrets and account security | `git grep -nIE "password\|passwd\|secret\|api[_-]?key\|token"`; check GitHub 2FA | No secrets; 2FA on | `git grep`: only words in documentation, no values; 2FA enabled 2026-12-04 | PASS | screenshot of GitHub 2FA page |
| TC-27 | A | AC-17, FR-14 | Theme switch | Click the theme button; open the next page | `data-theme="dark"`; kept on the next page; text contrast ≥ 4.5:1 in dark (calculated: 8.5 – 15:1) | As expected | PASS | `functional.py` output |
| TC-28 *(retired in 2c)* | A | AC-18, FR-15 | Gallery filter | Click "Nature", open a photo, press → | Only nature photos visible; lightbox stays inside them | As expected | PASS | `functional.py` output |
| TC-29 | A | AC-19, FR-16 | Book dialog | Click the 2nd book; press Esc | Dialog opens with author and genre; Esc closes it | As expected | PASS | `functional.py` output |
| TC-30 | A | AC-20, FR-17 | Case studies and course cards | Open a case study and a course card | Solution and contribution visible; card expands | As expected | PASS | `functional.py` output |
| TC-31 | A | NFR-03, NFR-06 | Lighthouse after redesign (v2) | Lighthouse mobile, kk: Home, Life, Projects | Accessibility ≥ 95, Performance ≥ 85 | Accessibility 100 / 100 / 100 (after fixing heading order on Life, D-14); Performance 85 / 85 / 93 | PASS | `evidence/lighthouse/v2-*.html` |
| TC-32 | A | AC-21 | Life page content (2c) | Open Life | 5 posters; Senate collage with 4 captioned photos | As expected | PASS | `functional.py` output |
| TC-33 | A | DD-07 | Optional cover/poster images | Test config (stand-in images from the site) via a mocked `media.js`: one book with image, one with a missing file, one switched off; one poster with image | Image shown with `object-fit: cover`; missing file → CSS cover; off → CSS cover; dialog shows "Image source: …"; poster credit re-translated to Kazakh | As expected | PASS | `functional.py` output |
| TC-26 | M | Reliability | Source backup | Repository on GitHub, release tag | Latest commit on GitHub equals the deployed files | GitHub and my working copy at the same commit after each update (checked by hash: `6d259c6`, `6679d32`, `f59f949`); tag `v1.0` set at submission | PASS | GitHub screenshots |

## 2. Traceability (acceptance criteria → tests)

| AC | Requirement(s) | Test(s) | Status |
|---|---|---|---|
| AC-01 | FR-01 | TC-01 | PASS |
| AC-02 | FR-02 | TC-02 | PASS |
| AC-03 | FR-03 | TC-03, TC-04, TC-18 | PASS |
| AC-04 | NFR-08 | TC-05, TC-22 | PASS |
| AC-05 | FR-04, FR-05 | TC-07 | PASS |
| AC-06 | FR-06 | TC-07 | PASS |
| AC-07 | FR-07 | — | retired |
| AC-08 | FR-08, FR-09 | TC-07 | PASS |
| AC-09 | FR-10 | TC-23 | PASS |
| AC-10 | FR-11 | TC-09 | PASS |
| AC-11 | FR-11, NFR-04 | TC-10 | PASS |
| AC-12 | FR-13, NFR-01 | TC-11, TC-22 | PASS |
| AC-13 | NFR-03 | TC-12, TC-14 | PASS |
| AC-14 | NFR-05 | TC-17 | PASS |
| AC-15 | FR-12 | TC-18 | PASS |
| AC-16 | NFR-03 | TC-13 | PASS |
| AC-17 | FR-14 | TC-27 | PASS |
| AC-18 | FR-15 | — | retired |
| AC-21 | FR-06 | TC-32 | PASS |
| AC-19 | FR-16 | TC-29 | PASS |
| AC-20 | FR-17 | TC-30 | PASS |

## 3. Defects found and fixed

| ID | Found by | Description | Fix | Commit |
|---|---|---|---|---|
| D-01 | Glyph check (fontTools) | First fonts (Manrope, Unbounded) lacked Ә Ғ Қ Ң Ұ | Switched to Nunito + Lora | `38ecc08` |
| D-02 | Screenshot review | Long Kazakh heading "қызығушылықтар" clipped (gradient text) | Removed `max-width: 14ch` from page headings | `4946568` |
| D-03 | My native-speaker review | Unnatural Kazakh phrases (greeting, buttons, hometown, motto label) | Rewritten | `3d1aa1d` |
| D-04 | My review of my notes | Wrong author for "Большая четвёрка" in my own notes | Agatha Christie | `3d1aa1d` |
| D-14 | Lighthouse (v2) | Life page skipped a heading level (h1 → h3 in the bento tiles) | Tile titles are now h2 | `92c4e2d` |
| D-15 | Screenshot review (v2) | Kazakh greeting broke before the dash on phones ("Сәлем, мен / — Алтынгүл") | Non-breaking space before the dash | `92c4e2d` |
| D-16 | TC-33 (automated) | `ui.js` ran before `media.js`, so the image settings were not read: deferred scripts run when `readyState` is already "interactive" | Page scripts like `media.js` now load before `ui.js` | `74a2152` |
| D-17 | Owner on the live site | After editing `media.js` on the host, Chrome kept showing the old file (no covers): JavaScript is cached for 7 days and the `?v=` version did not change | `.htaccess`: `media.js` is sent with `no-cache`, like HTML | `1497c46` |
| D-18 | User test TC-24 | Without a configured mail app the email link opens nothing useful (Edge page / Outlook error) | "Copy" button + hint next to the address; test added | d18 commit |
| D-13 | TC-20 on the host | InfinityFree served HTML with a 30-day cache, so visitors (and I) kept seeing an old version after an update; CSS/JS were also cached for 7 days | `.htaccess`: HTML `no-cache`; asset URLs versioned with `?v=2` (cache busting) | `488fcbd` |
| D-05 – D-12 | Agentic review | CR-01 … CR-09 (see `docs/08-code-review.md`) | See review | `822bd40` |

## 4. Security and reliability checklist

| Item | Result |
|---|---|
| HTTPS | Yes. Shared InfinityFree certificate; `.app` is HSTS-preloaded; `.htaccess` 301 redirect as fallback |
| Input validation | Contact form: length and email checks; input only placed in `mailto:` through `encodeURIComponent`; no `innerHTML` anywhere (`git grep innerHTML` → none) |
| Secrets | None in the repository; hosting password not stored anywhere in the project |
| Authentication | Not implemented (out of scope, DD-04) |
| Third-party code / requests | None; fonts self-hosted |
| Graceful failure | Custom 404; content readable without JavaScript (after CR-01/CR-02); storage errors caught in `i18n.js` |
| Backups | Source on GitHub (`altyn26/personal-website`), release tag `v1.0` |

## 5. Hosting limitations

- Free subdomains use InfinityFree's shared certificate; a custom certificate cannot be installed.
- Anti-bot protection adds `?i=1` and a JavaScript cookie check on the first visit. Some automated tools (online validators, `curl`) cannot read the site, so Lighthouse was run locally against the same files.
- New subdomain DNS can take up to 72 hours to spread (here it worked within about 2 hours).
- PHP `mail()` is not available on the free plan, so the contact form uses `mailto:` (DD-02).
