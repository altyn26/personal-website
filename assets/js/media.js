/*
 * media.js — optional local images for the book shelf and the watchlist (Life page).
 *
 * How to add an image (only files you have the right or permission to use):
 *   1. Put the file into assets/images/books/ or assets/images/posters/ using the name in "file".
 *      Recommended: WebP or JPEG, portrait 2:3, about 400×600 px, under 80 KB.
 *   2. Set "show" to true.
 *   3. Write where the image comes from in "source" (e.g. "Photo of my own copy",
 *      "Publisher press kit, used with permission"). It is shown on the site.
 * If "show" is false, the file is missing or fails to load, the minimalist CSS cover stays.
 * Images are decorative (alt=""): titles and authors stay in the page text for screen readers.
 */
window.SITE_MEDIA = {
  books: {
    b1: { file: "assets/images/books/b1-nezhno-k-sebe.webp", show: true, source: "secrets.tbank.ru" },
    b2: { file: "assets/images/books/b2-bolshaya-chetvyorka.webp", show: true, source: "Лабиринт (labirint.ru)" },
    b3: { file: "assets/images/books/b3-zhizn-vzaymy.webp", show: true, source: "homosapiens.lt" },
    b4: { file: "assets/images/books/b4-taynoe-zhelanie.webp", show: true, source: "Эксмо (eksmo.ru)" }
  },
  posters: {
    reply: { file: "assets/images/posters/reply-1988.webp", show: true, source: "Кинопоиск" },
    melon: { file: "assets/images/posters/twinkling-watermelon.webp", show: true, source: "Иви (ivi.ru)" },
    apo:   { file: "assets/images/posters/apothecary-diaries.webp", show: true, source: "yummyani.me" },
    voice: { file: "assets/images/posters/a-silent-voice.webp", show: true, source: "Википедия" },
    saka:  { file: "assets/images/posters/sakamoto-days.webp", show: true, source: "Википедия" }
  }
};
