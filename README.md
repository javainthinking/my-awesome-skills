# my-awesome-skills

An index of the [Claude Code](https://claude.com/claude-code) skills I've built. Each skill lives in its own repository; this repo just points to them.

我自己做的 Claude Code skill 合集。每个 skill 都有自己独立的仓库，这里只做索引。

| Skill | What it does | 说明 |
|---|---|---|
| [video-to-skill](https://github.com/javainthinking/video-to-skill) | Turns a tutorial video (local file or YouTube / Bilibili URL) into a reusable Claude skill: transcription, keyframes, aligned timeline, then a structured `SKILL.md`. | 把教程类视频拆解成可复用的 skill：语音转写 + 关键帧 + 图文对齐，提炼成 SKILL.md |
| [seo-backlink-builder](https://github.com/javainthinking/seo-backlink-builder) | Builds free backlinks for an indie / SaaS site: competitor-mined link library, per-site evidence, browser submissions, ledger, daily rechecks and an HTML report. | 独立站免费外链：建外链库、逐站判断、浏览器提交、台账、每日回访、报表 |
| [i18n-nextjs](https://github.com/javainthinking/i18n-nextjs) | Internationalization guide for Next.js App Router apps: translation files, locale routing, per-locale SEO metadata, hreflang, JSON-LD and multi-language sitemaps. | Next.js App Router 国际化：翻译文件、语言路由、多语言 SEO、hreflang、站点地图 |
| [promo-film-studio](https://github.com/javainthinking/promo-film-studio) 🔒 private | Makes software / AI product promo films end to end from a one-line brief: research, story, script, HTML + GSAP animation, voice and music, automated QC and rework, with optional HyperFrames rendering and YouTube publishing. | 一句题目自动做软件/AI 产品宣传动画片：调研、故事、文案、代码动画、配音配乐、自动质检返工，可用 HyperFrames 出片并发布 YouTube |
| [video-voiceover-editor](https://github.com/javainthinking/video-voiceover-editor) 🔒 private | Turns video footage (local file or YouTube URL) or a WeChat article into a narrated video: AI-written Chinese voiceover script, edge-tts speech and subtitles, Remotion compositing, in 16:9 or 4:5. | 视频口播剪辑：视频素材或公众号文章 → AI 口播文案、edge-tts 配音和字幕、Remotion 合成，支持 16:9 和 4:5 |
| [prism-film](https://github.com/javainthinking/prism-film) 🔒 private | Makes product promo films in the Prism style: dark background, bright cards with light tracing their edges, hollow giant words, a logo drawn by light. 15 ready-made shot types in HTML + GSAP, rendered with HyperFrames, with music beat-matching and mixing. Includes a re-themed MemoryLake DAP example. | 棱光 Prism 风格产品宣传片：暗底、亮白卡片、光线描边、空心巨字、标志描光成形；15 种现成镜头，HyperFrames 渲染，配乐对拍混音；附 MemoryLake DAP 换主题示例 |
| [guobao-video](https://github.com/javainthinking/guobao-video) 🔒 private | Makes a vertical (9:16) Chinese explainer series on the 195 Chinese national treasures banned from leaving the country, one relic per episode: research, real museum photos, cutouts, script, edge-tts male voice, hand-drawn + sci-fi HTML + GSAP animation, captions, HyperFrames rendering, QC, covers and copy for five platforms. | 「禁止出境的国宝」系列竖版讲解短视频，195 件一件一期：查史料、找实物照片、抠图、旁白、edge-tts 配音、手绘 + 科技感动画、字幕、渲染、质检，附封面和五个平台的发布文案 |
| [element-video](https://github.com/javainthinking/element-video) 🔒 private | Makes a vertical (9:16) Chinese explainer series on the 118 chemical elements, one element per episode in periodic-table order: fact-checked history, real portraits, photos and archival newsreel, edge-tts male voice, atom and experiment animation, captions, QC and covers. Each episode is branded with the element's real emission spectrum. | 「元素列传」系列竖版讲解短视频，118 个元素按周期表一期一个：核实史实，用真实画像、照片和老新闻片，edge-tts 成熟男声，原子与实验动画、字幕、质检、封面；每期用该元素的真实光谱做标识 |
| [country-video](https://github.com/javainthinking/country-video) 🔒 private | Makes a vertical (9:16) Chinese explainer series on the world's countries and regions, one per episode from smallest to largest by area: fact-checked history, flag, language, currency, culture and government, with real photos, archival images and video clips, a satellite zoom from space down to the country's border, edge-tts male voice, captions, QC and covers. | 「万国列传」系列竖版讲解短视频，全世界国家和地区按面积从小到大一期一个：历史、国旗、语言、货币、文化、政体，用真实照片、历史影像和视频片段，配从太空俯冲到国界的卫星镜头，edge-tts 成熟男声、字幕、质检、封面 |
| [deep-explainer-video](deep-explainer-video/) 📁 in this repo | Turns an article, report or ranking into a vertical (9:16) Chinese deep-analysis explainer: opinionated script, edge-tts male voice, HTML + GSAP data animation in the source's visual style, the source's charts, captions; the presenter is generated with codex from your own photos and appears only on the cover, opening and ending. Optional publishing to 视频号 / 小红书. | 文章/报告/榜单 → 竖版深度解读视频：观点脚本、edge-tts 男声、原文风格数据动画、原文图表、字幕；codex 用本人照片生成解说人像（仅封面/开头/结尾），结尾「关注AI局座」，可发布视频号/小红书 |
| [wechat-article](wechat-article/) 📁 in this repo | Turns an article, PDF or slide deck into a Chinese deep-analysis article for a WeChat Official Account (公众号): opinionated, easy-to-read structure with the source's figures and slides inline; builds paste-ready HTML (inline styles, base64 images that the editor re-hosts on paste) and a cover that works as both 2.35:1 and 1:1. Optional publishing via ego-browser: draft, 原创, 赞赏, original link, 群发. | 文章/PDF/PPT → 公众号深度解读文章：观点 + 易读结构，原文配图与 slides 穿插；生成可直接粘贴进公众号编辑器的 HTML 和通用封面；可自动发布（原创、赞赏、原文链接、群发） |

🔒 = private repository; the link only opens for accounts with access. 私有仓库，需有权限才能打开。

📁 = the skill lives in a folder of this repo instead of its own repository. 直接放在本仓库目录里。

## Install

Clone any skill into your Claude Code skills folder:

```bash
git clone https://github.com/javainthinking/<skill-name> ~/.claude/skills/<skill-name>
```

Or all of them:

```bash
for s in video-to-skill seo-backlink-builder i18n-nextjs; do
  git clone https://github.com/javainthinking/$s ~/.claude/skills/$s
done
```

Private skills (🔒) are not in the loop above; clone them separately with an account that has access.

Skills stored in this repo (📁) are copied from a clone of it:

```bash
git clone --depth 1 https://github.com/javainthinking/my-awesome-skills /tmp/my-awesome-skills
cp -R /tmp/my-awesome-skills/deep-explainer-video ~/.claude/skills/
cp -R /tmp/my-awesome-skills/wechat-article ~/.claude/skills/
```

Then restart Claude Code; each skill triggers automatically from its description, or call it with `/<skill-name>`.

## Adding a new skill

1. Create a repo for the skill (with `SKILL.md` at the root)
2. Add a row to the table above and to the install loop
