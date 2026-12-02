"""Take the phone preview screenshot that goes into an outreach text.

Most owners open the link on their phone, so the preview is a 390x844 phone screen
at 780x1688 (2x), saved as a JPEG.

Usage:
    python tools/preview.py https://example.com/example-lawn-co/ preview.jpg
"""
import os
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

url, dest = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    launch = {}
    if os.environ.get("CHROME_PATH"):
        launch["executable_path"] = os.environ["CHROME_PATH"]
    browser = p.chromium.launch(**launch)
    page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
    page.goto(url, wait_until="networkidle")
    page.wait_for_timeout(2000)
    page.screenshot(path="_preview.png")
    browser.close()

im = Image.open("_preview.png").convert("RGB")
im = im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.LANCZOS)  # 3x capture -> 2x
im.save(dest, quality=85, optimize=True)
print(dest, im.size)
