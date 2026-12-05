# T1. Requirements baseline and Agile plan

Project: personal website of Altyngul Baisultanova (TSIS #01, Software Engineering, KBTU)
Version: 1.0 · Date: 2026-12-04

## 1. Context

### 1.1 Target audience
| Audience | What they need |
|---|---|
| Teacher and teaching assistants | Check the required content, the three languages and the engineering evidence |
| Classmates and KBTU students | Learn who I am and contact me for study projects or Senate events |
| Future employers, internship and master's admission committees | Read a short, truthful summary of my education, skills and plans |
| Family and friends from Uil | Read about my life in Kazakh or Russian on a phone |

### 1.2 User goals
- G1. Understand quickly who I am (name, university, major, year).
- G2. Read the content in their own language (Kazakh, Russian or English).
- G3. See my courses, skills, interests and plans.
- G4. Contact me without me exposing unnecessary personal data.
- G5. Use the site comfortably on a phone.

### 1.3 Scope
In scope: a static five-page website (Home, Education, Life, Projects & plans, Contact) plus a 404 page; full kk/ru/en content; a photo gallery; a contact form that prepares an email in the visitor's mail app; deployment to InfinityFree over HTTPS.

### 1.4 Constraints
- Free InfinityFree hosting and a free subdomain only. No paid hosting, domain or AI subscription.
- InfinityFree blocks PHP `mail()` on free accounts, so the site cannot send email from the server.
- Deadline: 2026-12-06 23:59 (Asia/Almaty time). The work is individual.
- The site works without a build step: plain HTML, CSS and JavaScript.

### 1.5 Risks
| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R-01 | Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) render in a fallback font or as boxes | Medium | High | Use fonts that cover all Kazakh letters (checked with fontTools); test on the deployed site |
| R-02 | Oversharing personal data | Medium | High | Classify every detail (T2); no phone, address, grades, documents or student ID in content |
| R-03 | AI-generated text includes false claims | Medium | High | Review every sentence against the facts I supplied; no invented achievements or projects |
| R-04 | Free hosting is slow or has an outage | Medium | Medium | Small page weight; keep a source backup on GitHub |
| R-05 | Short timeline (3 days) | High | Medium | Prioritised backlog; Must items first |
| R-06 | Machine translation errors | Medium | Medium | I review the Kazakh and Russian text myself (Kazakh is my native language) |

### 1.6 Exclusions (out of scope)
- Login and authentication (optional in the brief; not implemented, to avoid a cosmetic login page)
- A server-side database, CMS or admin panel
- Blog, comments, analytics, cookies, third-party trackers
- Paid custom domain

## 2. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The Home page shows a short introduction (name, university, major, year) and a clearly visible language selector. | Must |
| FR-02 | Every page has a language selector for Kazakh, Russian and English. Switching changes all text, the page `<title>`, the meta description and the `lang` attribute without leaving the current page. | Must |
| FR-03 | The selected language is remembered when the visitor moves to another page and on the next visit. A `?lang=kk/ru/en` URL parameter overrides it. | Must |
| FR-04 | The Education page shows KBTU, the school (SITE), the major (Information Systems), the year of study and the previous high school. | Must |
| FR-05 | The Education page lists completed courses, each with an accurate one-sentence description. | Must |
| FR-06 | The Life page presents hobbies and interests, favourite books and extracurricular activity (Student Senate, Events). | Must |
| FR-07 | ~~Photo gallery with lightbox~~ — **replaced in iteration 2c** by "Life in details" (three original illustrations) and a captioned Senate photo collage. | — |
| FR-08 | The Projects & plans page shows evidence of skills (this website and skills from courses) with links only to safe public pages (GitHub). | Must |
| FR-09 | The Projects & plans page states future study and career plans. | Must |
| FR-10 | The Contact page shows the contact methods (university email, Telegram) and a short privacy statement. | Must |
| FR-11 | The Contact page has a form (name, email, message) that validates input and shows error messages in the selected language. When the input is valid, it opens a pre-filled email in the visitor's mail app. | Should |
| FR-12 | An unknown URL shows a custom 404 page in the selected language with a link back home. | Should |
| FR-13 | On narrow screens the navigation collapses into a menu button that opens and closes the menu. | Must |
| FR-14 | *(Iteration 2)* Every page has a light/dark theme switch; the choice is remembered, and the system setting is used by default. | Should |
| FR-15 | ~~*(Iteration 2)* Gallery filters~~ — **removed in iteration 2c** by my decision (see below). | — |
| FR-16 | *(Iteration 2)* The book shelf opens a dialog with title, author, genre and a short note for each book. | Could |
| FR-17 | *(Iteration 2)* Projects are shown as case studies: problem, solution, technologies, my contribution and a code link. | Should |

## 3. Non-functional requirements

