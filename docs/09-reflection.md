# Reflection

> Draft prepared with the AI assistant from our working session. I must rewrite it in my own words before submission.

When I started, I thought vibe coding meant writing one good prompt and getting a website back. The first prompt did produce a working site in a few hours: five pages, three languages and animations. But the most important work happened after that first output, when I had to check whether the site was true, safe and really mine.

The first version looked bright and complete, but it was generic: many identical white cards, pink gradients and emoji. On the second day I wrote my own design brief, compared three directions (editorial, developer, scrapbook) and chose a "Soft Editorial" style with a cream and plum palette. I kept the existing code and the three languages instead of starting again, and I reviewed every version on the live site. I removed things that did not feel like me: a sticker on the home photo, the word "explorer", personal photos in a gallery and a section with illustrations. The site changed a lot between my first prompt and the launch, and most of those changes came from my own review, not from the AI.

Checking was the part that taught me the most. Automated tests and Lighthouse found problems that I would not have seen: with JavaScript off the page looked empty, gradient headings had low contrast, one script loaded too late, and the free host cached pages for thirty days, so updates were invisible. Several fonts did not contain Kazakh letters, which I would only have noticed after publishing. The agentic review gave eleven findings; I accepted eight, changed one and rejected two because they would send visitors' data to a third party or go against my design decisions. I learned that an AI review is useful only when every finding can be reproduced.

I also had to check content. The AI did not invent achievements, but some details needed my correction: the author of one book in my own notes was wrong, one repository on my GitHub was a fork of someone else's project, and my Kazakh text sounded unnatural in places. For the team project I described only my real role as a tester. I asked a friend before publishing a photo with her.

Some limits remain. Search engines will mostly see the English fallback text, because translation happens in the browser. The contact form depends on the visitor's mail app. The free host adds an anti-bot check and does not allow sending email. The book covers and posters belong to their publishers; I added them myself with their sources and can switch them off at any time.

Next, I want to add real results from my Data Analytics course, use photos of my own book copies instead of covers from websites, and run a user test with more people. The main thing I take from this project is that AI makes writing code fast, but the responsibility for what is published — truth, privacy, accessibility and quality — stays with me.
