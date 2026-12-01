"""Build, serve, then screenshot and check every page. Run: uv run --with playwright python tools/check.py"""
import os, pathlib, re, subprocess, sys, time, urllib.request
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
out = root / "screenshots"; out.mkdir(exist_ok=True)
site = root / ".serve"; PORT = 8099; base = f"http://localhost:{PORT}"
subprocess.run(["hugo", "--quiet", "--baseURL", base + "/", "--destination", str(site)], cwd=root, check=True)
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", str(site)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
urls = re.findall(r"<loc>http://localhost:8099(/[^<]*)</loc>", (site / "sitemap.xml").read_text())
problems = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch(proxy={"server": os.environ["HTTPS_PROXY"], "bypass": "localhost,127.0.0.1"} if os.environ.get("HTTPS_PROXY") else None)
        for theme in ("light", "dark"):
            for w in (320, 400, 768, 1280):
                ctx = b.new_context(viewport={"width": w, "height": 900})
                ctx.add_init_script(f"localStorage.setItem('theme','{theme}')")
                pg = ctx.new_page(); errs = []
                pg.on("console", lambda m: errs.append(m.text) if m.type == "error" and "youtube" not in m.text.lower() and "anvil" not in m.text.lower() else None)
                pg.on("pageerror", lambda e: errs.append(str(e)))
                for u in urls:
                    errs.clear()
                    pg.goto(base + u, wait_until="load"); pg.wait_for_timeout(250)
                    tag = f"{theme}-{w}{u.rstrip('/').replace('/', '_') or '_home'}"
                    pg.screenshot(path=str(out / f"{tag}.png"), full_page=True)
                    r = pg.evaluate("""() => ({ov: document.documentElement.scrollWidth - innerWidth, h1: document.querySelectorAll('h1').length,
                      small: [...document.querySelectorAll('a,button')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&!e.closest('p,li.x')&&e.offsetParent&&(r.height<44)&&getComputedStyle(e).display!='inline'}).map(e=>e.textContent.trim().slice(0,30)+':'+Math.round(e.getBoundingClientRect().height)),
                      logo: (() => {const l = document.querySelector('.logo'), b = l.querySelector('path').getBBox(), v = l.viewBox.baseVal, r = l.getBoundingClientRect(); return {clipped: b.x < 0 || b.y < 0 || b.x + b.width > v.width || b.y + b.height > v.height, skew: Math.abs(r.width / r.height - v.width / v.height)}})(),
                      noalt: [...document.querySelectorAll('img:not([alt])')].length, theme: document.documentElement.dataset.theme||'light'})""")
                    if r["ov"] > 0: problems.append(f"{tag}: overflow {r['ov']}px")
                    if r["logo"]["clipped"] or r["logo"]["skew"] > 0.05: problems.append(f"{tag}: logo cropped or distorted {r['logo']}")
                    if r["h1"] != 1: problems.append(f"{tag}: {r['h1']} h1")
                    if r["noalt"]: problems.append(f"{tag}: img without alt")
                    if r["theme"] != theme: problems.append(f"{tag}: theme {r['theme']}")
                    if r["small"] and w == 400: problems.append(f"{tag}: small targets {r['small'][:6]}")
                    for e in [x for x in errs if "Failed to load resource" not in x or ("talks" not in tag and "contact" not in tag)]: problems.append(f"{tag}: console {e[:120]}")
                ctx.close()
        b.close()
    for line in (root / "tools/old_urls.txt").read_text().splitlines():
        if not line.strip() or line.startswith("#"): continue
        old, new = line.split()
        stub = site / old.strip("/") / "index.html"
        if not stub.exists(): problems.append(f"old url {old}: not built"); continue
        html = stub.read_text()
        if not (new in html and ("http-equiv" in html or "canonical" in html)) and old != new:
            problems.append(f"old url {old}: does not point to {new}")
        elif not (site / new.strip("/") / "index.html").exists(): problems.append(f"old url {old}: target {new} missing")
    robots = (site / "robots.txt").read_text()
    if "Disallow: /" in robots or "Sitemap:" not in robots: problems.append("production robots.txt wrong: " + robots.strip()[:80])
    if not (site / "404.html").exists(): problems.append("no 404.html")
    for html in site.rglob("*.html"):
        t = html.read_text(); name = html.relative_to(site)
        if "http-equiv=refresh" in t: continue
        if "noindex" in t: problems.append(f"{name}: noindex in production build")
        if "mailto:" in t or re.search(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", re.sub(r"<script.*?</script>", "", t, flags=re.S)): problems.append(f"{name}: email address or mailto")
        if 'rel=canonical' in t and base not in t.split('rel=canonical')[1][:80]: problems.append(f"{name}: canonical not on baseURL")
    if 'data-anvil-embed' not in (site / "contact/index.html").read_text() or "https://contact.empiria.co.uk" not in (site / "contact/index.html").read_text(): problems.append("contact iframe missing")
    seen = set()
    for html in site.rglob("*.html"):
        for h in re.findall(r'(?:href|src)="([^"#]+)', html.read_text()):
            if h.startswith(base):
                h = h[len(base):]
            elif re.match(r"(https?:|mailto:|//|data:)", h): continue
            t = site / h.lstrip("/")
            if (h, ) in seen: continue
            seen.add((h,))
            if not (t.exists() or (t / "index.html").exists()): problems.append(f"{html.relative_to(site)}: broken {h}")
finally:
    srv.terminate()
print(len(urls), "pages;", len(problems), "problems"); print("\n".join(problems))
