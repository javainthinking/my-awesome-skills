---
name: wechat-article
description: 把一篇文章/报告（URL、PDF、PPT、粘贴的正文）写成微信公众号深度解读文章：有观点、易读、结构清晰，原文配图和 PDF/PPT 的 slides 作为图片穿插在文中；生成可直接复制粘贴进公众号编辑器的 HTML（全内联样式、图片 base64 内嵌、粘贴后公众号自动转存图床），并制作 2.35:1 + 1:1 通用封面；可用 ego-browser 发布到公众号（原创、赞赏、原文链接、群发）。Use when the user asks for a 公众号 / WeChat Official Account article, 公众号文章, 深度解读文章, or wants to publish one.
---

# 公众号深度解读文章 (wechat-article)

Turns one source into a 公众号 article with analysis and opinions, the source's own figures and slides inline, a cover, and optionally publishes it.

- Reference build: `examples/battery-state-of-ai-2026/article.md`, a report on Battery Ventures' 48-page State of AI 2026. It has 20 slides, 10 sections and about 5,900 characters. The images are not included.
- Read it before writing a new one.

## Variables

| Variable | Default |
|---|---|
| Source | required: URL(s), PDF/PPT/Keynote files, or pasted text |
| Author | 麻辣戈壁 |
| Account (follow card) | AI局中局 (the 公众号 name; the video platforms use AI局座) |
| Accent colour | match the source's brand; default `#1f5fbf` |
| Publishing defaults | 原创 on, 赞赏 on (account 麻辣戈壁), 原文链接 = source URL, 群发通知 on |

## Pipeline

`S=~/.claude/skills/wechat-article/scripts`. `P` is the project dir.

```bash
PY=$($S/setup.sh | tail -1)                          # venv: pymupdf, pillow, playwright
mkdir -p $P && cp ~/.claude/skills/wechat-article/templates/article.md $P/
```

### 1. Research
- **Web article**: read it, and download every figure into `$P/img/`.
- **PDF or deck**: run `$PY $S/slides.py $P <file>`. This writes `slides/sNN.jpg` at 125 dpi, `slides/text.txt` and contact sheets `slides/sheet*.jpg`.
  - Read `text.txt` in full and look at every sheet.
  - PPT and Keynote files need LibreOffice; otherwise export them to PDF first.
- Note facts with their page numbers, and choose the angle. See `references/writing.md`.

### 2. Write `article.md`
- Follow the markup in `references/format.md` and the structure and style in `references/writing.md`:
  - opening, then a `:::lead` box and `:::cards`;
  - 8–10 sections `## 01 | claim`, each with data, a slide, the mechanism and a `!! 我的判断` box;
  - a blind-spots section;
  - 写在最后;
  - a `:::note` with the source credit.
- Put each image right after the paragraph that discusses it, with a caption that says what to look at.
- Check every derived number again.

### 3. Build and check
```bash
$PY $S/build.py $P     # → out/article.html (paste this) + out/preview.html (copy buttons)
$PY $S/check.py $P     # → out/check/strip*.jpg at phone width; prints broken-image count
```
- Look at every strip: spacing, cards, captions, images.
- Fix the problems and rebuild.

### 4. Cover
```bash
$PY $S/cover.py $P --kicker "SOURCE · TITLE YEAR" --line1 "AI开始[“卖工作”]" --line2 "[40万亿]美元的新战场" --sub "48页报告深度解读" --accent "#1f5fbf"
```
- `[ ]` marks the words drawn in the accent colour.
- One image serves both crops: the text sits in the centre square, so the 1:1 share card shows the whole title.
- Look at `out/cover.png` and `out/cover_square_check.png`.

### 5. Deliver
Report:
- the title and summary with their character counts;
- the paths to `out/preview.html`: open it, click 复制正文, then press ⌘V in the 公众号 editor;
- `out/cover.png`.

### 6. Publish (only when asked)
- Follow `references/publish.md`.
- The user scans two QR codes on the page: login, then the 微信验证 at 发表.
- Save a draft and check it before pressing 发表.
- Confirm with the user before 发表, unless they already said to publish.

## Files
- `scripts/`:
  - `setup.sh`
  - `slides.py`: PDF/PPT pages → JPEG, text and contact sheets
  - `build.py`: `article.md` → paste-ready HTML
  - `check.py`: phone-width strips
  - `cover.py`: 2.35:1 cover that also works as 1:1
- `templates/article.md`: the skeleton with every block type.
- `references/`: format, writing, publish.
- `examples/battery-state-of-ai-2026/article.md`.
