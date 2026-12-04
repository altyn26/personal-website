/*
 * i18n.js — client-side translation engine.
 * Language priority: ?lang= URL parameter > saved choice > browser language (kk/ru, otherwise en) > Kazakh.
 * Markup contract:
 *   data-i18n="key"                 → element.textContent
 *   data-i18n-attr="alt:key;title:key2" → element attributes
 *   <body data-page="home">         → page title and meta description keys (meta.<page>.*)
 */
(function () {
  "use strict";

  var LANGS = ["kk", "ru", "en"];
  var FALLBACK = "en";
  var STORAGE_KEY = "site-lang";
  var dicts = window.SITE_I18N || {};
  var current = FALLBACK;

  function readStorage() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }
  function writeStorage(code) {
    try { window.localStorage.setItem(STORAGE_KEY, code); } catch (e) { /* storage blocked: language still works for this page */ }
  }

  function detect() {
    var fromUrl = new URLSearchParams(window.location.search).get("lang");
    if (LANGS.indexOf(fromUrl) !== -1) return fromUrl;
    var saved = readStorage();
    if (LANGS.indexOf(saved) !== -1) return saved;
    var nav = (navigator.languages || [navigator.language || ""]).filter(Boolean);
    for (var i = 0; i < nav.length; i++) {
      var short = String(nav[i]).slice(0, 2).toLowerCase();
      if (short === "kk" || short === "ru") return short;
    }
    /* Other browser languages get English (CR-09); Kazakh only when the browser reports nothing. */
    return nav.length ? "en" : "kk";
  }

  /* Translate a key; replace {placeholders} from vars. Falls back to English. */
  function t(key, vars) {
    var dict = dicts[current] || {};
    var text = dict[key];
    if (text === undefined) {
      text = (dicts[FALLBACK] || {})[key];
      console.warn("[i18n] missing key '" + key + "' for '" + current + "'");
      if (text === undefined) text = key;
    }
    if (vars) {
      Object.keys(vars).forEach(function (k) { text = text.split("{" + k + "}").join(String(vars[k])); });
    }
    return text;
  }

  function apply() {
    document.documentElement.lang = current;
    document.documentElement.classList.add("i18n-ready");

    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      nodes[i].textContent = t(nodes[i].getAttribute("data-i18n"));
    }

    var attrNodes = document.querySelectorAll("[data-i18n-attr]");
    for (var j = 0; j < attrNodes.length; j++) {
      var pairs = attrNodes[j].getAttribute("data-i18n-attr").split(";");
      for (var p = 0; p < pairs.length; p++) {
        var parts = pairs[p].split(":");
        if (parts.length === 2) attrNodes[j].setAttribute(parts[0].trim(), t(parts[1].trim()));
      }
    }

    var page = document.body.getAttribute("data-page");
    if (page) {
      document.title = t("meta." + page + ".title");
      var desc = document.querySelector('meta[name="description"]');
      if (desc) desc.setAttribute("content", t("meta." + page + ".desc"));
    }

    var buttons = document.querySelectorAll("[data-set-lang]");
    for (var b = 0; b < buttons.length; b++) {
      var on = buttons[b].getAttribute("data-set-lang") === current;
      buttons[b].setAttribute("aria-pressed", on ? "true" : "false");
    }
  }

  function setLanguage(code, save) {
    if (LANGS.indexOf(code) === -1) code = FALLBACK;
    current = code;
    if (save !== false) writeStorage(code);
    apply();
    document.dispatchEvent(new CustomEvent("langchange", { detail: { lang: code } }));
  }

  function init() {
    var buttons = document.querySelectorAll("[data-set-lang]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", function () {
        var code = this.getAttribute("data-set-lang");
        setLanguage(code);
        /* keep the URL in sync if it carried ?lang= */
        var url = new URL(window.location.href);
        if (url.searchParams.has("lang")) {
          url.searchParams.set("lang", code);
          history.replaceState(null, "", url.toString());
        }
      });
    }
    var start = detect();
    setLanguage(start, new URLSearchParams(window.location.search).has("lang"));
  }

  window.I18n = { t: t, setLanguage: setLanguage, get current() { return current; }, languages: LANGS };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