| ID | Category | Requirement | Measure |
|---|---|---|---|
| NFR-01 | Responsiveness | The layout adapts from 320 px to 1920 px wide with no horizontal scrolling. | Manual check at 360, 768, 1280 and 1920 px |
| NFR-02 | Usability | Every main page is reachable in one click from the navigation; the current page is highlighted. | Manual check |
| NFR-03 | Accessibility | WCAG 2.1 AA target: alt text on all images, text contrast ≥ 4.5:1, full keyboard operation, visible focus, a skip link and `prefers-reduced-motion` support. | Lighthouse Accessibility ≥ 95; manual keyboard test |
| NFR-04 | Privacy | No phone number, home address, grades, documents or student ID in content. No cookies, analytics or third-party requests; fonts are self-hosted. | Content review; DevTools Network tab shows only own-domain requests |
| NFR-05 | Security | HTTPS only (HTTP redirects to HTTPS). No secrets in the repository. Form input is validated, and no user input is inserted as HTML. | Check `http://` redirect; `git grep` for secrets; code review |
| NFR-06 | Performance | Home page transfer size under 1.5 MB; images are WebP and lazy-loaded below the fold. | Lighthouse Performance ≥ 85 (mobile) |
| NFR-07 | Maintainability | Text content lives in one file per language, separate from HTML and CSS. No build step. README.md and AGENTS.md describe structure and conventions. | Code review |
| NFR-08 | Internationalisation | UTF-8 everywhere; the correct `lang` attribute; all Kazakh letters render in the site font; the same structure and terms in all three languages. | Check on the deployed site; translation review |
| NFR-09 | Compatibility | Works in current Chrome, Firefox, Edge and Safari and on mobile Chrome and Safari. | Manual tests |

## 4. User stories and acceptance criteria

**US-01. View an introduction.** As a visitor, I want to see who Altyngul is on the first screen, so that I understand the site at once. (FR-01)
- AC-01. Given I open the Home page, when the page loads, then I see her name, "KBTU", "Information Systems" and "3rd year" without scrolling on a 360×640 screen.

**US-02. Read in my language.** As a Kazakh-, Russian- or English-speaking visitor, I want to switch the language on any page, so that I can read everything in the language I know best. (FR-02, FR-03, NFR-08)
- AC-02. Given I am on any main page, when I choose ҚАЗ, РУС or ENG, then all visible text, the page title and the `html lang` change to that language and I stay on the same page.
- AC-03. Given I have chosen Russian, when I go to another page or reload, then that page also opens in Russian.
- AC-04. Given any page in Kazakh, when I look at the text, then the letters ә, ғ, қ, ң, ө, ұ, ү, һ, і render in the site font.

**US-03. Learn about her education.** As a teacher or recruiter, I want to see her university, major, school and completed courses, so that I can understand her background. (FR-04, FR-05)
- AC-05. Given I open Education, when I read the page, then I see KBTU, SITE, Information Systems, 3rd year, Uil Kazakh Secondary School and at least six courses with descriptions.

**US-04. Get to know her interests.** As a classmate, I want to see her hobbies, books, Senate activity and photos, so that I know what we might have in common. (FR-06, FR-07)
- AC-06. Given I open Life, when I scroll, then I see the hobbies, the book cards, the Student Senate block and the gallery.
- AC-07. *(retired with FR-07; replaced by AC-21)*
- AC-21. Given Life, when I scroll, then I see the music card with three songs, the watchlist, the Senate block with captioned photos and three "Life in details" illustrations without personal photos.

**US-05. See skills and plans.** As a recruiter or admission committee member, I want to see her skills and plans, so that I can judge whether she fits. (FR-08, FR-09)
- AC-08. Given I open Projects & plans, when I read it, then I see the website project with a working GitHub link, a list of skills and her future plans.

**US-06. Contact her.** As a visitor, I want to contact her safely, so that I can ask a question. (FR-10, FR-11, NFR-04)
- AC-09. Given I open Contact, when I look at the page, then I see a working email link, a working Telegram link and the privacy statement.
- AC-10. Given the contact form, when I submit it with an empty name, an invalid email or a message shorter than 10 characters, then the form is not submitted and an error next to each invalid field explains the problem in the current language.
- AC-11. Given valid input, when I submit, then my mail app opens with the recipient, subject and message already filled in, and nothing is sent to the website's server.

**US-07. Use it on my phone.** As a mobile visitor, I want the site to work on a small screen, so that I can read it anywhere. (FR-13, NFR-01)
- AC-12. Given a 360 px wide screen, when I open any page, then there is no horizontal scrolling and the menu button opens and closes the navigation.

