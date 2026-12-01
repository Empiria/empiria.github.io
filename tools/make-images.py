"""Render static/img/og.png and apple-touch-icon.png from the brand assets.
Run: uv run --with playwright python tools/make-images.py (needs a built Chromium)."""
import os, pathlib
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
fonts = root / "static/fonts"
logo = (root / "static/img/logo.svg").read_text()
mark = (root / "static/img/mark.svg").read_text()
css = f"""@font-face{{font-family:P;src:url(file://{fonts}/ibm-plex-sans.woff2);font-weight:400 700}}
body{{margin:0;font-family:P;background:#ECEDED;color:#13161C}}"""
og = f"""<style>{css}.c{{width:1200px;height:630px;box-sizing:border-box;padding:72px;display:flex;flex-direction:column;justify-content:space-between;border-left:24px solid #102896}}
h1{{font-size:68px;line-height:1.08;margin:0;font-weight:600;max-width:900px}}.l svg{{height:72px;width:auto}}</style>
<div class=c><div class=l>{logo}</div><h1>Current technology, working as part of your team</h1></div>"""
icon = f"""<style>{css}body{{width:180px;height:180px;background:#ECEDED;display:flex;align-items:center;justify-content:center}}svg{{width:120px;height:120px}}</style>{mark}"""
proxy = os.environ.get("HTTPS_PROXY")
with sync_playwright() as p:
    b = p.chromium.launch(proxy={"server": proxy} if proxy else None)
    for html, w, h, out in [(og, 1200, 630, "og.png"), (icon, 180, 180, "apple-touch-icon.png")]:
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content(html); pg.wait_for_timeout(300)
        pg.screenshot(path=str(root / "static/img" / out))
    b.close()
