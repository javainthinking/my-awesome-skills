---
name: deep-explainer-video
description: 把一篇文章/报告/榜单（URL、粘贴的正文或分析）做成「AI局座」风格的竖版深度解读视频：深度观点脚本、edge-tts 男声配音、跟随原文视觉风格的 HTML+GSAP 数据动画、原文图表穿插、逐句字幕；用 codex 基于用户本人照片（media_resources/my_photo）生成解说人像，人像只出现在封面、开头、结尾；封面含原文最重要的那张图；结尾「关注AI局座，把握最新脉搏」。可选发布到视频号/小红书。Use when the user asks for an analysis / explainer / 解读 / 解说 video about an article, report, ranking or dataset, especially vertical (9:16) for mobile, with their own portrait as presenter.
---

# 深度解读竖版视频 (deep-explainer-video)

Turn one source (article URL, report, pasted analysis) into a 1080×1920 narrated
explainer with opinions, data animation in the source's visual style, and the
user as presenter. Reference build: `examples/yc-top100-2026/` (YC Top 100,
4:06, 9 scenes, 40 lines). Read its `film.html` before writing a new one.

## Variables (from the request; ask only if the source itself is missing)

| Variable | Default |
|---|---|
| Source | required: URL(s), files, or pasted text. Pasted analysis from the user counts as input but is **not** a verified source. |
| Angle / N signals | decide from the material: 3–5 signals plus one caveat |
| Voice | `zh-CN-YunxiNeural`, rate `+8%` (male). Set it in `config.json`. |
| Persona + ending line | 「关注AI局座，把握最新脉搏。」 is the last narration line and the follow card |
| Portrait photos | `media_resources/my_photo/`. Search the cwd and its parents. The user may name another folder. |
| Music | none (no BGM) unless asked |
| Format | vertical 1080×1920, 30fps, h264 yuv420p plus AAC |