**US-08. Accessible and safe browsing.** As a keyboard or screen-reader user, I want to operate the whole site, and as any visitor I want a secure connection. (NFR-03, NFR-05, FR-12)
- AC-13. Given I use only the keyboard, when I press Tab from the top, then the first stop is "Skip to content" and every link, button and form field gets a visible focus outline.
- AC-14. Given I open the `http://` address, when the page loads, then I am redirected to `https://`.
- AC-15. Given I open a URL that does not exist, when the page loads, then I see the custom 404 page with a link back home.
- AC-16. Given my system has "reduce motion" on, when I open any page, then the decorative animations are turned off.

**US-09 (iteration 2). Personal, readable portfolio.** As a visitor, I want a calm editorial design with a dark mode and richer project and life sections, so that the site feels personal and is easy to read at any time of day. (FR-14 – FR-17)
- AC-17. Given any page, when I press the theme button, then the colours switch to dark, the button state changes, and the next page opens in the same theme.
- AC-18. *(retired with FR-15)*
- AC-19. Given the book shelf, when I click a book or press Enter on it, then a dialog with author and genre opens; Esc closes it.
- AC-20. Given Projects, when I open a case study, then I see the solution and my contribution, and the code link opens GitHub.

## 5. Prioritised backlog

| # | Item | Links | Priority | Iteration |
|---|---|---|---|---|
| B-01 | Requirements, user stories, backlog | T1 | Must | 1 |
| B-02 | Content inventory, privacy classification, risk assessment | T2 | Must | 1 |
| B-03 | Sitemap, wireframes, UML, architecture | T3 | Must | 1 |
| B-04 | Page skeletons, layout, navigation, mobile menu | FR-01, FR-13 | Must | 1 |
| B-05 | i18n engine and kk/ru/en content | FR-02, FR-03 | Must | 1 |
| B-06 | Education, Life, Projects, Contact content | FR-04 to FR-10 | Must | 1 |
| B-07 | Gallery lightbox | FR-07 | Should | 1 |
| B-08 | Contact form validation | FR-11 | Should | 1 |
| B-09 | Animations with reduced-motion support | NFR-03 | Could | 1 |
| B-10 | Deploy to InfinityFree, HTTPS, 404, .htaccess | FR-12, NFR-05 | Must | 2 |
| B-11 | Test execution, traceability table, user test | T6 | Must | 2 |
| B-12 | Agentic code review and fixes | T7 | Must | 2 |
| B-13 | Translation review by me (native Kazakh) | NFR-08 | Must | 2 |
| B-14 | Report, AI evidence, demo file, reflection | T8 | Must | 3 |

## 6. Iterations and checkpoint log

| Iteration | Dates | Goal |
|---|---|---|
| 1 | 2026-12-04 | Requirements, design, first working version (local) |
| 2 | 2026-12-05 | Deployment, tests, agentic review, corrections |
| 2b | 2026-12-05 | Redesign (version 2) from my own design brief: Soft Editorial style, new Home/Education/Life/Projects layouts, dark mode, case studies |
| 3 | 2026-12-06 | Final evidence, report, submission |

Changes after each teacher supervision checkpoint (fill in with the real feedback received):

| Checkpoint | Date | Feedback received | What changed |
|---|---|---|---|
| #01 Requirements approval | | | |
| #02 Design approval | | | |
| #03 Prototype review | | | |
| #04 Quality review | | | |
| #05 Launch review | | | |

Changes in iteration 2 (from my design brief, 2026-12-05): the first version was correct but looked generic (many identical white cards, pink shadows, gradients and emoji). I wrote a brief: one editorial visual system (cream / plum / rose / blush / sage), real photos and screenshots instead of icon cards, a new motto, case studies for projects (adding my team project Student Marketplace), a roadmap for plans, dark mode and gallery filters. Existing code, pages, three languages and tests were kept (no restart from zero).

Iteration 2c (2026-12-05, my second review): Life page header with a line drawing and "Collect moments, not things"; music card with three favourite songs; Education "My next chapter" rewritten in my words (data analytics in business); "Master's degree" without "abroad"; the personal photo gallery replaced by "Life in details" illustrations (personal photos there felt strange); Senate block made visual with my event photos and two highlights (Digital Week, freshers' initiation). Gallery filters and lightbox code removed (no longer used).

Changes after reviewing version 2 on the live site (2026-12-05): removed the "Closer to nature" sticker and the small round photo from the hero; new photo for the Education block; Contact block without a photo; removed the course start date; drama/anime titles kept in their original Russian form in the Kazakh version; removed the "Becoming a better version of myself" tile; removed the word "Explorer" from the tagline.

Changes inside iteration 1 (from my own review):
- Iteration 1: the first font choice (Manrope + Unbounded) was rejected because a glyph check showed it lacks Ә, Ғ, Қ, Ң, Ұ. The site switched to Nunito + Lora, which cover all Kazakh letters (R-01, NFR-08).
