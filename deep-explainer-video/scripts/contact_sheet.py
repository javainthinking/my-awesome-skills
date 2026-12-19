"""Tile review stills into one image (labelled with their time) to look at in one go.
usage: contact_sheet.py <project_dir> [cols=5]   -> shots/sheet.jpg (from shots/t*.jpg)"""
import sys, os, glob
from PIL import Image, ImageDraw
P = os.path.abspath(sys.argv[1]); cols = int(sys.argv[2]) if len(sys.argv) > 2 else 5
fs = sorted(glob.glob(os.path.join(P, "shots", "t*.jpg")))
if not fs: raise SystemExit("no shots; run render.py --shots first")
W, H = 270, 480; rows = (len(fs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 30)), (0, 0, 0)); d = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    im = Image.open(f).resize((W, H)); x, y = (i % cols) * W, (i // cols) * (H + 30)
    sheet.paste(im, (x, y)); d.text((x + 8, y + H + 8), os.path.basename(f)[1:-4] + "s", fill=(255, 200, 120))
out = os.path.join(P, "shots", "sheet.jpg"); sheet.save(out, quality=85); print(out)