Fixed user preferences (from past feedback):
- The person appears **only** on the cover, in the opening (hook) and in the ending (outro). No presenter in the middle scenes.
- The cover must contain the source's single most important chart or list. Example: the ranked Top-100 list.
- Narration and on-screen text are in Chinese. Keep proper nouns in their original form (OpenAI, Stripe).
- Numbers that do not come from the primary source (e.g. valuations quoted in the user's pasted analysis) carry an on-screen note such as「单家估值据公开报道，非 X 官方披露」.

## Pipeline

`S=~/.claude/skills/deep-explainer-video/scripts`. Each command takes the project dir `P`.

```bash
PY=$($S/setup.sh | tail -1)          # shared venv: edge-tts, playwright, imageio-ffmpeg, pillow, numpy
$PY $S/new_project.py $P             # template + placeholders; never overwrites
```

### 1. Research → `research/`, `assets/`
- Read the source with ego-browser, a web fetch or the pasted text. Save the text to `research/source.md`.
- Download **every** figure at full resolution into `assets/`, then look at each one.
- Pick the **key chart** for the cover: the one image that is "the report", such as the ranked list or the headline chart.
- Note the source's look: background, accent colour, fonts, chart style. See `references/style.md`.
- List the facts as `research/facts.md`, each with its origin. Mark which facts come from the source and which come from the user or elsewhere.

### 2. Script → `script.json`
- Format: `[{ "scene": "<id>", "lines": ["...", ...] }, ...]`. One line is one TTS clip and one animation beat.
- Structure: hook → rules/context → signal 1..N → caveat (冷水) → outro (3 conclusions, quote, question, follow line).
- Write for depth: every signal needs data, then the mechanism behind it, then what it means.
- Full guidance is in `references/script-writing.md`.
- Show the outline (scene titles plus the key claim of each) to the user, or proceed if they said to just make it.

### 3. Portraits (codex) → `gen/`
- Run `$PY $S/pick_photos.py <my_photo dir> $P/gen/photos.jpg` and look at the sheet.
- Choose 1–3 references: face clear and front-facing, good light, no sunglasses or occlusion. Several angles of the same person improve identity.
- Generate with `$S/gen_portrait.sh $P <name> "<prompt>" <ref1> [ref2…]`. Each takes about 2 min, and you can run them in parallel with `&` … `wait`. Prompts are in `references/portrait-prompts.md`. You need:
  - `cover`: presenter plus a topic-themed glowing chart backdrop, with the top 40% left empty for the headline.
  - `host_open`: plain dark backdrop matching the theme, used in the hook and the outro.
- Look at every result. Regenerate if the identity drifted, there are extra fingers, or text appears in the image.
- Copy the results to `film/assets/`: `cover.png` becomes `cover_bg.png`, `host_open.png` keeps its name. Copy the chosen source images into `film/assets/` too. Put the key chart in as `key_chart.png` or reference it by name.

### 4. Voice + timeline
```bash
$PY $S/tts.py $P              # audio/lNN.wav, cached per line text: re-run after edits, only changed lines re-synthesize
$PY $S/build_timeline.py $P   # audio/narration.wav + film/timeline.js; prints scene spans
```
Reading problems usually come from digits and abbreviations. Rewrite the line itself, e.g.「8520亿美元」or「W21」→「2021年冬季批次」, then re-run both steps.

### 5. Film → `film/film.html`
- Start from the template. Keep the ENGINE, CAPTIONS and SEEK blocks. Rewrite the CONTENT block, the scene DOM, the cover text and the `:root` theme.
- Every animation is placed at a narration time:
  - `SL(scene,k)` / `SLE(scene,k)` give the start and end of the k-th line of a scene.
  - `SC[id].start/end` give the scene span.
  - `L(LAST)` is the follow line.
  - Aim each visual change at the start of the line that talks about it.
- Middle scenes get `class="scene mid"`. No `#host` there.
- Content stays between y≈330 and y≈1380. Captions own y≈1400–1820, and the header owns y<130.
- Scene patterns (counter, stacked share bar, SVG column chart with callouts, dot grids, rank ladder, bubble map, cards, equation, timeline, follow card) are in `references/scene-patterns.md`.
- Add names and keywords to `HILITE` so captions colour them.

### 6. Review stills (must do before the full render)
```bash
$PY $S/render.py $P --shots 0.5,4,9,...   # 2–3 per scene: after each swap / at each beat
$PY $S/contact_sheet.py $P                # look at shots/sheet.jpg, then zoom single shots when unsure
```
Fix any of these before moving on:
- overlaps, or text running into the caption band
- empty frames while narration talks about something
- clipped labels, or a presenter showing in the middle scenes
- the cover's headline covering the face

`page errors:` in the output means a JS error. Common causes are an unquoted object key or a missing line index.

### 7. Render + cover
```bash
$PY $S/render.py $P            # → config.output (out/video.mp4); 6 workers ≈ 0.5× realtime (4 min film ≈ 2–3 min)
$PY $S/render.py $P --cover    # → out/cover.png (= frame 0) for platform cover upload
$PY $S/probe.py $P/out/video.mp4
```
Report the path, duration and size. Mention any fact that rests on the user's pasted analysis rather than the source.

### 8. Publish (only when asked)
- Follow `references/publish.md` for 视频号 and 小红书 via ego-browser: copy, upload, topics, location, 原创, publish and verify. It has working code for each step.
- The user's default is 原创 on, no location. Confirm before pressing 发表, unless the user already said「发布」 after you offered those defaults.
- Before handing off for a login, enlarge the ego window and bring the page to the front (publish.md §1). Otherwise the QR code does not render and the user sees no prompt.
- Publish on whichever platform is still logged in first. Hand off for the other platform's QR login afterwards.

## Files
- `scripts/`: setup, new_project, pick_photos, gen_portrait, tts, build_timeline, render, contact_sheet, probe
- `templates/project/`: config.json, a demo script.json, and film/film.html (engine plus 3 demo scenes) with gsap
- `examples/yc-top100-2026/`: the complete real script.json and film.html. Images are not included, so it is reference only.
- `references/`: script-writing, portrait-prompts, style, scene-patterns, publish
