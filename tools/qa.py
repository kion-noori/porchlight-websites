"""Phone and desktop QA for a draft site.

Loads a page at four screen sizes (390x844 and 360x800 phones, a 768x1024 tablet, a
1280x800 desktop), scrolls it so lazy images load, and checks for the things that went
wrong most often when building drafts by hand:

  * sideways scrolling or elements poking out of the screen
  * broken images and failed requests
  * text that is cut off or overlapping other text
  * the fixed Call/Text bar covering the footer
  * console errors

Usage:
    # a folder on disk (served on a temporary local web server)
    python tools/qa.py --dir template

    # a live URL
    python tools/qa.py --base https://example.com/ example-lawn-co

Results go to qa-output/qa-results.json, plus a top-of-page and full-page
screenshot per screen size.

Set CHROME_PATH to use a specific Chrome; otherwise Playwright's own Chromium is used.
"""
import argparse
import http.server
import json
import os
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

CHECKS = (Path(__file__).resolve().parent / "qa_checks.js").read_text()
VIEWPORTS = [(390, 844, True), (360, 800, True), (768, 1024, True), (1280, 800, False)]


def serve(directory):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(directory), **kwargs)

        def log_message(self, *args):
            pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Quiet)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/"


def summarize(r):
    problems = []
    if r["scrollW"] > r["W"] + 1:
        problems.append(f"sideways scroll ({r['scrollW']} > {r['W']})")
    for key in ("broken", "wide", "cut", "overlap", "console", "badresp"):
        if r.get(key):
            problems.append(f"{key}: {r[key][:3]}")
    if r.get("bar", {}).get("covered"):
        problems.append("fixed bar covers the footer")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slugs", nargs="*", default=[""], help="paths under the base URL (default: the root page)")
    ap.add_argument("--base", help="base URL, e.g. https://example.com/")
    ap.add_argument("--dir", help="folder to serve locally instead of using --base")
    ap.add_argument("--out", default="qa-output", help="where to write results and screenshots")
    a = ap.parse_args()
    if bool(a.base) == bool(a.dir):
        ap.error("give exactly one of --base or --dir")

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    srv = None
    base = a.base
    if a.dir:
        srv, base = serve(a.dir)

    results, failed = {}, False
    with sync_playwright() as p:
        launch = {"args": ["--no-sandbox"]}
        if os.environ.get("CHROME_PATH"):
            launch["executable_path"] = os.environ["CHROME_PATH"]
        browser = p.chromium.launch(**launch)
        for slug in a.slugs:
            name = slug.strip("/") or "home"
            for w, h, mobile in VIEWPORTS:
                ctx = browser.new_context(viewport={"width": w, "height": h}, is_mobile=mobile,
                                          has_touch=mobile, device_scale_factor=1)
                pg = ctx.new_page()
                errs, bad = [], []
                pg.on("console", lambda m, errs=errs: errs.append(m.text[:150]) if m.type == "error" else None)
                pg.on("pageerror", lambda e, errs=errs: errs.append("PAGEERROR " + str(e)[:150]))
                pg.on("response", lambda r, bad=bad: bad.append(f"{r.status} {r.url[:100]}") if r.status >= 400 else None)
                try:
                    pg.goto(base + slug + ("/" if slug and not slug.endswith("/") else ""),
                            wait_until="networkidle", timeout=45000)
                except Exception as e:  # keep going; report it
                    errs.append("GOTO " + str(e)[:100])
                pg.screenshot(path=str(out / f"{name}-{w}x{h}-top.jpg"), type="jpeg", quality=70)
                r = pg.evaluate(CHECKS)
                pg.wait_for_timeout(500)
                pg.screenshot(path=str(out / f"{name}-{w}x{h}-full.jpg"), type="jpeg", quality=60, full_page=True)
                # Map tiles and fonts come from third parties; ignore their failures offline.
                r["console"] = [e for e in errs if "maps" not in e and "fonts" not in e and "Failed to load resource" not in e]
                r["badresp"] = [b for b in bad if "google" not in b]
                results[f"{name}@{w}"] = r
                problems = summarize(r)
                failed |= bool(problems)
                print(f"{name:<24}{w:>5}px  " + ("OK" if not problems else "; ".join(problems)))
                ctx.close()
        browser.close()
    (out / "qa-results.json").write_text(json.dumps(results, indent=1))
    if srv:
        srv.shutdown()
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
