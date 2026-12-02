"""Create plain placeholder images for the example site (no real photos anywhere).

    python tools/make_example_assets.py tools/example-assets
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path(sys.argv[1] if len(sys.argv) > 1 else "tools/example-assets")
out.mkdir(parents=True, exist_ok=True)

try:
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 44)
except OSError:
    font = ImageFont.load_default()


def tile(path, size, top, bottom, label):
    w, h = size
    im = Image.new("RGB", size)
    d = ImageDraw.Draw(im)
    for y in range(h):  # simple vertical gradient
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    box = d.textbbox((0, 0), label, font=font)
    d.text(((w - (box[2] - box[0])) / 2, (h - (box[3] - box[1])) / 2), label, fill=(255, 255, 255), font=font)
    im.save(path, quality=85)


palette = [((98, 160, 112), (46, 110, 70)), ((130, 170, 120), (60, 105, 60)), ((110, 150, 130), (50, 95, 85)),
           ((150, 175, 110), (80, 110, 55)), ((105, 165, 140), (45, 100, 80))]
sizes = [(1200, 700), (900, 1200), (900, 1200), (1000, 1000), (1000, 1000)]
for i, (size, (a, b)) in enumerate(zip(sizes, palette), start=1):
    tile(out / f"work-{i:02d}.jpg", size, a, b, f"Example photo {i}")
tile(out / "hero.jpg", (1600, 1000), (28, 66, 44), (10, 30, 18), "")
print("wrote placeholders to", out)
