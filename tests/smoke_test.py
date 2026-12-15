#!/usr/bin/env python3
"""Smoke tests for the Hunt Builder (site/index.html).

Requires:  pip install playwright && python -m playwright install chromium
Run:       python3 tests/smoke_test.py   (set CHROME_PATH to use an installed Chrome)

Checks the things that must never break:
  1. The default sheet loads with no script errors and reports "Everything fits".
  2. A too-long stop name raises a warning.
  3. The punch-count consistency check fires when the numbers disagree.
  4. The exported PDF is a single US Letter landscape page (792 x 612 pt).
  5. The phone layout does not scroll sideways at 390 px wide.
  6. The hours parser reads odd inputs (24-hour, "1pm to 8pm", "noon", bare "1-8") and never guesses silently.
  7. Old saved files (hours without AM/PM) still load and are flagged, not rewritten.
  8. The guided flow: one stop per screen, skip, check screen jumps to the problem, "Yes, use that" fixes it.
  9. At 1024 px wide the sheet preview sits beside the form, not under it.
"""
import asyncio
import base64
import os
import re
import sys
from pathlib import Path

from playwright.async_api import async_playwright

PAGE = (Path(__file__).resolve().parent.parent / "site" / "index.html").as_uri()

EXPORT_JS = """() => { const s = 300/96; const c = document.createElement('canvas');
  c.width = Math.round(W*s); c.height = Math.round(H*s);
  const ctx = c.getContext('2d'); ctx.setTransform(s,0,0,s,0,0); drawSheet(ctx, data);
  const bin = atob(c.toDataURL('image/jpeg', 0.92).split(',')[1]);
  const bytes = new Uint8Array(bin.length); for (let i=0;i<bin.length;i++) bytes[i] = bin.charCodeAt(i);
  return makePdf(bytes, c.width, c.height).arrayBuffer().then(ab => {
    let out = ''; const u = new Uint8Array(ab); for (let i=0;i<u.length;i++) out += String.fromCharCode(u[i]); return btoa(out); }); }"""


