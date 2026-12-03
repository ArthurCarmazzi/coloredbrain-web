# Rebuild public/img/colored-brain-share.jpg from colored-brain-share.html
# Usage (from repo root): python3 tools/share-images/build.py
import pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).resolve().parent
out = here.parent.parent / "public" / "img" / "colored-brain-share.jpg"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
    pg.goto((here / "colored-brain-share.html").as_uri(), wait_until="networkidle")
    pg.evaluate("document.fonts.ready")
    pg.screenshot(path=str(out), type="jpeg", quality=88, clip={"x": 0, "y": 0, "width": 1200, "height": 630})
    b.close()
print("wrote", out)
