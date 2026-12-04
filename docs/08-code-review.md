# T7. Agentic code review

- **Reviewer:** Claude (Anthropic, Claude Opus 5.5), asked to act as a code reviewer
- **Date:** 2026-12-04 · **Commit reviewed:** `3d1aa1d`
- **Review prompt (summary):** "Review the repository against `docs/01-requirements.md` (FR/NFR/AC), security, accessibility (WCAG 2.1 AA) and maintainability. For every finding give evidence that can be reproduced, severity and a suggested fix."
- **Context given to the agent:** the whole repository, `AGENTS.md`, the requirements and design documents, Lighthouse reports (`docs/evidence/lighthouse/`), the Playwright scripts in `tools/`.
- **Owner verification:** every finding below was reproduced by me before deciding (column "How I verified").

## Findings and decisions

| ID | Area | Severity | Finding | Evidence | Suggested fix | How I verified | Decision |
|---|---|---|---|---|---|---|---|
| CR-01 | Robustness, NFR-03 | High | With JavaScript turned off, all `.reveal` blocks (cards, timeline, gallery text) stay invisible: `opacity: 0` is applied to everyone, and the `.no-js` class used to undo it is never set. | Playwright with JS disabled: computed opacity of `.link-card` = 0; screenshot `nojs-mobile.png` | Apply the hidden starting state only under `.js .reveal` | Ran the JS-disabled check myself and looked at the screenshot | **Accepted** |
| CR-02 | Robustness, FR-13 | High | Without JavaScript the mobile navigation is unreachable: `.site-nav` is `display: none` below 900 px and only the JS menu button can open it. | Same check: `#site-nav` not visible at 375 px | Hide the nav on mobile only when the `js` class is present | Same as CR-01 | **Accepted** |
| CR-03 | Accessibility, NFR-03 | High | Gradient headings (`.gradient-text`) fail contrast: the coral, pink and violet stops give 2.2:1, 2.8:1 and 3.1:1 on the page background, below 3:1 for large text. Lighthouse does not detect this because the text colour is transparent (background-clip). | Contrast calculated from the CSS colours | Use darker stops: `#c2410c` (4.9:1), `#c2255c` (5.4:1), `#6741d9` (6.0:1) | Recalculated the contrast ratios | **Accepted** |
| CR-04 | Accessibility | Medium | The menu button's accessible name ("Мәзірді ашу") does not contain its visible label ("Мәзір"). Voice-control users who say the visible word may fail to activate it. | Lighthouse `label-content-name-mismatch` on all pages | Remove `aria-label`; the visible text plus `aria-expanded` is enough | Read the Lighthouse report | **Accepted** |
| CR-05 | Accessibility, AC-10 | Medium | Field error messages are live regions hidden with `display: none` while empty. Some screen readers do not announce text added to a region that was not rendered. | CSS rule `.field-error:empty { display: none; }` | Keep the error elements rendered (empty, zero height) | Checked the CSS rule and WAI-ARIA guidance on live regions | **Accepted** |
| CR-06 | Security, NFR-05 | Low | The CSP needs `style-src 'unsafe-inline'` only because of 8 inline `style="padding-top:0"` attributes. | `grep -c 'style="' *.html` → 8 | Replace them with a CSS class and remove `'unsafe-inline'` from the CSP | Ran the grep | **Accepted** |
| CR-07 | Performance, NFR-06 | Medium | Mobile LCP is 3.8 s (Lighthouse Performance 86). Main causes: the page body is hidden until translations are applied (fallback up to 1.2 s) and the hero photo is 134 KB. Agent suggested removing the hiding completely. | Lighthouse mobile report for `index.html` | Remove the hide-until-translated rule; compress the hero image | Read the report | **Modified:** removing the rule would show English for a moment before Kazakh/Russian (a visible flash that confuses visitors). I keep it, but shorten the fallback to 0.5 s, and resize the hero photo to 760 px. Re-measured after the change. |
| CR-08 | Maintainability, NFR-07 | Low | English text exists twice (HTML fallback and `en.js`), and nothing checks that every `data-i18n` key in the HTML exists in all dictionaries. | Code inspection | Add a check script for key parity and for keys used in HTML | — | **Accepted** |
| CR-09 | i18n, FR-03 | Suggestion | Visitors whose browser language is neither Kazakh nor Russian (e.g. an English-speaking recruiter) get Kazakh. Agent suggests defaulting such visitors to English. | `detect()` in `i18n.js` returns `kk` for all other languages | English for browsers that report English or another foreign language; Kazakh when nothing matches | — | **Accepted** |
| CR-10 | Feature | Suggestion | Use a third-party form service (e.g. Formspree) so the contact form sends messages itself. | — | Post the form to the service | — | **Rejected:** visitor names and emails would be sent to and stored by a third party, which breaks NFR-04 (no third-party requests) and the privacy statement. It also needs another account and API key. The `mailto:` design (DD-02) stays. |
| CR-11 | SEO | Suggestion | Add `hreflang` alternate links and separate URLs per language. | — | `/kk/`, `/ru/`, `/en/` pages with `hreflang` | — | **Rejected:** design decision DD-01 chose one page per URL with client-side translation. Separate language URLs would triple the HTML. Search ranking is not a goal of a student personal site (section 1.2 of the requirements). |

Summary: 8 accepted, 1 modified, 2 rejected.

## Re-check after fixes
Re-checked on 2026-12-04 after the fix commit:

| Check | Before | After |
|---|---|---|
| Content visible with JavaScript off (CR-01) | opacity 0, page looked empty | visible (automated test passes) |
| Mobile navigation with JavaScript off (CR-02) | hidden | visible as a plain list |
| Gradient heading contrast (CR-03) | 2.2 – 3.1 : 1 | 4.9 – 6.0 : 1 |
| Lighthouse `label-content-name-mismatch` (CR-04) | failed on every page | passes |
| Inline `style` attributes / CSP `'unsafe-inline'` (CR-06) | 8 / needed | 0 / removed |
| Lighthouse mobile, home page (CR-07) | Performance 86, LCP 3.8 s | Performance 89, LCP 3.3 s; hero image 134 KB → 65 KB |
| `node tools/check_i18n.js` (CR-08) | — | OK: 194 keys × 3 languages, 241 key uses |
| English browser → English (CR-09) | Kazakh | English; Kazakh browser still gets Kazakh |
| Automated functional tests | 19 / 19 | 23 / 23 (4 new tests for CR-01, CR-02, CR-04, CR-09) |

Lighthouse reports: `docs/evidence/lighthouse/before-index-mobile.html`, `after-index-mobile.html`. Accessibility, Best Practices and SEO are 100 on every audited page.
