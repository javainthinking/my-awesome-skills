"""Build a WeChat 公众号 article from article.md (simple markup) into paste-ready HTML.

usage: python build.py <project_dir>            reads <project_dir>/article.md
writes  out/article.html   body only: inline styles, images embedded as base64
        out/preview.html   helper page: 复制正文 / 复制标题 / 复制摘要 buttons, 677px column

Pasting the body into the 公众号 editor (mp.weixin.qq.com) keeps the inline styles,
and the editor uploads every data-URI image to mmbiz.qpic.cn on its own.
Markup: see references/format.md.
"""
import base64, html, os, re, sys

if len(sys.argv) < 2:
    sys.exit(__doc__)
P = os.path.abspath(sys.argv[1])
SRC = open(os.path.join(P, "article.md"), encoding="utf-8").read()

# ---------- front matter ----------
meta, body = {}, SRC
m = re.match(r"^---\n(.*?)\n---\n", SRC, re.S)
if m:
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    body = SRC[m.end():]
TITLE = meta.get("title", "")
SUMMARY = meta.get("summary", "")
AC = meta.get("accent", "#1f5fbf")          # accent colour
AC_L = meta.get("accent_light", "#eef4fc")  # light tint for cards / quotes
VIEW_LABEL = meta.get("view_label", "我的判断")
ACCOUNT = meta.get("account", "")
TAGLINE = meta.get("follow_tagline", "")
INK, MUTE = "#2b2b2b", "#8a8f99"
P_STYLE = f"margin:0 0 20px;font-size:15px;line-height:1.85;letter-spacing:0.5px;color:{INK};text-align:justify;"


