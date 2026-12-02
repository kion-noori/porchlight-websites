# Tools

| File | What it does |
|---|---|
| `build_site.py` | Turns one JSON file (see `example-site.json`) into a one-page draft site: HTML, themed CSS, resized photos in JPG and WebP, and a social-share image. |
| `base-styles.css` | The shared stylesheet. `build_site.py` swaps in each business's colours. |
| `make_example_assets.py` | Generates plain placeholder images so the example builds without any real photos. |
| `example-site.json` | A made-up business. Copy it to start a new draft. |
| `qa.py`, `qa_checks.js` | Phone and desktop QA with Playwright: sideways scroll, broken images, cut-off or overlapping text, the fixed Call/Text bar covering the footer, and console errors. Exits non-zero if anything fails. |
| `preview.py` | A 780x1688 phone screenshot of a page, for sharing in a text. |

## Setup

```bash
pip install pillow playwright
playwright install chromium
```

If you'd rather use an installed Chrome, set `CHROME_PATH` (for example `/usr/bin/google-chrome`).

## Build and check a draft

```bash
python tools/make_example_assets.py tools/example-assets
python tools/build_site.py tools/example-site.json --assets tools/example-assets --out template --base-url https://example.com
python tools/qa.py --dir template            # local folder
python tools/qa.py --base https://example.com/ example-lawn-co   # live URL
python tools/preview.py https://example.com/example-lawn-co/ preview.jpg
```

## Notes on the JSON file

- `photos[].n` is the file `work-<n>.jpg` in the assets folder. `crop` is optional: left, top, right, bottom as fractions of the image.
- `hero` is a background image file in the assets folder.
- `pal` holds the colour theme. Every colour is swapped into `base-styles.css`.
- For a real business, every fact (rating, review count, services, reviews) must come from that business's own Google or Facebook page and be copied exactly.
