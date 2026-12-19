"""Scaffold a project from the template.
usage: new_project.py <project_dir> [--title "..."]
Creates script.json, config.json, film/film.html, film/assets/gsap.min.js and
placeholder images (cover_bg.png, host_open.png, key_chart.png) so the template
renders before the real portraits and charts exist. Never overwrites files."""
import sys, os, shutil
from PIL import Image, ImageDraw
SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(SKILL, "templates", "project")
dst = os.path.abspath(sys.argv[1])
for root, _, files in os.walk(TPL):
    for f in files:
        s = os.path.join(root, f); d = os.path.join(dst, os.path.relpath(s, TPL))
        os.makedirs(os.path.dirname(d), exist_ok=True)
        if not os.path.exists(d): shutil.copy2(s, d)
for sub in ["research", "assets", "gen", "logs", "audio", "shots", "out"]:
    os.makedirs(os.path.join(dst, sub), exist_ok=True)
A = os.path.join(dst, "film", "assets")
def ph(name, size, label, fg=(255, 106, 31)):
    p = os.path.join(A, name)
    if os.path.exists(p): return
    im = Image.new("RGB", size, (31, 21, 18)); dr = ImageDraw.Draw(im)
    w, h = size
    if name.startswith(("host", "cover")):
        dr.ellipse([w*.32, h*.30, w*.68, h*.52], fill=(70, 50, 44)); dr.rounded_rectangle([w*.18, h*.54, w*.82, h*1.05], 120, fill=(52, 38, 34))
    else:
        for i, v in enumerate([.9, .6, .45, .3, .2, .12]):
            dr.rectangle([w*.08, h*(.1+i*.14), w*(.08+.84*v), h*(.1+i*.14)+h*.09], fill=fg)
    dr.text((20, 20), label, fill=(246, 239, 230)); im.save(p)
ph("cover_bg.png", (1024, 1536), "PLACEHOLDER cover_bg: replace with codex portrait")
ph("host_open.png", (1024, 1536), "PLACEHOLDER host_open: replace with codex portrait")
ph("key_chart.png", (1600, 838), "PLACEHOLDER key_chart: replace with the source's most important chart")
print(dst)
