"""Generate a one-page draft website for a local service business from a JSON file.

Usage:
    python tools/build_site.py tools/example-site.json --assets tools/example-assets --out template

The JSON file describes one business (see tools/example-site.json for every field).
The page markup, the theme colours and the photo processing are all done here, so a
new draft is "fill in a JSON file, run one command".

All data in this repo is made up. Real drafts were built from a business's own
Google or Facebook page only.
"""
import argparse
import html
import json
import os
import re
from pathlib import Path

from PIL import Image, ImageOps

HERE = Path(__file__).resolve().parent
BASE_CSS = (HERE / "base-styles.css").read_text()

PHONE_SVG = '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2" fill="none" stroke="currentColor" stroke-linejoin="round" stroke-width="2"></path></svg>'
MARK_SVG = '<svg viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.1L3.6 17.1a1.5 1.5 0 0 0 2.1 2.1l5.7-5.7a4 4 0 0 0 5.1-5.4l-2.4 2.4-2.1-.6-.6-2.1Z" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>'
E = html.escape


def themed_css(p, extra=""):
    """Swap the base palette for this business's palette."""
    s = BASE_CSS
    swaps = [
        ("--ink:#0b1f2e", f"--ink:{p['ink']}"),
        ("--slate:#143044", f"--slate:{p['slate']}"),
        ("--accent:#1a7a86", f"--accent:{p['accent']}"),
        ("--accent-deep:#14636d", f"--accent-deep:{p['deep']}"),
        ("--sun:#e8c56b", f"--sun:{p['sun']}"),
        ("--cream:#e8f3f4", f"--cream:{p['cream']}"),
        ("--paper:#f4fbfb", f"--paper:{p['paper']}"),
        ("--mut:#4a6368", f"--mut:{p['mut']}"),
        ("--line:#cde4e6", f"--line:{p['line']}"),
        ("rgba(26,122,134,.28)", f"rgba({p['rgb']},.28)"),
        ("background:#0a1c28;color:#dceef0", f"background:{p['bar']};color:#f3efe6"),
        ("rgba(244,251,251,.94)", "rgba(255,255,255,.94)"),
        ("rgba(8,22,32,.22) 0%,rgba(8,22,32,.58) 45%,rgba(8,22,32,.92) 100%",
         f"rgba({p['ov']},.25) 0%,rgba({p['ov']},.6) 45%,rgba({p['ov']},.92) 100%"),
        ("color:#9ee0e6", f"color:{p['em']}"),
        ("#b8d8db", p["hover"]),
        ("#d4eef0", p["ico"]),
        ("#d4ecee", p["ico"]),
        ("#0b1f2e,#124a54", f"{p['ink']},{p['c2']}"),
        ("#07141c", p["foot"]),
    ]
    for old, new in swaps:
        assert old in s, f"base-styles.css no longer contains {old!r}"
        s = s.replace(old, new)
    return s + extra


def crop_box(im, crop):
    """crop is (left, top, right, bottom) as fractions of the image."""
    w, h = im.size
    return im.crop(tuple(int(v) for v in (crop[0] * w, crop[1] * h, crop[2] * w, crop[3] * h)))


def process_photo(src, dst_base, crop=None):
    im = Image.open(src).convert("RGB")
    if crop:
        im = crop_box(im, crop)
    im.thumbnail((1200, 1200))
    im.save(dst_base + ".jpg", quality=76, optimize=True, progressive=True)
    im.save(dst_base + ".webp", quality=74)


