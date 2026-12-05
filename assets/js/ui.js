/*
 * ui.js — mobile menu, theme switch, back-to-top, scroll reveal, gallery filters,
 * photo lightbox and the book dialog. Depends on i18n.js (window.I18n) for labels.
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

  /* ---------- Gallery filters (FR-15) ---------- */
  var visibleTriggers = function () { return []; };
  function initFilters() {
    var buttons = document.querySelectorAll("[data-filter]");
    var figures = Array.prototype.slice.call(document.querySelectorAll(".gallery figure"));
    visibleTriggers = function () {
      return figures.filter(function (f) { return !f.hidden; }).map(function (f) { return f.querySelector("a"); });
    };
    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var f = btn.getAttribute("data-filter");
        buttons.forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
        figures.forEach(function (fig) { fig.hidden = !(f === "all" || fig.getAttribute("data-cat") === f); });
      });
    });
  }

  /* ---------- Gallery lightbox (FR-07, AC-07) ---------- */
  function initLightbox() {
    var box = document.getElementById("lightbox");
    if (!box) return;
    var img = box.querySelector(".lightbox-img");
    var caption = box.querySelector(".lightbox-caption");
    var btnClose = box.querySelector(".lightbox-close");
    var btnPrev = box.querySelector(".lightbox-prev");
    var btnNext = box.querySelector(".lightbox-next");
    var list = [];
    var index = 0;
    var opener = null;

    function show(i) {
      index = (i + list.length) % list.length;
      var a = list[index];
      var thumb = a.querySelector("img");
      var cap = a.parentNode.querySelector("figcaption");
      img.src = a.getAttribute("href");
      img.alt = thumb ? thumb.alt : "";
      caption.textContent = (cap ? cap.textContent.trim() + " · " : "") +
        window.I18n.t("ui.photoOf", { n: index + 1, total: list.length });
    }
    function open(a) {
      list = visibleTriggers();
      opener = a;
      box.hidden = false;
      document.body.classList.add("lightbox-open");
      show(list.indexOf(a));
      btnClose.focus();
    }
    function close() {
      box.hidden = true;
      document.body.classList.remove("lightbox-open");
      if (opener) opener.focus();
    }
    document.querySelectorAll("[data-lightbox]").forEach(function (a) {
      a.addEventListener("click", function (e) { e.preventDefault(); open(a); });
    });
    btnClose.addEventListener("click", close);
    btnPrev.addEventListener("click", function () { show(index - 1); });
    btnNext.addEventListener("click", function () { show(index + 1); });
    box.addEventListener("click", function (e) { if (e.target === box) close(); });
    document.addEventListener("keydown", function (e) {
      if (box.hidden) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowLeft") show(index - 1);
      else if (e.key === "ArrowRight") show(index + 1);
      else if (e.key === "Tab") {
        var f = [btnClose, btnPrev, btnNext];
        var pos = f.indexOf(document.activeElement);
        e.preventDefault();
        f[((e.shiftKey ? pos - 1 : pos + 1) + f.length) % f.length].focus();
      }
    });
    var startX = null;
    box.addEventListener("touchstart", function (e) { startX = e.touches[0].clientX; }, { passive: true });
    box.addEventListener("touchend", function (e) {
      if (startX === null) return;
      var dx = e.changedTouches[0].clientX - startX;
      if (Math.abs(dx) > 50) show(index + (dx < 0 ? 1 : -1));
      startX = null;
    });
    document.addEventListener("langchange", function () { if (!box.hidden) show(index); });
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

  /* ---------- Reset touch hover: remove focus ring left after tapping a photo ---------- */
  function initTouch() {
    document.addEventListener("touchend", function (e) {
      var a = e.target.closest && e.target.closest(".gallery a");
      if (a) setTimeout(function () { a.blur(); }, 400);
    }, { passive: true });
  }

  function init() {
    initMenu(); initTheme(); initScroll(); initReveal(); initFilters(); initLightbox(); initBooks(); initTouch();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
