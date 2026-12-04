# T6. Testing log (in progress)

Deployed URL: https://altyngul.freedev.app · Hosting: InfinityFree (free plan), deployed 2026-12-04

## Deployed-site tests (manual, Chrome on Windows, 2026-12-04)

| Test ID | AC | Steps | Expected | Actual | Result | Evidence |
|---|---|---|---|---|---|---|
| TC-D01 | AC-01, AC-03 | Open https://altyngul.freedev.app in Chrome (browser language: Russian), narrow window | Home page opens over HTTPS, Russian chosen automatically, mobile layout with "Меню" | As expected; InfinityFree appended `?i=1` (anti-bot check) | PASS | Screenshot: home page |
| TC-D02 | AC-15, AC-03 | Open https://altyngul.freedev.app/abc | Custom 404 page in the previously chosen language with "На главную" | Custom 404 page in Russian, styles and fonts loaded | PASS | Screenshot: 404 page |
| TC-D03 | AC-14 | Type `http://altyngul.freedev.app` in the address bar | Ends on `https://` | Chrome opened `https://altyngul.freedev.app`. Note: `.app` is on the browser HSTS preload list, so the browser upgrades to HTTPS before the request; the `.htaccess` 301 rule is the server-side fallback | PASS | Screenshot: address bar |

## Automated pre-deployment checks (local, Playwright + Chrome, 2026-12-04)

- 6 pages × 3 languages × 2 viewports (1366×850, 375×740): no horizontal overflow, no console errors, every content image has alt text, no broken images.
- Kazakh glyph check: `document.fonts.check('16px Nunito', 'ӘҒҚҢӨҰҮҺІ')` = true on Kazakh pages.
- 19 functional checks passed (language switch and persistence, `?lang=`, skip link, form validation and re-translation, mailto without server request, lightbox keyboard control, mobile menu, 404, no JS errors). Scripts: `tools/functional.py`, `tools/shoot.py` (not uploaded to the host).

## Hosting limitations found

- SSL: free subdomains use InfinityFree's shared certificate; a custom certificate cannot be installed.
- Anti-bot protection adds `?i=1` and a JavaScript cookie check, which may block automated tools (e.g. some online validators).
- New subdomain DNS can take up to 72 hours to spread (here it worked within ~2 hours).
- PHP `mail()` is not available on the free plan, so the contact form uses `mailto:` (design decision DD-02).
