# article.md format

`scripts/build.py` reads `article.md` and writes `out/article.html` and `out/preview.html`. Each line is one block; blank lines are ignored.

## Front matter

| Key | Use |
|---|---|
| `title` | 公众号 title, at most 64 characters (aim for 16–24) |
| `summary` | 摘要, at most 120 characters |
| `author` | author name typed into the editor (not rendered in the body) |
| `account` | adds the closing card「关注「account」」. Leave it empty to drop the card. |
| `follow_tagline` | second line of that card |
| `accent` / `accent_light` | main colour and light tint. Match the source's brand colour. |
| `view_label` | label of the `!!` box, default 我的判断 |
| `source` | original URL, used as 原文链接 when publishing (not rendered) |

## Blocks

| Markup | Renders as |
|---|---|
| plain line | paragraph, 15px, line-height 1.85, justified |
| `**text**` inside any line | bold in the accent colour |
| `## 01 \| 小标题` | big serif number above a bold title with an accent underline. `## 小标题` has no number. |
| `![图注](slides/s04.jpg)` | full-width image, embedded as base64, caption in grey beneath. An empty caption is allowed. |
| `- item` (consecutive lines) | list with accent dots |
| `> text` | light-tint quote box |
| `!! text` | yellow「我的判断」opinion box |
| `:::lead 标签` … `:::` | accent-filled summary box. Each line is `① text`: the marker, a space, then the text. |
| `:::cards` … `:::` | 2-column number cards, built as a table. Each line is `big number \| what it means`. Use an even count. |
| `:::note` … `:::` | small grey notes under a thin rule: source credit, disclaimer |

## WeChat editor rules this builder already follows

- Only inline styles. The editor drops `<style>`, classes, `position`, `grid` and flex layouts.
- Tables survive, so they are used for side-by-side layouts.
- Images can be data URIs: on paste the editor uploads each one to mmbiz.qpic.cn. Keep each image under about 1 MB; slides as JPEG q82 at 125 dpi are about 150 KB.
- Body width in the editor is about 578px, and about 677px on desktop preview. Images are width 100%.
