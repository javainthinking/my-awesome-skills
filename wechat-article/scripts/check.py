"""Render out/preview.html at phone width and save strips for a visual check.

usage: python check.py <project_dir>
writes  out/check/stripN.jpg  (the article cut into 414px-wide columns, 6 per strip)
Look at every strip: overlaps, broken images, odd spacing, cards wrapping badly.
"""
import asyncio, os, sys

from PIL import Image
from playwright.async_api import async_playwright

P = os.path.abspath(sys.argv[1])
OUT = os.path.join(P, "out", "check")
os.makedirs(OUT, exist_ok=True)


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={"width": 414, "height": 900})
        await pg.goto("file://" + os.path.join(P, "out", "preview.html"))
        await pg.wait_for_timeout(800)
        broken = await pg.evaluate("[...document.images].filter(i=>!i.naturalWidth).length")
        full = os.path.join(OUT, "full.png")
        await pg.screenshot(path=full, full_page=True)
        await b.close()
    im = Image.open(full)
    W, H = im.size
    seg, per = 1400, 6
    cols = [im.crop((0, y, W, min(H, y + seg))) for y in range(0, H, seg)]
    for k in range(0, len(cols), per):
        grp = cols[k:k + per]
        s = Image.new("RGB", (W * len(grp), seg), "white")
        for j, c in enumerate(grp):
            s.paste(c, (j * W, 0))
        s.save(os.path.join(OUT, f"strip{k // per + 1}.jpg"), quality=72)
    print(f"height {H}px, broken images {broken}, strips {(len(cols) + per - 1) // per} in {OUT}")

asyncio.run(main())
