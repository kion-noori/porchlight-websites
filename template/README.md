# Draft site template

This folder is a finished draft generated from `tools/example-site.json`, a **made-up** business called Example Lawn Co. Phone numbers are 555 numbers, reviews are fake, and images are plain placeholders.

Open `index.html` in a browser, or regenerate it:

```bash
python tools/make_example_assets.py tools/example-assets
python tools/build_site.py tools/example-site.json --assets tools/example-assets --out template
```

Layout, top to bottom: draft banner, nav, hero with call and text buttons and the Google rating, services, work photos, "what customers keep mentioning", reviews, service area map, contact, footer, and a fixed Call/Text bar on phones.
