# T2. Content, privacy and ethics

## 1. Content inventory

Status columns: ✅ = written and reviewed, 🔍 = written and waiting for my review (native-speaker check).
All text lives in `assets/js/i18n/kk.js`, `ru.js` and `en.js`.

| Item | Page | kk | ru | en | Source | Owner |
|---|---|---|---|---|---|---|
| Navigation, buttons, skip link, footer | All | 🔍 | 🔍 | ✅ | My own text | Altyngul Baisultanova |
| Page titles and meta descriptions | All | 🔍 | 🔍 | ✅ | My own text | Altyngul Baisultanova |
| Introduction and quick facts | Home | 🔍 | 🔍 | ✅ | My answers to the planning questions | Altyngul Baisultanova |
| Motto "Every book leaves a little piece of itself with me." | Home | 🔍 | 🔍 | ✅ | My own words | Altyngul Baisultanova |
| KBTU, SITE, major, year | Education | 🔍 | 🔍 | ✅ | My own data | Altyngul Baisultanova |
| Previous school (Uil Kazakh Secondary School) | Education | 🔍 | 🔍 | ✅ | My own data | Altyngul Baisultanova |
| Six course descriptions | Education | 🔍 | 🔍 | ✅ | My own summaries | Altyngul Baisultanova |
| Six hobbies | Life | 🔍 | 🔍 | ✅ | My own text | Altyngul Baisultanova |
| Book cards (titles, authors, short notes) | Life | 🔍 | 🔍 | ✅ | Titles and authors are facts; notes are my own words. **No cover images are used** (covers are copyrighted by publishers). | Notes: Altyngul Baisultanova |
| Student Senate (Events) | Life | 🔍 | 🔍 | ✅ | My own data | Altyngul Baisultanova |
| Skills, website project, plans | Projects | 🔍 | 🔍 | ✅ | My own data | Altyngul Baisultanova |
| Contact methods, form labels, validation messages, privacy statement | Contact | 🔍 | 🔍 | ✅ | My own text | Altyngul Baisultanova |
| 404 page text | 404 | 🔍 | 🔍 | ✅ | My own text | Altyngul Baisultanova |

### Photographs, icons and external items

| File | What it shows | Source / author | Owner | Licence / permission | Other people visible |
|---|---|---|---|---|---|
| `assets/img/hero.webp` | Me on a bench near the KBTU main building | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/senate-digital.webp` | Me and a friend in the Digital Week photo frame (mirror selfie) | My personal photo | Altyngul Baisultanova | Mine; **my friend agreed** to the photo being published (confirmed 2026-12-05) | My friend (with permission); people in the far background, not identifiable |
| `assets/img/senate-arena.webp` | Me at the freshers' initiation, arena | My personal photo | Altyngul Baisultanova | Mine | Large crowd far away, not identifiable |
| `assets/img/senate-flag.webp` | SITE flag in the arena | My personal photo | Altyngul Baisultanova | Mine (the SITE emblem belongs to KBTU; shown as part of a real event photo) | Distant figures |
| `assets/img/senate-mirror.webp` | Mirror selfie with my volunteer badge in a faculty photo zone (caption: Volunteering for SITE) | My personal photo | Altyngul Baisultanova | Mine | No |
| `assets/img/reading.webp` | Me by a bookshelf | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/mountains.webp` | Me in the mountains | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/forest.webp` | Me among trees | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/park.webp` | Me on the grass in a park | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/cafe.webp` | Me in a pink café | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/study.webp` | Me in a café | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | One distant, unidentifiable person in the background |
| `assets/img/sunset.webp` | Selfie at sunset | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/curly.webp` | Selfie | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/hoodie.webp` | Me in a grey hoodie | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/peace.webp` | Selfie on a winter evening | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/night.webp` | Evening selfie by a river | My personal photo | Altyngul Baisultanova | Mine, all rights reserved | No |
| `assets/img/proj-chapter.webp` | Screenshot of my Chapter Club Flutter app | My own coursework (repo `flutter-2026-altyngul`) | Altyngul Baisultanova | Mine | No (book titles in the app are sample data) |
| `assets/img/proj-campus.webp` | Screenshot of my Smart Campus web app | My own coursework (repo `smart-campus`) | Altyngul Baisultanova | Mine; the campus data in it is fictional | No |
| `assets/img/proj-marketplace.webp` | Statistics page of the Student Marketplace team project (a page I added) | Screenshot I made from the project's local demo; all names and numbers are the project's fictional seed data | Team 11 project; page built by me | Used with the team's public repository (github.com/imcringeabl/student-marketplace) | No real people |
| Fonts Golos Text, Cormorant Garamond (`assets/fonts/`, version 2) | Typefaces | Google Fonts via the @fontsource npm packages | Their authors | SIL Open Font License 1.1 (licence files included) | — |
| Line icons (version 2) | Inline SVG icons in the pages | Drawn for this site as simple strokes (no icon library) | Altyngul Baisultanova | Part of the MIT-licensed code | — |

Excluded project: `expense-tracker-cli` on my GitHub is a fork of another developer's repository, so it is not presented as my project.

