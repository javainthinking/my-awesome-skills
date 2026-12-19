"""Render a 2.35:1 公众号 cover (1800x766) whose centre 766x766 square also works as the 1:1 share card.

usage: python cover.py <project_dir> --kicker "BATTERY · STATE OF AI 2026" \
         --line1 "AI开始[“卖工作”]" --line2 "[40万亿]美元的新战场" --sub "48页报告深度解读" \
         [--accent "#1f5fbf"] [--bg "#f4f7fc"] [--ink "#0e1a33"]
Text in [brackets] is drawn in the accent colour.
writes  out/cover.png (upload this one) and out/cover_square_check.png (the centre crop, to check)

WeChat crops BOTH the 2.35:1 header and the 1:1 card from the same uploaded image, so all text
stays inside the centre square; pixel-grid art fills the sides. In the crop dialog, click the 1:1
preview and drag its box to the centre (see references/publish.md).
"""
import argparse, asyncio, html, os, re

from PIL import Image
from playwright.async_api import async_playwright

ap = argparse.ArgumentParser()
ap.add_argument("project")
ap.add_argument("--kicker", default="")
ap.add_argument("--line1", required=True)
ap.add_argument("--line2", default="")
ap.add_argument("--sub", default="")
ap.add_argument("--accent", default="#1f5fbf")
ap.add_argument("--bg", default="#f4f7fc")
ap.add_argument("--ink", default="#0e1a33")
a = ap.parse_args()
P = os.path.abspath(a.project)


def hl(s):
    return re.sub(r"\[(.+?)\]", r"<b>\1</b>", html.escape(s))


PAGE = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1800px;height:766px;overflow:hidden;font-family:"PingFang SC","Noto Sans CJK SC",sans-serif;background:{a.bg};position:relative}}
.g{{position:absolute;top:0;width:520px;height:766px}} .g i{{position:absolute;width:34px;height:34px}}
.wrap{{position:absolute;left:517px;width:766px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 30px}}
.k{{font-size:22px;letter-spacing:5px;color:{a.accent};font-weight:700}}
.t1{{font-size:88px;font-weight:900;color:{a.ink};margin-top:22px;white-space:nowrap}}
.t2{{font-size:58px;font-weight:800;color:{a.ink};margin-top:14px;white-space:nowrap}}
.t1 b,.t2 b{{color:{a.accent}}} .t2 b{{font-family:Georgia,serif}}
.s{{margin-top:30px;font-size:26px;color:#5b6475;letter-spacing:3px}}
</style></head><body>
<div class="g" id="L" style="left:0"></div><div class="g" id="R" style="right:0"></div>
<div class="wrap">{f'<div class="k">{html.escape(a.kicker)}</div>' if a.kicker else ''}
 <div class="t1" id="t1">{hl(a.line1)}</div>{f'<div class="t2" id="t2">{hl(a.line2)}</div>' if a.line2 else ''}
 {f'<div class="s">{html.escape(a.sub)}</div>' if a.sub else ''}</div>
<script>
const base="{a.accent}";
function mix(h,t){{const n=parseInt(h.slice(1),16);let r=n>>16,g=n>>8&255,b=n&255;const T=t<0?0:255,p=Math.abs(t);
 return `rgb(${{Math.round(r+(T-r)*p)}},${{Math.round(g+(T-g)*p)}},${{Math.round(b+(T-b)*p)}})`;}}
const cols=[mix(base,-0.55),base,mix(base,0.3),mix(base,0.6),mix(base,0.82)];
function grid(id,dir,seed){{const b=document.getElementById(id);const r=()=>(seed=(seed*9301+49297)%233280)/233280;
 for(let y=0;y<766;y+=38)for(let x=0;x<520;x+=38){{const fx=dir>0?x/520:1-x/520;if(r()<fx-0.12){{const i=document.createElement('i');
 i.style.left=x+'px';i.style.top=y+'px';i.style.background=cols[Math.floor(r()*cols.length)];b.appendChild(i);}}}}}}
grid('L',-1,11);grid('R',1,7);
// shrink any line that is wider than the centre square
for(const id of ['t1','t2']){{const e=document.getElementById(id);if(!e)continue;let f=parseFloat(getComputedStyle(e).fontSize);
 while(e.getBoundingClientRect().width>700&&f>30){{f-=2;e.style.fontSize=f+'px';}}}}
</script></body></html>"""


async def main():
    os.makedirs(os.path.join(P, "out"), exist_ok=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={"width": 1800, "height": 766})
        await pg.set_content(PAGE)
        await pg.wait_for_timeout(300)
        await pg.screenshot(path=os.path.join(P, "out", "cover.png"))
        await b.close()
    Image.open(os.path.join(P, "out", "cover.png")).crop((517, 0, 1283, 766)).save(os.path.join(P, "out", "cover_square_check.png"))
    print("out/cover.png + out/cover_square_check.png")

asyncio.run(main())
