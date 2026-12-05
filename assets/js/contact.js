/*
 * contact.js — validates the contact form and opens a pre-filled email (FR-11, AC-10, AC-11).
 * Nothing is sent to the server: InfinityFree free hosting does not allow PHP mail().
 * User input is only placed into a mailto: URL with encodeURIComponent, never into HTML.
 */
(function () {
  "use strict";

  var RECIPIENT = "a_baisultanova@kbtu.kz";
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var LIMITS = { name: [2, 80], email: [6, 120], message: [10, 2000] };

  function init() {
    var form = document.getElementById("contact-form");
    if (!form) return;
    var status = document.getElementById("form-status");
    var fields = {
      name: form.elements.namedItem("name"),
      email: form.elements.namedItem("email"),
      message: form.elements.namedItem("message")
    };
    var errors = {};

    function check(name) {
      var value = fields[name].value.trim();
      var min = LIMITS[name][0];
      var max = LIMITS[name][1];
      if (name === "email") return EMAIL_RE.test(value) && value.length <= max ? null : "form.err.email";
      if (value.length < min || value.length > max) return "form.err." + name;
      return null;
    }

    function render() {
      Object.keys(fields).forEach(function (name) {
        var el = fields[name];
        var msg = document.getElementById(name + "-error");
        if (errors[name]) {
          el.setAttribute("aria-invalid", "true");
          msg.textContent = window.I18n.t(errors[name]);
        } else {
          el.removeAttribute("aria-invalid");
          msg.textContent = "";
        }
      });
    }

    Object.keys(fields).forEach(function (name) {
      fields[name].addEventListener("blur", function () {
        if (fields[name].value.trim() === "") return;
        errors[name] = check(name);
        render();
      });
      fields[name].addEventListener("input", function () {
        if (errors[name]) { errors[name] = check(name); render(); }
      });
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var firstBad = null;
      Object.keys(fields).forEach(function (name) {
        errors[name] = check(name);
        if (errors[name] && !firstBad) firstBad = fields[name];
      });
      render();

      if (firstBad) {
        status.className = "form-status error";
        status.setAttribute("data-key", "form.err.summary");
        status.textContent = window.I18n.t("form.err.summary");
        firstBad.focus();
        return;
      }

      var body = fields.message.value.trim() + "\n\n— " + fields.name.value.trim() + " <" + fields.email.value.trim() + ">";
      var href = "mailto:" + RECIPIENT +
        "?subject=" + encodeURIComponent(window.I18n.t("form.subject")) +
        "&body=" + encodeURIComponent(body);

      status.className = "form-status ok";
      status.setAttribute("data-key", "form.ok");
      status.textContent = window.I18n.t("form.ok");
      window.location.href = href;
    });

    /* re-translate visible messages when the language changes */
    document.addEventListener("langchange", function () {
      render();
      var key = status.getAttribute("data-key");
      if (key && status.textContent) status.textContent = window.I18n.t(key);
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();

/* Copy-email button (TC-24 finding): helps visitors whose computer has no mail app set up. */
(function () {
  "use strict";
  function init() {
    document.querySelectorAll("[data-copy]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var text = btn.getAttribute("data-copy");
        function done() {
          btn.textContent = window.I18n.t("contact.copied");
          btn.classList.add("copied");
          setTimeout(function () { btn.textContent = window.I18n.t("contact.copy"); btn.classList.remove("copied"); }, 2000);
        }
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(done, function () { window.prompt("", text); });
        } else {
          var ta = document.createElement("textarea");
          ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
          document.body.appendChild(ta); ta.select();
          try { document.execCommand("copy"); done(); } catch (e) { /* user can still select the address */ }
          document.body.removeChild(ta);
        }
      });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
