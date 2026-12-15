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
  6. The "Get the print file" button at the top runs the fit check and the warning question (roadmap #9).
  7. At 1024 px wide the sheet preview sits beside the form, not under it (roadmap #4).
  8. Old saved files (including old-style hours) still load.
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

        # 6. top print button
        await page.fill("#name2", "")
        dialogs = []
        page.on("dialog", lambda d: (dialogs.append(d.message), asyncio.ensure_future(d.dismiss())))
        await page.click("#printshortcut")
        await page.wait_for_timeout(500)
        check(any("marked in red" in m for m in dialogs), "top print button asks before exporting with red items")
        await page.fill("#name2", "Farmhouse Cafe")

        # 8. old saved files
        old = {"version": 1, "eventLine": "Old", "texts": {"turnIn": "2:00-5:30"}, "stops": [{"name": "Old Stop", "hours": "1:00–8:00"}]}
        await page.evaluate("o => { data = sanitize(o); buildForm(); buildWords(); render(); }", old)
        check(await page.evaluate("data.stops[0].hours") == "1:00–8:00" and await page.evaluate("data.stops[1].name") == "Mirabelle Farm", "old saved file loads, missing keys get defaults")

        # 7. preview beside the form at 1024 px
        tab = await browser.new_page(viewport={"width": 1024, "height": 768})
        await tab.goto(PAGE)
        await tab.wait_for_timeout(1000)
        box = await tab.evaluate("(() => { const a = document.querySelector('.editor').getBoundingClientRect(), b = document.querySelector('.preview').getBoundingClientRect(); return [a.right, b.left, a.top, b.top]; })()")
        check(box[1] >= box[0] - 1 and abs(box[2] - box[3]) < 200, f"1024 px: sheet beside the form {box}")
        await browser.close()

    print(f"\n{len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
