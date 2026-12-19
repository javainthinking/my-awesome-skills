"""List candidate portrait photos and build a numbered contact sheet to look at.
usage: pick_photos.py <photo_dir> <out_sheet.jpg>
Prints: index, path, WxH, orientation. HEIC is converted with macOS `sips`."""
import sys, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageOps
src, out = sys.argv[1], sys.argv[2]
EXT = (".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif")
files = sorted(os.path.join(r, f) for r, _, fs in os.walk(src) for f in fs if f.lower().endswith(EXT) and not f.startswith("."))
if not files: raise SystemExit(f"no photos in {src}")
tmp = tempfile.mkdtemp(); thumbs = []
for i, f in enumerate(files):
    p = f
    if f.lower().endswith((".heic", ".heif")):
        p = os.path.join(tmp, f"{i}.jpg"); subprocess.run(["sips", "-s", "format", "jpeg", f, "--out", p], check=True, capture_output=True)
    im = ImageOps.exif_transpose(Image.open(p)).convert("RGB"); w, h = im.size
    print(f"[{i}] {f}  {w}x{h}  {'portrait' if h > w else 'landscape' if w > h else 'square'}")
    im.thumbnail((360, 480)); c = Image.new("RGB", (360, 520), (20, 20, 20)); c.paste(im, ((360 - im.width) // 2, 0))
    ImageDraw.Draw(c).text((10, 492), f"[{i}] {os.path.basename(f)[:40]}", fill=(255, 200, 120)); thumbs.append(c)
cols = min(4, len(thumbs)); rows = (len(thumbs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 360, rows * 520), (0, 0, 0))
for i, t in enumerate(thumbs): sheet.paste(t, ((i % cols) * 360, (i // cols) * 520))
sheet.save(out, quality=85); print("sheet:", out)
