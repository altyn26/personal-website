/*
 * ui.js — mobile menu, theme switch, back-to-top, scroll reveal, the book dialog
 * and optional local cover/poster images (configured in media.js). Depends on i18n.js (window.I18n) for labels.
 */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var THEME_KEY = "site-theme";

  /* ---------- Mobile menu (FR-13) ---------- */
  function initMenu() {
    var toggle = document.querySelector(".menu-toggle");
    var nav = document.getElementById("site-nav");
    if (!toggle || !nav) return;
    function setOpen(open) {
      /* The visible text "Menu" is the accessible name; aria-expanded tells the state (CR-04). */
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.classList.toggle("menu-open", open);
    }
    toggle.addEventListener("click", function () { setOpen(toggle.getAttribute("aria-expanded") !== "true"); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") { setOpen(false); toggle.focus(); }
    });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
    window.matchMedia("(min-width: 961px)").addEventListener("change", function (mq) { if (mq.matches) setOpen(false); });
  }

  /* ---------- Light / dark theme (FR-14) ---------- */
  function initTheme() {
    var btn = document.querySelector(".theme-toggle");
    if (!btn) return;
    function current() { return document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light"; }
    function apply(theme, save) {
      document.documentElement.setAttribute("data-theme", theme);
      btn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
      var meta = document.querySelector('meta[name="theme-color"]');
      if (meta) meta.setAttribute("content", theme === "dark" ? "#1d1722" : "#f8f3ec");
      if (save) { try { localStorage.setItem(THEME_KEY, theme); } catch (e) { /* storage blocked */ } }
    }
    apply(current(), false);
    btn.addEventListener("click", function () { apply(current() === "dark" ? "light" : "dark", true); });
  }

  /* ---------- Header border + back-to-top ---------- */
  function initScroll() {
    var header = document.querySelector(".site-header");
    var top = document.querySelector(".to-top");
    function onScroll() {
      var y = window.scrollY;
      if (header) header.classList.toggle("scrolled", y > 8);
      if (top) top.classList.toggle("show", y > 700);
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    if (top) top.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" });
      var main = document.getElementById("main");
      if (main) main.focus({ preventScroll: true });
    });
  }

  /* ---------- Reveal on scroll ---------- */
  function initReveal() {
    var items = document.querySelectorAll(".reveal");
    if (reduceMotion || !("IntersectionObserver" in window)) {
      items.forEach(function (el) { el.classList.add("visible"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("visible"); io.unobserve(entry.target); }
      });
    }, { threshold: 0.1, rootMargin: "0px 0px -40px 0px" });
    items.forEach(function (el, i) { el.style.setProperty("--delay", (i % 4) * 70 + "ms"); io.observe(el); });
  }

  /* ---------- Book dialog (FR-16) ---------- */
  function initBooks() {
    var dialog = document.getElementById("book-dialog");
    if (!dialog || typeof dialog.showModal !== "function") return;
    var fields = ["t", "o", "a", "g", "d"];
    var current = null;
    function fill() {
      fields.forEach(function (f) {
        var el = dialog.querySelector('[data-book="' + f + '"]');
        if (el) el.textContent = window.I18n.t("book." + current + "." + f);
      });
      /* image source line, only when a cover image is shown */
      var src = dialog.querySelector('[data-book="src"]');
      var btn = document.querySelector('[data-book-id="' + current + '"]');
      var info = mediaInfo("books", current);
      if (src) src.textContent = (btn && btn.classList.contains("has-cover") && info && info.source)
        ? window.I18n.t("media.source") + ": " + info.source : "";
    }
    document.querySelectorAll("[data-book-id]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        current = btn.getAttribute("data-book-id");
        fill();
        dialog.showModal();
      });
    });
    dialog.querySelector(".dialog-close").addEventListener("click", function () { dialog.close(); });
    dialog.addEventListener("click", function (e) { if (e.target === dialog) dialog.close(); });
    document.addEventListener("langchange", function () { if (dialog.open && current) fill(); });
  }

  /* ---------- Optional local images (media.js) ---------- */
  function mediaInfo(group, id) {
    var m = window.SITE_MEDIA && window.SITE_MEDIA[group];
    return m && m[id] ? m[id] : null;
  }
  function initMedia() {
    function attach(el, group, id) {
      var info = mediaInfo(group, id);
      if (!info || !info.show || !info.file) return;          /* keep the CSS design */
      var img = new Image();
      img.className = "cover-img";
      img.alt = "";                                           /* decorative: the text stays in the page */
      img.decoding = "async";
      img.addEventListener("load", function () {
        el.insertBefore(img, el.firstChild);
        el.classList.add("has-cover");
        if (group === "posters" && info.source) {
          var credit = document.createElement("small");
          credit.className = "credit";
          var label = function () { credit.textContent = window.I18n.t("media.source") + ": " + info.source; };
          label();
          document.addEventListener("langchange", label);
          el.appendChild(credit);
        }
      });
      img.addEventListener("error", function () { /* missing file: fall back silently to the CSS cover */ });
      img.src = info.file;
    }
    document.querySelectorAll("[data-book-id]").forEach(function (el) { attach(el, "books", el.getAttribute("data-book-id")); });
    document.querySelectorAll("[data-poster-id]").forEach(function (el) { attach(el, "posters", el.getAttribute("data-poster-id")); });
  }

  function init() {
    initMenu(); initTheme(); initScroll(); initReveal(); initMedia(); initBooks();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
