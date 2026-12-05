# User test script (TC-24)

**Time:** about 10 minutes · **Participant:** a classmate or friend who has not seen the site · **Device:** their own phone, if possible

## Before you start (say this)
"I'm testing my website, not you. There are no wrong answers. Please think out loud while you do the tasks. I won't help unless you're completely stuck."

Do not show where things are. Write down what the person says and does.

## Tasks

| # | Task (read it out) | Success if… | Checks |
|---|---|---|---|
| 1 | "Open altyngul.freedev.app. In one sentence, who is this site about?" | Says name + KBTU student (+ Information Systems) | AC-01 |
| 2 | "Switch the site to the language you're most comfortable with." | Finds ҚАЗ/РУС/ENG and switches | AC-02 |
| 3 | "Find out which school Altyngul finished before university." | Finds Education → school | AC-05 |
| 4 | "Find one of her favourite books and open its description." | Finds Life → book shelf → dialog | AC-06, AC-19 |
| 5 | "Find my favourite song." (replaced the gallery task after the gallery was removed) | Finds Life → On repeat | AC-21 |
| 6 | "Find a project she made and open its code." | Projects → a project → GitHub opens | AC-08 |
| 7 | "Imagine you want to write to her. Try to send a message with the form, but first press the button with the fields empty." | Sees error messages, understands them | AC-09, AC-10 |
| 8 | "Go back to the home page." | Uses the logo or menu | AC-12 |

## After the tasks (ask)
1. On a scale from 1 (very hard) to 5 (very easy), how easy was the site to use?
2. Was anything confusing or annoying?
3. Was any text unclear or badly translated?
4. What would you change first?

## Record

| Field | Value |
|---|---|
| Date | 2026-12-05, 21:04–21:30 (remote, via Telegram) |
| Participant | Participant A — a friend who had not seen the site before |
| Device / browser | Windows laptop, desktop browser (from her screenshot) |
| Language chosen | Kazakh |
| Tasks completed | 6 of 8 answered correctly; tasks 6 and 8 were not reported |
| Ease score (1–5) | **5** — "everything is convenient and beautiful, easy to find everything" |

| Task | Completed? | Notes | Problem seen |
|---|---|---|---|
| 1 Who is the site about | Yes | "Altyngul" | — |
| 2 Switch language | Yes | "OK" — chose Kazakh | — |
| 3 School | Yes | "Ойыл қазақ орта мектебі" | — |
| 4 Favourite book | Yes | «К себе нежно» (Нежно к себе) | — |
| 5 Favourite song | Yes | "This Is the Life" | — |
| 6 Open project code | Not reported | — | Unknown |
| 7 Contact | Partly | She clicked the email address. Windows asked which app should open `mailto:`; Microsoft Edge only opened its own page, Outlook showed an error | **Visitors without a configured mail app cannot write via the link** |
| 8 Back to home | Not reported | — | Unknown |

**Problems found → what I changed:**

| Problem | Severity | Change made |
|---|---|---|
| P-01: On a computer without a mail app, the email link (mailto) does nothing useful (Edge opens a page, Outlook errors). This was a known risk of design decision DD-02. | Medium | Added a **"Copy" button** next to the email address and a hint "If your mail app doesn't open, copy the address and write from any mailbox" in three languages (D-18). Automated test added. |
| P-02: Task 7 asked to press the form button, but she clicked the address link first — the address card is the first thing on the page. | Low | Not changed: both ways are valid ways to contact me; the copy button now covers the link case. |

Evidence: screenshot of the chat with her answers (name hidden), `report/img/e-usertest.jpg`.

Privacy: the participant's name is not recorded; no photos of her.