def md(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", rf'<strong style="color:{AC};font-weight:bold;">\1</strong>', s)
    return s


def P_(s): return f'<p style="{P_STYLE}">{md(s)}</p>'


def UL(items):
    li = "".join(f'<p style="margin:0 0 10px;padding-left:16px;text-indent:-16px;font-size:15px;line-height:1.8;letter-spacing:0.5px;color:{INK};">'
                 f'<span style="color:{AC};font-weight:bold;">●&nbsp;</span>{md(i)}</p>' for i in items)
    return f'<section style="margin:0 0 20px;">{li}</section>'


def H(num, title):
    n = (f'<p style="margin:0;font-size:30px;line-height:1.1;font-weight:bold;color:{AC};font-family:Georgia,serif;">{md(num)}</p>' if num else "")
    return (f'<section style="margin:44px 0 22px;">{n}'
            f'<p style="margin:6px 0 0;padding-bottom:10px;border-bottom:2px solid {AC};font-size:20px;line-height:1.45;font-weight:bold;color:#111;">{md(title)}</p>'
            f'</section>')


def IMG(path, cap):
    fp = path if os.path.isabs(path) else os.path.join(P, path)
    ext = os.path.splitext(fp)[1].lower().lstrip(".")
    mime = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png", "gif": "gif", "webp": "webp"}.get(ext, "jpeg")
    with open(fp, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    c = f'<p style="margin:8px 0 0;font-size:12px;line-height:1.6;color:{MUTE};text-align:center;">{md(cap)}</p>' if cap else ""
    return (f'<section style="margin:8px 0 24px;">'
            f'<img src="data:image/{mime};base64,{b64}" alt="{html.escape(cap)}" style="display:block;width:100%;height:auto;border-radius:4px;border:1px solid #e3e8f0;">'
            f'{c}</section>')


def VIEW(s):
    return (f'<section style="margin:4px 0 26px;padding:16px 18px;background:#fff8e8;border-left:4px solid #f0a020;border-radius:0 6px 6px 0;">'
            f'<p style="margin:0 0 8px;font-size:14px;font-weight:bold;color:#c77a00;letter-spacing:1px;">{html.escape(VIEW_LABEL)}</p>'
            f'<p style="margin:0;font-size:15px;line-height:1.85;letter-spacing:0.5px;color:{INK};text-align:justify;">{md(s)}</p></section>')


def QUOTE(s):
    return (f'<section style="margin:4px 0 24px;padding:14px 18px;background:{AC_L};border-radius:6px;">'
            f'<p style="margin:0;font-size:15px;line-height:1.85;letter-spacing:0.5px;color:#34495e;text-align:left;">{md(s)}</p></section>')


def CARDS(items):  # 2-column number cards; tables survive the WeChat editor
    rows = []
    for i in range(0, len(items), 2):
        tds = "".join(
            f'<td style="width:50%;padding:14px 12px;background:{AC_L};border:5px solid #ffffff;vertical-align:top;">'
            f'<p style="margin:0;font-size:22px;line-height:1.3;font-weight:bold;color:{AC};font-family:Georgia,serif;">{md(a)}</p>'
            f'<p style="margin:6px 0 0;font-size:13px;line-height:1.6;color:#4a4f5a;">{md(b)}</p></td>' for a, b in items[i:i + 2])
        rows.append(f"<tr>{tds}</tr>")
    return f'<table style="width:100%;border-collapse:collapse;margin:0 0 26px;table-layout:fixed;"><tbody>{"".join(rows)}</tbody></table>'


def LEAD(label, items):
    li = "".join(f'<p style="margin:0 0 8px;font-size:15px;line-height:1.75;color:#ffffff;letter-spacing:0.5px;"><span style="font-weight:bold;">{html.escape(k)}</span>&nbsp;&nbsp;{md(v)}</p>' for k, v in items)
    return (f'<section style="margin:0 0 28px;padding:18px 20px 12px;background:{AC};border-radius:8px;">'
            f'<p style="margin:0 0 12px;font-size:13px;letter-spacing:3px;color:#cfe0ff;font-weight:bold;">{html.escape(label)}</p>{li}</section>')


def NOTES(lines):
    ps = "".join(f'<p style="margin:0 0 10px;font-size:12px;line-height:1.7;color:{MUTE};text-align:justify;">{md(s)}</p>' for s in lines)
    return f'<section style="margin:36px 0 20px;padding-top:16px;border-top:1px solid #e3e8f0;">{ps}</section>'


def FOLLOW(account, tagline):
    t = f'<p style="margin:8px 0 0;font-size:14px;color:#cfe0ff;letter-spacing:2px;">{html.escape(tagline)}</p>' if tagline else ""
    return (f'<section style="margin:24px 0 10px;padding:22px 16px;background:{AC};border-radius:8px;text-align:center;">'
            f'<p style="margin:0;font-size:18px;font-weight:bold;color:#ffffff;letter-spacing:2px;">关注「{html.escape(account)}」</p>{t}</section>')


# ---------- parse ----------
out, n_img, lines, i = [], 0, body.splitlines(), 0
while i < len(lines):
    ln = lines[i].rstrip()
    if not ln.strip() or ln.startswith("<!--"):
        i += 1
        continue
    if ln.startswith(":::"):                      # fenced block :::kind [label] ... :::
        kind, _, label = ln[3:].strip().partition(" ")
        j = i + 1
        blk = []
        while j < len(lines) and lines[j].strip() != ":::":
            if lines[j].strip():
                blk.append(lines[j].strip())
            j += 1
        if kind == "lead":
            out.append(LEAD(label or "三句话读懂", [tuple((b.split(" ", 1) + [""])[:2]) for b in blk]))
        elif kind == "cards":
            out.append(CARDS([tuple(x.strip() for x in (b.split("|", 1) + [""])[:2]) for b in blk]))
        elif kind == "note":
            out.append(NOTES(blk))
        else:
            sys.exit(f"unknown block :::{kind} at line {i + 1}")
        i = j + 1
        continue
    if ln.startswith("## "):
        num, sep, t = ln[3:].partition("|")
        out.append(H(num.strip(), t.strip()) if sep else H("", num.strip()))
    elif (mm := re.match(r"!\[(.*)\]\((.+)\)\s*$", ln)):
        out.append(IMG(mm.group(2), mm.group(1)))
        n_img += 1
    elif ln.startswith("- "):
        items = []
        while i < len(lines) and lines[i].startswith("- "):
            items.append(lines[i][2:].strip())
            i += 1
        out.append(UL(items))
        continue
    elif ln.startswith("> "):
        out.append(QUOTE(ln[2:].strip()))
    elif ln.startswith("!! "):
        out.append(VIEW(ln[3:].strip()))
    else:
        out.append(P_(ln.strip()))
    i += 1

if ACCOUNT:
    out.append(FOLLOW(ACCOUNT, TAGLINE))

BODY = (f'<section style="font-family:-apple-system,BlinkMacSystemFont,\'PingFang SC\',\'Helvetica Neue\',\'Microsoft YaHei\',sans-serif;'
        f'padding:0 4px;color:{INK};">' + "".join(out) + "</section>")

os.makedirs(os.path.join(P, "out"), exist_ok=True)
open(os.path.join(P, "out", "article.html"), "w", encoding="utf-8").write(BODY)

PREVIEW = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(TITLE)}</title></head>
<body style="margin:0;background:#f2f3f5;font-family:-apple-system,'PingFang SC',sans-serif;">
<div style="position:sticky;top:0;z-index:9;background:#111827;color:#fff;padding:12px 16px;">
 <div style="max-width:720px;margin:0 auto;display:flex;flex-wrap:wrap;gap:10px;align-items:center;font-size:14px;">
  <button onclick="copyBody()" style="background:{AC};color:#fff;border:0;border-radius:6px;padding:8px 16px;font-size:14px;cursor:pointer;">复制正文</button>
  <button onclick="copyText('t')" style="background:#374151;color:#fff;border:0;border-radius:6px;padding:8px 14px;font-size:14px;cursor:pointer;">复制标题</button>
  <button onclick="copyText('s')" style="background:#374151;color:#fff;border:0;border-radius:6px;padding:8px 14px;font-size:14px;cursor:pointer;">复制摘要</button>
  <span id="msg" style="color:#9ca3af;">点「复制正文」后，到公众号编辑器正文里 ⌘V 粘贴</span>
 </div></div>
<div style="max-width:720px;margin:20px auto;background:#fff;padding:20px 16px 40px;">
 <p style="font-size:12px;color:#999;margin:0 0 4px;">标题（{len(TITLE)}字）</p>
 <p id="t" style="font-size:22px;font-weight:bold;margin:0 0 12px;line-height:1.4;">{html.escape(TITLE)}</p>
 <p style="font-size:12px;color:#999;margin:0 0 4px;">摘要（{len(SUMMARY)}字）</p>
 <p id="s" style="font-size:14px;color:#555;margin:0 0 20px;line-height:1.7;">{html.escape(SUMMARY)}</p>
 <hr style="border:0;border-top:1px dashed #ddd;margin:0 0 20px;">
 <div id="article" style="max-width:677px;margin:0 auto;">{BODY}</div>
</div>
<script>
function flash(t){{document.getElementById('msg').textContent=t;}}
function copyBody(){{const r=document.createRange();r.selectNodeContents(document.getElementById('article'));const s=getSelection();s.removeAllRanges();s.addRange(r);
 const ok=document.execCommand('copy');s.removeAllRanges();flash(ok?'✅ 正文已复制，去公众号编辑器粘贴':'复制失败：请手动全选正文复制');}}
function copyText(id){{navigator.clipboard.writeText(document.getElementById(id).innerText).then(()=>flash('✅ 已复制'+(id=='t'?'标题':'摘要')));}}
</script></body></html>"""
open(os.path.join(P, "out", "preview.html"), "w", encoding="utf-8").write(PREVIEW)

chars = len(re.sub(r"\s", "", re.sub(r"<[^>]+>|data:image[^\"]+", "", BODY)))
print(f"title {len(TITLE)}/64  summary {len(SUMMARY)}/120  images {n_img}  chars {chars}  body {len(BODY) // 1024} KB")
if len(TITLE) > 64: print("WARN: title longer than 64 characters")
if len(SUMMARY) > 120: print("WARN: summary longer than 120 characters")
