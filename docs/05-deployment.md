# T8. Deployment and launch

| Item | Value |
|---|---|
| Public URL | https://altyngul.freedev.app |
| Host | InfinityFree, free plan, free subdomain `altyngul.freedev.app` (account created 2026-12-04, signed up with GitHub) |
| First launch | 2026-12-04 |
| Current release | see `04_Demo.txt` (latest commit and tag `v1.0`) |
| Repository | https://github.com/altyn26/personal-website |

## Steps
1. Created an InfinityFree account (sign-in with GitHub, which has 2FA) and a hosting account with the free subdomain `altyngul.freedev.app`.
2. SSL: free InfinityFree subdomains are covered by a shared certificate, so no certificate had to be issued. `.app` domains are also on the browsers' HSTS preload list (HTTPS only).
3. Uploaded `.htaccess`, the HTML pages and `assets/` to `htdocs/` with the file manager ("Zip & Extract"). `docs/`, `tools/`, README and AGENTS are not uploaded.
4. Checked the public site: languages, navigation, 404 page, HTTPS, response headers, phone and Edge (tests TC-17 … TC-23).

## Problems met during launch
- "Invalid response from server" after Zip & Extract — the files were extracted anyway (checked by file sizes).
- HTML was cached for 30 days by the host (D-13) and `media.js` for 7 days (D-17) — fixed in `.htaccess`.
- The Kaspersky antivirus on my laptop injects a script and rewrites the CSP header (TLS interception); the site itself blocks that script.

## Hosting limitations
- Shared certificate only; no custom SSL on free subdomains.
- Anti-bot check adds `?i=1` and blocks some automated tools (Lighthouse was run locally on the same files).
- PHP `mail()` is not available, so the contact form uses `mailto:`.
- DNS for a new subdomain can take up to 72 hours (here about 2 hours).