def build(c, assets_dir, out_dir, base_url):
    slug = c["slug"]
    out = Path(out_dir)
    (out / "img").mkdir(parents=True, exist_ok=True)
    assets = Path(assets_dir)

    for ph in c["photos"]:
        process_photo(str(assets / f"work-{ph['n']}.jpg"), str(out / "img" / ph["name"]), ph.get("crop"))

    hero = Image.open(assets / c["hero"]).convert("RGB")
    hero.save(out / "img" / "hero.jpg", quality=80, optimize=True, progressive=True)
    hero.save(out / "img" / "hero.webp", quality=78)

    og = Image.open(assets / f"work-{c['og']['n']}.jpg").convert("RGB")
    if c["og"].get("crop"):
        og = crop_box(og, c["og"]["crop"])
    ImageOps.fit(og, (1200, 630), Image.LANCZOS, centering=tuple(c["og"].get("center", (0.5, 0.5)))).save(
        out / "og.jpg", quality=84, optimize=True, progressive=True)

    (out / "styles.css").write_text(themed_css(c["pal"], c.get("extracss", "")))

    tel = "+1" + re.sub(r"\D", "", c["phone"])
    url = f"{base_url.rstrip('/')}/{slug}/"
    name = c["name"]

    svc = "\n".join(
        f'<article class="card"><div class="ico">{i}</div><h3>{E(t)}</h3><p>{E(d)}</p></article>'
        for i, t, d in c["services"])
    figs = "\n".join(
        f'<figure class="{p["cls"]}"><picture><source srcset="img/{p["name"]}.webp" type="image/webp"/>'
        f'<img alt="{E(p["alt"])}" loading="lazy" src="img/{p["name"]}.jpg"/></picture>'
        f'<figcaption>{E(p["cap"])}</figcaption></figure>' for p in c["photos"])
    why = "\n".join(
        f'<div class="why-item"><span class="num">{n}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>'
        for n, t, d in c["why"])
    revs = "\n".join(
        f'<blockquote class="review"><p>"{E(q, quote=False)}"</p><footer>{E(a)} · Google review</footer></blockquote>'
        for q, a in c["reviews"])

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1" name="viewport"/>
<title>{E(name)} | {E(c['titletail'])}</title>
<meta content="{E(c['desc'])}" name="description"/>
<meta content="noindex" name="robots"/>
<link href="{url}" rel="canonical"/>
<meta content="website" property="og:type"/>
<meta content="{E(name)}" property="og:title"/>
<meta content="{E(c['ogdesc'])}" property="og:description"/>
<meta content="{url}" property="og:url"/>
<meta content="{url}og.jpg" property="og:image"/>
<meta content="1200" property="og:image:width"/>
<meta content="630" property="og:image:height"/>
<meta content="summary_large_image" name="twitter:card"/>
<link href="https://fonts.googleapis.com" rel="preconnect"/><link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&amp;family=Fraunces:opsz,wght@9..144,600;9..144,700&amp;display=swap" rel="stylesheet"/>
<link href="styles.css" rel="stylesheet"/>
</head>
<body>
<div class="draftbar">Free draft by Porchlight Websites, not live yet</div>
<header class="nav" id="top">
<div class="wrap nav-in">
<a aria-label="{E(name)} home" class="brand" href="#top">
<span aria-hidden="true" class="mark">{MARK_SVG}</span>
<span class="brand-text">{E(c['brand1'])}<small>{E(c['brand2'])}</small></span>
</a>
<nav aria-label="Main" class="links">
<a href="#services">Services</a><a href="#work">Work</a><a href="#reviews">Reviews</a><a href="#area">Service area</a><a href="#contact">Contact</a>
</nav>
<a class="btn btn-sm" href="tel:{tel}">{c['phone']}</a>
</div>
</header>
<section class="hero">
<div aria-hidden="true" class="hero-bg"></div>
<div class="wrap hero-in">
<p class="eyebrow">{E(c['eyebrow'])}</p>
<h1>{c['h1']}</h1>
<p class="lead">{E(c['lead'])}</p>
<div class="cta">
<a class="btn btn-big" href="tel:{tel}">{PHONE_SVG}Call {c['phone']}</a>
<a class="btn btn-ghost btn-big" href="sms:{tel}">Text us</a>
</div>
<div class="rating">
<span><strong>{c['rating']}</strong> stars from <strong>{c['count']}</strong> Google reviews</span>
</div>
</div>
</section>
<section class="section" id="services">
<div class="wrap">
<p class="eyebrow">What we do</p>
<h2>{E(c['svch2'])}</h2>
<div class="grid services">
{svc}
</div>
</div>
</section>
<section aria-label="{E(name)} work photos" class="photos{c.get('galcls', '')}" id="work">
{figs}
</section>
<section class="section alt" id="why">
<div class="wrap">
<p class="eyebrow">{E(c['whyeye'])}</p>
<h2>What customers keep mentioning</h2>
<div class="grid why">
{why}
</div>
</div>
</section>
<section class="section" id="reviews">
<div class="wrap">
<p class="eyebrow">Real reviews</p>
<h2>Don't take our word for it</h2>
<div class="grid reviews">
{revs}
</div>
</div>
</section>
<section class="section alt area" id="area">
<div class="wrap area-in">
<div>
<p class="eyebrow">Service area</p>
<h2>{E(c['areah2'])}</h2>
<p>{E(c['areap'])}</p>
</div>
<iframe class="map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={c['mapq']}&amp;z={c['mapz']}&amp;output=embed" title="{E(c['maptitle'])}"></iframe>
</div>
</section>
<section class="section contact" id="contact">
<div class="wrap contact-in">
<div class="contact-info">
<p class="eyebrow">Get in touch</p>
<h2>Call or text for a quote</h2>
<p>{E(c['contactp'])}</p>
<a class="phone" href="tel:{tel}">{c['phone']}</a>
<p>{E(c['addr'])}</p>
<p class="small">{E(c['hours'])}</p>
</div>
</div>
</section>
<footer class="foot">
<div class="wrap foot-in">
<div><strong>{E(name)}</strong><br/>{E(c['footcity'])} · <a href="tel:{tel}">{c['phone']}</a></div>
<div class="small">© 2026 {E(name)}</div>
</div>
<div class="wrap porch">Draft site by <a href="https://porchlightwebsites.com">Porchlight Websites</a></div>
</footer>
<div class="fab"><a aria-label="Call {E(name)}" href="tel:{tel}">📞 Call</a><a aria-label="Text {E(name)}" href="sms:{tel}">💬 Text</a></div>
</body>
</html>
"""
    (out / "index.html").write_text(page)
    print(f"built {slug} -> {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("site_json", help="JSON file describing one business")
    ap.add_argument("--assets", required=True, help="folder holding work-NN.jpg photos and the hero image")
    ap.add_argument("--out", required=True, help="folder to write the finished draft into")
    ap.add_argument("--base-url", default="https://example.com", help="public URL the draft will be hosted under")
    a = ap.parse_args()
    build(json.loads(Path(a.site_json).read_text()), a.assets, a.out, a.base_url)


if __name__ == "__main__":
    main()
