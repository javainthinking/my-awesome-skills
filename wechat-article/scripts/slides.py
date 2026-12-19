"""Render the pages of a PDF (or PPT/PPTX/Keynote via LibreOffice) to JPEGs and make contact sheets.

usage: python slides.py <project_dir> <file.pdf|.pptx|.ppt|.key> [--dpi 125] [--pages 4,5,7-10]
writes  <project_dir>/slides/sNN.jpg     every page (or the listed ones), quality 82
        <project_dir>/slides/sheetN.jpg  contact sheets, 24 pages each, numbered

Look at the sheets, pick the slides worth showing, and reference them in article.md as
![caption](slides/s04.jpg). Re-run with a higher --dpi for slides with tiny text.
"""
import io, os, shutil, subprocess, sys, tempfile

import fitz
from PIL import Image, ImageDraw

if len(sys.argv) < 3:
    sys.exit(__doc__)
P, SRC = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
args = sys.argv[3:]
dpi = int(args[args.index("--dpi") + 1]) if "--dpi" in args else 125
pages = None
if "--pages" in args:
    pages = set()
    for part in args[args.index("--pages") + 1].split(","):
        a, _, b = part.partition("-")
        pages.update(range(int(a), int(b or a) + 1))

if not SRC.lower().endswith(".pdf"):
    soffice = shutil.which("soffice") or "/Applications/LibreOffice.app/Contents/MacOS/soffice"
    if not os.path.exists(soffice):
        sys.exit("PPT/Keynote needs LibreOffice (brew install --cask libreoffice), or export to PDF first")
    tmp = tempfile.mkdtemp()
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", tmp, SRC], check=True, capture_output=True)
    SRC = os.path.join(tmp, os.path.splitext(os.path.basename(SRC))[0] + ".pdf")

out = os.path.join(P, "slides")
os.makedirs(out, exist_ok=True)
doc = fitz.open(SRC)
done = []
with open(os.path.join(P, "slides", "text.txt"), "w", encoding="utf-8") as txt:
    for i, pg in enumerate(doc, 1):
        txt.write(f"\n===== slide {i} =====\n{pg.get_text()}")
        if pages and i not in pages:
            continue
        im = Image.open(io.BytesIO(pg.get_pixmap(dpi=dpi).tobytes("png"))).convert("RGB")
        im.save(os.path.join(out, f"s{i:02d}.jpg"), quality=82, optimize=True, progressive=True)
        done.append(i)

# contact sheets
TW = 360
for k in range(0, len(done), 24):
    grp = done[k:k + 24]
    thumbs = []
    for n in grp:
        im = Image.open(os.path.join(out, f"s{n:02d}.jpg"))
        th = im.resize((TW, int(im.height * TW / im.width)))
        d = ImageDraw.Draw(th)
        d.rectangle((0, 0, 44, 26), fill="black")
        d.text((6, 6), str(n), fill="white")
        thumbs.append(th)
    th_h = max(t.height for t in thumbs)
    cols = 4
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (TW + 8), rows * (th_h + 8)), "white")
    for j, t in enumerate(thumbs):
        sheet.paste(t, ((j % cols) * (TW + 8), (j // cols) * (th_h + 8)))
    sheet.save(os.path.join(out, f"sheet{k // 24 + 1}.jpg"), quality=80)
print(f"{len(done)} pages -> {out}  (text in slides/text.txt, sheets sheet*.jpg)")
