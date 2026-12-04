# AI-use record

Tool: **Claude (Anthropic), model Claude Opus 5.5**, used in the Claude app.
Platform note for the report: the AI assistant was used as the vibe-coding tool. Code is stored in a GitHub repository.

Full prompts and full responses go into `03_AI_Evidence.pdf`, exported from the chat. This file is a summary.

| # | Date | Stage | Prompt summary | Output used | Problems found | Changes made | Verified by |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-04 | Planning | Asked to translate the TSIS #01 assignment into Russian | Russian translation of all tasks, rules and the submission package | — | — | Compared with the original PDF |
| 2 | 2026-12-04 | Planning | "Let's start" → AI proposed a 3-day plan, a tech stack (static HTML/CSS/JS + JSON-like dictionaries) and 14 questions about content | Plan and question list | — | Answered all questions in a PDF with 20 photos | — |
| 3 | 2026-12-04 | Implementation (initial prompt) | Sent my answers (education, courses, hobbies, books, Senate, plans, contacts, style "brighter with animations", GitHub altyn26, native language Kazakh) + 20 photos | T1–T3 documents, first version of all 6 pages, i18n engine, kk/ru/en dictionaries | AI's first font choice (Manrope/Unbounded) lacked Ә Ғ Қ Ң Ұ; a long Kazakh heading was clipped; full-page screenshots showed blank gallery images (lazy loading) | Fonts changed to Nunito/Lora; heading width fixed; screenshot script loads all images first | fontTools glyph check; Playwright screenshots in 3 languages × 2 screen sizes; 19 automated functional checks |
| 4 | 2026-12-04 | Content review and deployment help | Confirmed book facts, asked AI to choose projects from my GitHub, sent corrections to unnatural Kazakh phrases; asked for step-by-step help with GitHub 2FA and InfinityFree | Project cards (Chapter Club, Smart Campus, Flutter practice), corrected Kazakh texts, `.htaccess` explanation, deployed-site test log | AI's first Kazakh greeting and buttons sounded unnatural; the book author was wrong in my own notes; one GitHub repo was a fork of someone else's project | I rewrote the Kazakh phrases; the fork was excluded; the Smart Campus test count (58) was checked by running the tests | Ran `python -m unittest` in smart-campus (58 OK); screenshots in 3 languages; 19 functional checks |
| 5 | 2026-12-04 | Testing | Asked AI to run automated checks (Playwright, Lighthouse) and write a test plan with traceability | 26 test cases, traceability table, user-test script | Lighthouse found a label/name mismatch and LCP 3.8 s; a JS-disabled check showed a blank page | Fixed through the review (CR-01…CR-09) | Re-ran tests: 23/23 functional, Lighthouse a11y 100 |
| 6 | | Debugging | | | | | |
| 7 | | Refactoring | | | | | |
| 8 | 2026-12-04 | Agentic review | Asked AI to review the repo against requirements, security, accessibility and maintainability with reproducible evidence | 11 findings (`docs/08-code-review.md`) | Reviewer wanted to remove the anti-flash hiding completely; also suggested Formspree and hreflang | I chose: 8 accepted, CR-07 modified (keep hiding, 0.5 s), CR-10 and CR-11 rejected; CR-09 default language decided by me (English for foreign browsers) | Reproduced each finding myself; before/after table in the review |

The **initial prompt** for T4 is exchange 3 (my answers PDF plus the request to start). The **first usable output** is commit `feat: first version of the three-language website` in the repository.