async def main() -> int:
    failures = []

    def check(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond:
            failures.append(msg)

    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None, args=["--no-sandbox"])
        page = await browser.new_page(viewport={"width": 1400, "height": 1000})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        await page.goto(PAGE)
        await page.wait_for_timeout(2500)
        check("Everything fits" in await page.inner_text("#checkmsg"), "default sheet fits")

        await page.click("#modetoggle")  # the old tests use every box on one page
        await page.fill("#name2", "The Farmhouse Cafe and Bakery Hot Cocoa Stand Extravaganza")
        check("too long" in await page.inner_text('[data-warn="2"]'), "long stop name warns")
        await page.fill("#name2", "Farmhouse Cafe")

        await page.fill("#w-badgeBig", "Punch 6!")
        check("not the same everywhere" in await page.inner_text('[data-warn="count"]'), "punch-count mismatch warns")
        await page.fill("#w-badgeBig", "Punch 7!")

        pdf = base64.b64decode(await page.evaluate(EXPORT_JS))
        check(pdf.startswith(b"%PDF-1.4"), "export is a PDF")
        check(re.search(rb"/MediaBox \[0 0 792 612\]", pdf) is not None, "PDF page is 11 x 8.5 in")
        check(pdf.count(b"/Type /Page ") == 1, "PDF has exactly one page")
        check(not errors, "no script errors (desktop)" + (f": {errors}" if errors else ""))

        ctx = await browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        phone = await ctx.new_page()
        await phone.goto(PAGE)
        await phone.wait_for_timeout(1500)
        check(await phone.evaluate("document.documentElement.scrollWidth") <= 390, "no sideways scroll on a phone")

        # 6. hours parser
        cases = {
            "1pm to 8pm": ("1:00–8:00 PM", False), "1 p.m. - 8 p.m.": ("1:00–8:00 PM", False),
            "13:00–20:00": ("1:00–8:00 PM", False), "1300-2000": ("1:00–8:00 PM", False),
            "noon-4": ("12:00–4:00 PM", False), "1-8": ("1:00–8:00 PM", True), "1 until 8": ("1:00–8:00 PM", True),
            "10-4": ("10:00 AM–4:00 PM", True), "11-2 pm": ("11:00 AM–2:00 PM", False),
            "9:30am-noon": ("9:30 AM–12:00 PM", False), "1:00–8:00 PM": ("1:00–8:00 PM", False),
            "1pm-8": ("1:00–8:00 PM", False), "4:00–4:30 PM": ("4:00–4:30 PM", False), "12:00-12:30": ("12:00–12:30 PM", True),
            "10:00-10:45": ("10:00–10:45 PM", True), "11:00–11:30 AM": ("11:00–11:30 AM", False), "9 PM-midnight": ("9:00 PM–12:00 AM", False), "13-8": ("1:00–8:00 PM", True),
        }
        for raw, (text, guessed) in cases.items():
            r = await page.evaluate("s => parseHours(s)", raw)
            check(r and r.get("text") == text and r.get("guessed") == guessed, f"hours '{raw}' -> {text} (guessed={guessed}), got {r}")
        for raw in ["", "all day", "5-2", "8pm-1pm", "25:00-26:00", "1-2-3", "13pm-8pm", "1:75-8", "closed"]:
            r = await page.evaluate("s => parseHours(s)", raw)
            check(r is None or r.get("bad"), f"hours '{raw}' is not read as a time, got {r}")

        for raw, text in {"10-4": "10 AM–4 PM", "1:00–8:00 PM": "1–8 PM", "1:30-6:30": "1:30–6:30 PM", "10:00 AM–4:00 PM": "10 AM–4 PM"}.items():
            r = await page.evaluate("s => parseHours(s, true)", raw)
            check(r and r.get("text") == text, f"stop hours '{raw}' -> {text}, got {r}")

        # 7. old saved file with old-style hours
        old = {"version": 1, "eventLine": "Old", "texts": {"turnIn": "2:00-5:30"}, "stops": [{"name": "Old Stop", "hours": "1:00–8:00"}]}
        await page.evaluate("o => { data = sanitize(o); buildForm(); buildWords(); render(); }", old)
        check(await page.evaluate("data.stops[0].hours") == "1:00–8:00", "old hours are kept as saved (not rewritten)")
        check("need a check" in await page.inner_text('[data-warn="0"]'), "old-style hours are flagged for a check")
        check("I guessed" in await page.inner_text("#hours0 + .hnote, .stop:nth-child(1) .hnote"), "old-style hours show 'I guessed'")
        await page.evaluate("data = clone(DEFAULTS); buildForm(); buildWords(); render();")

        # 8. guided flow
        g = await browser.new_page(viewport={"width": 1400, "height": 1000})
        gerrs = []
        g.on("pageerror", lambda e: gerrs.append(str(e)))
        await g.goto(PAGE)
        await g.wait_for_timeout(1500)
        check(await g.is_visible("#startstops") and not await g.is_visible("#name0"), "welcome screen shows, stops hidden")
        await g.click("#startstops")
        check(await g.is_visible("#name0") and not await g.is_visible("#name1"), "stop 1 only on the first stop screen")
        check(await g.evaluate("focusKey") == 0, "stop screen outlines its stop on the sheet")
        await g.click("#next")
        check(await g.is_visible("#name1") and "Step 2 of 13" in await g.inner_text("#proglabel"), "Next goes to stop 2")
        await g.fill("#hours1", "1-6")
        check("I guessed" in await g.inner_text(".stop:nth-child(2) .hnote"), "'1-6' asks 'I guessed...'")
        check(await g.input_value("#hours1") == "1-6", "text is not changed silently")
        await g.click(".stop:nth-child(2) .hnote button")
        check(await g.input_value("#hours1") == "1–6 PM", "Yes, use that fills the standard form")
        await g.click("#next")
        await g.fill("#hours2", "soon")
        await g.click("#skip")
        check(await g.is_visible("#w-turnIn"), "Skip goes to the words")
        await g.click("#next")
        check("Stop 3" in await g.inner_text("#checklist"), "check screen lists stop 3's unreadable hours")
        await g.click("#checklist button")
        check(await g.is_visible("#hours2"), "Fix button jumps to the stop")
        await g.fill("#hours2", "1-8 PM")
        await g.evaluate("go(12)")
        check("Everything fits" in await g.inner_text("#checklist"), "check screen is clear once fixed")
        check(not gerrs, "no script errors (guided)" + (f": {gerrs}" if gerrs else ""))

        # print shortcuts (roadmap #9)
        await g.evaluate("go(0)")
        await g.click("#startprint")
        check(await g.is_visible("#download"), "welcome 'I only need the print file' goes to the print step when everything fits")
        await g.evaluate("data.stops[0].name = ''; render(); go(3)")
        await g.click("#printshortcut")
        check("Stop 1" in await g.inner_text("#checklist"), "header print button shows the check first when something is wrong")
        await g.evaluate("data.stops[0].name = 'A'; go(1)")
        check(await g.is_visible("#printshortcut"), "print button is in the header on a stop screen")

        # roadmap #10-#13
        await g.evaluate("go(2)")
        nb = await g.evaluate("(() => { const r = document.getElementById('next').getBoundingClientRect(); return [r.bottom, innerHeight]; })()")
        check(nb[0] <= nb[1] and nb[0] > nb[1] - 100, f"Back/Next bar is pinned at the bottom of the screen {nb}")
        await g.click(".stop:nth-child(2) summary:has(.picnow)")
        await g.click(".stop:nth-child(2) .picgrid button[data-icon='camera']")
        check(await g.evaluate("data.stops[1].icon") == "camera", "picture grid changes the stop's picture")
        check(await g.evaluate("document.querySelector('.stop:nth-child(2) .picgrid button.on').dataset.icon") == "camera", "current picture is ringed")
        check(await g.is_visible("#zoomopen"), "See the sheet bigger is also on laptops")
        check("Step" in await g.inner_text("#proglabel") and "of 13" in await g.inner_text("#proglabel"), "progress counts all 13 steps")

        # 9. preview beside the form at 1024 px
        tab = await browser.new_page(viewport={"width": 1024, "height": 768})
        await tab.goto(PAGE)
        await tab.wait_for_timeout(1000)
        box = await tab.evaluate("(() => { const a = document.querySelector('.editor').getBoundingClientRect(), b = document.querySelector('.preview').getBoundingClientRect(); return [a.right, b.left, a.top, b.top]; })()")
        check(box[1] >= box[0] - 1 and abs(box[2] - box[3]) < 200, f"1024 px: sheet beside the form {box}")

        # phone: guided screen does not scroll sideways
        await phone.evaluate("go(1)")
        check(await phone.evaluate("document.documentElement.scrollWidth") <= 390, "no sideways scroll on a phone stop screen")
        await browser.close()

    print(f"\n{len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
