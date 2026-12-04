#!/usr/bin/env node
/*
 * check_i18n.js — CR-08. Run from the repository root: node tools/check_i18n.js
 * 1. kk, ru and en dictionaries have exactly the same keys and no empty values.
 * 2. Every key used in the HTML (data-i18n, data-i18n-attr, meta.<page>.*) exists.
 * 3. The English fallback text in the HTML equals en.js (no drift).
 * Exit code 1 if anything is wrong.
 */
"use strict";
const fs = require("fs");
const path = require("path");
const root = path.join(__dirname, "..");
global.window = {};
for (const l of ["kk", "ru", "en"]) require(path.join(root, "assets/js/i18n", l + ".js"));
const D = window.SITE_I18N;
let errors = 0;
const fail = (msg) => { errors++; console.log("FAIL " + msg); };

const enKeys = Object.keys(D.en);
for (const l of ["kk", "ru"]) {
  const keys = Object.keys(D[l]);
  enKeys.filter((k) => !(k in D[l])).forEach((k) => fail(`${l}: missing key ${k}`));
  keys.filter((k) => !(k in D.en)).forEach((k) => fail(`${l}: extra key ${k}`));
}
for (const l of ["kk", "ru", "en"]) {
  Object.entries(D[l]).forEach(([k, v]) => { if (!String(v).trim()) fail(`${l}: empty value ${k}`); });
}

const decode = (s) => s.replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#x27;/g, "'");
const pages = fs.readdirSync(root).filter((f) => f.endsWith(".html"));
let used = 0;
for (const file of pages) {
  const html = fs.readFileSync(path.join(root, file), "utf8");
  for (const m of html.matchAll(/data-i18n="([^"]+)"[^>]*>([^<]*)</g)) {
    used++;
    const key = m[1];
    if (!(key in D.en)) { fail(`${file}: unknown key ${key}`); continue; }
    if (decode(m[2]).trim() !== D.en[key]) fail(`${file}: fallback text differs from en.js for ${key}`);
  }
  for (const m of html.matchAll(/data-i18n-attr="([^"]+)"/g)) {
    for (const pair of m[1].split(";")) {
      used++;
      const key = (pair.split(":")[1] || "").trim();
      if (!(key in D.en)) fail(`${file}: unknown attribute key ${key}`);
    }
  }
  const page = (html.match(/data-page="([^"]+)"/) || [])[1];
  if (page) for (const k of ["title", "desc"]) if (!(`meta.${page}.${k}` in D.en)) fail(`${file}: missing meta.${page}.${k}`);
}
console.log(`${pages.length} pages, ${used} key uses, ${enKeys.length} keys × 3 languages`);
console.log(errors ? `${errors} problem(s) found` : "OK: dictionaries and HTML are consistent");
process.exit(errors ? 1 : 0);