Iteration 2c: eight personal photos used only in the old gallery were removed from the site (cafe, forest, study, sunset, curly, hoodie, peace, night). A Digital Week photo with a friend was first left out; after my friend agreed, it replaced my solo Digital Week photo. The volunteer-badge selfie was removed at my request. Book covers and drama/anime posters: I asked for real covers; the AI declined to add them (copyrighted images), so the CSS spines and typographic posters stay. In iteration 2d the site got a technical option to show local cover/poster images (`assets/js/media.js`, folders `assets/images/books` and `assets/images/posters`) with a required `source` field. I will add only images I have the right or permission to use; On 2026-12-05 I added nine images myself (commit `f59f949`, authored by me) and switched them on. Sources as I recorded them:

| Item | File | Source I recorded |
|---|---|---|
| «Нежно к себе» | `assets/images/books/b1-nezhno-k-sebe.webp` | https://secrets.tbank.ru/knigi-dlya-biznesa/k-sebe-nezhno/ |
| «Большая четвёрка» | `assets/images/books/b2-bolshaya-chetvyorka.webp` | https://www.labirint.ru/books/682187/ |
| «Жизнь взаймы» | `assets/images/books/b3-zhizn-vzaymy.webp` | https://www.homosapiens.lt/lt/produktas/zhizn-vzajmy-ili-u-neba-ljubimchikov-net-imp-976591/ |
| «Тайное желание» | `assets/images/books/b4-taynoe-zhelanie.webp` | https://eksmo.ru/book/taynoe-zhelanie-ITD802294/ |
| Reply 1988 | `assets/images/posters/reply-1988.webp` | https://www.kinopoisk.ru/series/944829/ |
| Twinkling Watermelon | `assets/images/posters/twinkling-watermelon.webp` | https://www.ivi.ru/watch/mertsayuschij-arbuz |
| The Apothecary Diaries | `assets/images/posters/apothecary-diaries.webp` | old.yummyani.me (catalog page) |
| A Silent Voice | `assets/images/posters/a-silent-voice.webp` | ru.wikipedia.org (article «Форма голоса») |
| Sakamoto Days | `assets/images/posters/sakamoto-days.webp` | ru.wikipedia.org (article «Дни Сакамото») |

These covers and posters remain the property of their publishers and studios. The site names the source under each image. If a rights holder objects, the image is switched off in `media.js` (`show: false`) and the CSS cover returns immediately.

Excluded photo: one selfie with a recognisable person in the background was not used, because I don't have that person's permission. One duplicate photo was also removed. Photo metadata (EXIF, including any GPS location) was removed when the images were converted to WebP.

## 2. Classification of personal details

| Detail | Classification | Reason |
|---|---|---|
| Full name (Altyngul Baisultanova) | Public | Needed to identify the site owner |
| Patronymic (Erzhankyzy) | Omitted | Not needed |
| University, school (SITE), major, year | Public | Required content |
| Previous high school and village | Public | Required content; it identifies a school, not my home |
| Completed courses | Public | Required content |
| Grades, GPA, transcripts | Omitted | Forbidden by the brief |
| Student ID (24B031676) | Omitted from content | Private identifier. Subdomain choice: see the note below. |
| University email (a_baisultanova@kbtu.kz) | Public | Professional contact |
| Telegram username (@baisultanovaaa) | Public | Contact without exposing a phone number |
| Phone number | Omitted | Forbidden by the brief |
| Home address, date of birth, ID documents | Omitted | Forbidden by the brief |
| Hobbies, books, Student Senate role | Public | Required content |
| Personal photos (12) | Public | My own choice; no other identifiable people |
| Photos of other people | Omitted | No permission |

Subdomain note: the brief allows a subdomain like `StudentID.freedev.app`. To avoid publishing my student ID, I prefer a name-based subdomain (for example `altyngul`). Final choice is recorded in `04_Demo.txt`.

## 3. Privacy and ethical risk assessment

**Oversharing.** A personal website is public and indexed by search engines, and photos can be copied. I publish only the details marked "Public" above. Photos were stripped of location metadata. Photos that clearly show the place I live or other people were left out. The footer asks visitors not to reuse my photos.

**Copyright.** All photos are mine. In version 2 my design brief asked for real book covers and drama posters; I did not use them, because covers and posters are copyrighted by publishers and studios. The shelf uses coloured CSS book spines, and the watchlist shows only titles and years (facts). Book covers are copyrighted, so I show book titles and authors with my own notes and draw the "covers" with CSS gradients. Fonts are under the SIL Open Font License, and the licence files are in the repository. The code is my own work, created with AI assistance and reviewed by me. No third-party code libraries are used.

**False claims.** AI assistants tend to add impressive but untrue details: invented awards, projects or job titles. Every sentence on the site was checked against the facts I gave. Sections where I have little to show (projects, achievements) are kept short and honest instead of being filled with generated text.

**Bias in generated text.** Generated text can sound generic, overly promotional or culturally neutral to the point of erasing who I am. It can also translate stiffly into Kazakh. I review every Kazakh and Russian sentence myself and rewrite text that does not sound like me.

**Account security.** GitHub and InfinityFree accounts use strong unique passwords; two-factor authentication must be turned on for GitHub before launch (checked in T6). No passwords, FTP credentials or API keys are stored in the repository (`.gitignore` excludes local config files). The submission does not include any account passwords.

## 4. Contact method

The site shows my university email and my Telegram username. It shows no phone number. The contact form does not send data to any server: it only opens a pre-filled email in the visitor's own mail app. As a result, the site stores no visitor data and needs no server-side secrets.
