import sys, json
from playwright.sync_api import sync_playwright
BASE = "http://localhost:8000/"
pages = ["index.html", "education.html", "life.html", "projects.html", "contact.html", "404.html"]
langs = sys.argv[1].split(",") if len(sys.argv) > 1 else ["kk"]
report = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for vp, (w, h) in {"desktop": (1366, 850), "mobile": (375, 740)}.items():
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, reduced_motion="reduce")
        for lang in langs:
            for pg in pages:
                page = ctx.new_page()
                msgs = []
                page.on("console", lambda m: msgs.append(f"{m.type}: {m.text}") if m.type in ("error", "warning") else None)
                page.on("pageerror", lambda e: msgs.append(f"pageerror: {e}"))
                page.goto(BASE + pg + "?lang=" + lang, wait_until="networkidle")
                page.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
                page.wait_for_load_state("networkidle")
                page.wait_for_timeout(500)
                info = page.evaluate("""() => ({
                  lang: document.documentElement.lang, title: document.title,
                  overflow: document.documentElement.scrollWidth - window.innerWidth,
                  fontKz: document.fonts.check('16px "Golos Text"', 'ӘҒҚҢӨҰҮҺІ') && document.fonts.check('600 16px "Cormorant Garamond"', 'ӘҒҚҢӨҰҮҺІ'),
                  missingAlt: [...document.images].filter(i => !i.alt).length,
                  brokenImg: [...document.images].filter(i => i.complete && i.naturalWidth === 0 && !i.src.startsWith('data:')).length
                })""")
                info.update(vp=vp, page=pg, msgs=msgs)
                report.append(info)
                page.screenshot(path=f"/home/claude/shots/{vp}-{lang}-{pg.replace('.html','')}.png", full_page=True)
                page.close()
        ctx.close()
    b.close()
for r in report:
    flag = "OK" if (r["overflow"] <= 0 and not r["msgs"] and r["fontKz"] and not r["missingAlt"] and not r["brokenImg"]) else "CHECK"
    print(flag, r["vp"], r["page"], r["lang"], "|", r["title"], "| overflow", r["overflow"], "| kzfont", r["fontKz"], "| alt-missing", r["missingAlt"], "| broken", r["brokenImg"], r["msgs"][:3])
