#!/usr/bin/env python3
"""Build site/index.html from src/template.html.

The builder ships as ONE self-contained HTML file. This script inlines:
  - src/geo.json          traced Dunstable town-center map geometry
  - src/fonts/*.b64       offline fallback subsets of Chewy and Nunito

Usage:  python3 scripts/build.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "site" / "index.html"


def main() -> None:
    html = (SRC / "template.html").read_text(encoding="utf-8")
    geo = json.loads((SRC / "geo.json").read_text(encoding="utf-8"))
    replacements = {
        "__GEO__": json.dumps(geo, separators=(",", ":")),
        "__CHEWY__": (SRC / "fonts" / "chewy.b64").read_text().strip(),
        "__NUNITO__": (SRC / "fonts" / "nunito.b64").read_text().strip(),
    }
    for key, value in replacements.items():
        if html.count(key) != 1:
            raise SystemExit(f"Expected exactly one {key} placeholder in template.html, found {html.count(key)}")
        html = html.replace(key, value)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
