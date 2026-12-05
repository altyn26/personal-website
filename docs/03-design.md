# T3. Software design

## 1. Sitemap

```mermaid
flowchart TD
    H["Home<br/>index.html"] --> E["Education<br/>education.html"]
    H --> L["Life & interests<br/>life.html"]
    H --> P["Projects & plans<br/>projects.html"]
    H --> C["Contact<br/>contact.html"]
    X["404<br/>404.html"] -.-> H
```

Source: `docs/diagrams/sitemap.mmd`. All five main pages are linked from the header on every page (flat structure, one click to any page). The 404 page is shown by the server for unknown URLs.

## 2. Low-fidelity wireframes

> Version 2 keeps the same frame (header with logo, navigation, language and theme switch; content; footer). Home now has: text left + arched photo right, "Currently learning" strip, "A little introduction" with facts, four large image blocks, and the dark motto block. The wireframes below are from version 1.

### Desktop (≥ 900 px)

```
+--------------------------------------------------------------------+
| [Altyngul]   Home  Education  Life  Projects  Contact  [ҚАЗ|РУС|ENG]|
+--------------------------------------------------------------------+
|                                                                    |
|  Hi, I'm Altyngul                          +------------------+    |
|  Information Systems student at KBTU       |                  |    |
|  Short introduction paragraph ...          |   hero photo     |    |
|  [My education]  [Say hello]               |   (rounded)      |    |
|  (KBTU·SITE) (3rd year) (From Uil)         |                  |    |
|                                            +------------------+    |
+--------------------------------------------------------------------+
|  Explore                                                           |
|  +------------+ +------------+ +------------+ +------------+       |
|  | Education  | | Life       | | Projects   | | Contact    |       |
|  | text  ->   | | text  ->   | | text  ->   | | text  ->   |       |
|  +------------+ +------------+ +------------+ +------------+       |
+--------------------------------------------------------------------+
|  "Every book leaves a little piece of itself with me."             |
+--------------------------------------------------------------------+
| footer: © 2026 · photos are personal · built with AI assistance    |
+--------------------------------------------------------------------+
```

Inner pages share this frame: page heading and lead → content sections as card grids (courses, hobbies, books, skills) → footer. Education adds a vertical timeline (School → KBTU → Master's). Life adds a masonry-style photo gallery. Contact uses two columns: contact links and privacy on the left, the form on the right.

### Mobile (≤ 600 px)

```
+------------------------+
| [Altyngul]     [≡ Menu]|
| [ҚАЗ | РУС | ENG]      |
+------------------------+
|  hero photo            |
|                        |
|  Hi, I'm Altyngul      |
|  IS student at KBTU    |
|  intro ...             |
|  [My education]        |
|  [Say hello]           |
|  (KBTU·SITE)(3rd year) |
+------------------------+
|  Explore               |
|  +------------------+  |
|  | Education     -> |  |
|  +------------------+  |
|  | Life          -> |  |
|  +------------------+  |
|  ... one column ...    |
+------------------------+
| footer                 |
+------------------------+
```

On mobile, the menu button opens the navigation as a full-width panel. The language switcher stays visible at all times so it is never more than one tap away. Card grids collapse to one column; the gallery collapses to two columns.

## 3. Architecture

The site is a **static multi-page website with client-side internationalisation**. It has no server code, no database and no build step.

```
site/
├── index.html, education.html, life.html, projects.html, contact.html, 404.html
├── .htaccess                 # HTTPS redirect, 404 page, caching, security headers
├── assets/
│   ├── css/fonts.css         # @font-face for self-hosted fonts
│   ├── css/style.css         # all styles (design tokens as CSS variables)
│   ├── js/i18n/kk.js         # Kazakh dictionary   } content, separate
│   ├── js/i18n/ru.js         # Russian dictionary  } from presentation
│   ├── js/i18n/en.js         # English dictionary  }
│   ├── js/i18n.js            # translation engine
│   ├── js/ui.js              # navigation, scroll reveal, gallery lightbox
│   ├── js/contact.js         # contact form validation and mailto
│   ├── fonts/                # Nunito, Lora (woff2) + licences
│   └── img/                  # WebP photos
└── docs/                     # requirements, design, diagrams, tests, AI log
```

**Page structure.** Every page uses the same semantic frame: `header` with `nav`, `main#main`, and `footer`. Each translatable element carries a `data-i18n="key"` attribute (text) or a `data-i18n-attr="alt:key"` attribute (attributes such as `alt`, `aria-label`, `content`, `placeholder`). The English text is also written directly in the HTML, so the page is still readable if JavaScript fails.

**Language switching.** `i18n.js` picks the language in this order: the `?lang=` URL parameter, then the choice saved in `localStorage`, then the browser language (`kk`/`ru`), then Kazakh by default. It then replaces every `data-i18n` text and attribute, updates `<html lang>`, the `<title>` and the meta description, and marks the active button with `aria-pressed="true"`. If a key is missing in a language, the English text is used and a warning is printed to the console. This makes untranslated keys easy to find in tests.

**Storage.** The only data stored is the language code under the `localStorage` key `site-lang`. No cookies are set. Storage access is wrapped in `try/catch`, because some private-browsing modes block it.

**Contact form.** `contact.js` validates the form in the browser and then builds a `mailto:` link with `encodeURIComponent`. Nothing is sent to the server, because InfinityFree free hosting does not allow PHP `mail()`.

### 3.1 Sequence diagram: switching the language

Source: `docs/diagrams/sequence-language-switch.mmd`

```mermaid
sequenceDiagram
    actor V as Visitor
    participant B as Browser (page)
    participant I as i18n.js
    participant D as Dictionaries (kk/ru/en.js)
    participant S as localStorage

    V->>B: Open contact.html
    B->>I: DOMContentLoaded → init()
    I->>I: read ?lang= from URL
    alt no URL parameter
        I->>S: getItem("site-lang")
        S-->>I: "ru" or null
    end
    I->>D: dictionary for chosen language
    D-->>I: { key: text }
    I->>B: replace [data-i18n] texts and attributes,<br/>set html lang, title, meta description
    V->>B: Click "ҚАЗ"
    B->>I: setLanguage("kk")
    I->>S: setItem("site-lang", "kk")
    I->>B: re-render all texts, aria-pressed on ҚАЗ
    I-->>B: dispatch "langchange" event
    B->>B: contact.js re-translates visible error messages
```

### 3.2 Component diagram

Source: `docs/diagrams/components.mmd`

```mermaid
classDiagram
    direction LR
    class HTMLPage {
        +header / nav
        +main#main
        +footer
        +data-i18n attributes
    }
    class I18n {
        +languages = [kk, ru, en]
        +current : string
        +init()
        +setLanguage(code)
        +t(key) string
        -detect() string
        -apply()
    }
    class Dictionaries {
        +kk : Map~key, text~
        +ru : Map~key, text~
        +en : Map~key, text~
    }
    class UI {
        +initMenu()
        +initTheme()
        +initScroll()
        +initReveal()
        +initFilters()
        +initLightbox()
        +initBooks()
    }
    class ContactForm {
        +validate() bool
        +showErrors()
        +openMailClient()
    }
    class Storage {
        <<browser localStorage>>
        site-lang
        site-theme
    }
    class StyleSheet {
        <<style.css + fonts.css>>
        design tokens
        responsive layout
        reduced-motion rules
    }
    HTMLPage --> I18n : loads
    HTMLPage --> UI : loads
    HTMLPage --> ContactForm : loads (contact page only)
    HTMLPage --> StyleSheet : styled by
    I18n --> Dictionaries : reads
    I18n --> Storage : saves language
    UI --> Storage : saves theme
    ContactForm --> I18n : t(key) for error messages
    UI --> I18n : t(key) for lightbox labels
```

## 4. Design decisions and trade-offs

**DD-01. Static HTML + client-side i18n instead of PHP pages per language.**
- Chosen: one HTML file per page; JavaScript swaps the text from three dictionary files.
- Benefits: no server logic to secure; works on any host and can be opened locally; content is separate from markup; adding a language means adding one file.
- Trade-offs: search engines mostly index the English fallback text, and there are no separate URLs per language (partly fixed with the `?lang=` parameter). Visitors without JavaScript see English only.
- Rejected alternative: `/kk/`, `/ru/`, `/en/` folders with PHP includes. Better for SEO, but it triples the HTML and adds server code that has to be maintained and secured.

**DD-02. `mailto:` contact form instead of server-side sending.**
- Chosen: validate in the browser, then open the visitor's mail app.
- Benefits: no visitor data stored; no SMTP password on the server; nothing to spam.
- Trade-offs: needs a configured mail app on the visitor's device. Mitigated by showing the email address and Telegram next to the form.

**DD-03. Self-hosted fonts chosen by Kazakh glyph coverage.**
- Chosen (v1): Nunito (body) and Lora (headings); (v2): Golos Text (body) and Cormorant Garamond (display). Served from the site itself.
- Benefits: no requests to Google (privacy, NFR-04); guaranteed Kazakh letters (NFR-08).
- Trade-offs: about 250 KB of font files in the repository; the files must be updated manually.
- Evidence: Manrope and Unbounded were rejected after a fontTools check found them missing Ә, Ғ, Қ, Ң, Ұ.

**DD-04. No authentication.**
- The brief makes login optional and gives no credit for a cosmetic login. No private content is published, so there is nothing to protect. This removes a whole class of security risks.

**DD-05. Version 2: one editorial visual system instead of many card styles (iteration 2).**
- Chosen: "Soft Editorial" — cream background, plum text, rose accent, blush and sage supports; display serif (Cormorant Garamond) with a calm sans body (Golos Text); thin borders, modest radii, line icons; each page has its own composition (Home hero + feature blocks, Education timeline + expandable courses, Life bento grid + book shelf + filtered gallery, Projects featured case + case studies + roadmap, Contact business card).
- Benefits: the site reads like a personal magazine, not a template; fewer repeated components; better contrast (all text ≥ 4.8:1 in light and dark).
- Trade-offs: a second font pair had to be checked for Kazakh letters again (Fraunces and DM Serif Display were rejected: 0 of 18 Kazakh letters); more page-specific CSS.

**DD-06. Dark mode with CSS variables.**
- Chosen: all colours are CSS variables; `data-theme="dark"` swaps them. A 1-line inline script in `<head>` applies the saved or system theme before the first paint (no white flash). Its SHA-256 hash is in the CSP, so no `'unsafe-inline'` is needed.
- Trade-off: the inline script must stay byte-identical with the hash; `gen` script updates `.htaccess` automatically.

**DD-07. Optional local cover and poster images with a CSS fallback (iteration 2d).**
- Chosen: `assets/js/media.js` lists one file path, an on/off switch (`show`) and a `source` field for each book and each watchlist item. `ui.js` loads an image only when `show` is true; it is inserted only after it has loaded, so a missing file silently keeps the minimalist CSS cover. Images use `object-fit: cover`, keep the 3D spine, hover animation and dialog, and are decorative (`alt=""`) because titles stay in the text. The source is shown in the book dialog and on the poster, in the current language.
- Folders: `assets/images/books/`, `assets/images/posters/`. Images are added by me only when I have the right or permission to use them; the AI assistant does not download or insert third-party covers.
- Trade-off: one extra small script on the Life page; `media.js` must load before `ui.js` (found by tests, D-16).

## 5. Reuse and licences

| Reused component | Where | Licence |
|---|---|---|
| Golos Text font (@fontsource/golos-text) | `assets/fonts/golos-text-*` | SIL OFL 1.1 — `assets/fonts/OFL-GolosText.txt` |
| Cormorant Garamond font (@fontsource/cormorant-garamond) | `assets/fonts/cormorant-garamond-*` | SIL OFL 1.1 — `assets/fonts/OFL-CormorantGaramond.txt` |
| Mermaid (diagram syntax only, rendered by GitHub) | `docs/diagrams/*.mmd` | MIT (not shipped with the site) |

No JavaScript or CSS frameworks are used; all code is original to this project.
