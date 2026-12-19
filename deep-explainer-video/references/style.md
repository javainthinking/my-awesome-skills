# Visual style

Goal: the film should feel like the source's own charts came alive.

## Derive the theme from the source
1. Screenshot the source page, or open its figures. Note the background, the accent colour(s), the text colour, the chart style (flat bars, dots, map, logo wall) and the title font feel (serif or sans).
2. Map these onto the `:root` vars in film.html:
   - `--bg` / `--bg2`: background. Dark versions work best on mobile.
   - `--or` (main accent), `--or2` (accent on dark text), `--amber` (secondary highlight).
   - `--cream` (text), `--mute` (secondary text), `--line` (hairlines).
   - Fonts: `--serif` for titles, `--sans` for body, `--num` for big numbers.
3. Update the `#bg` gradients and `.host` image backdrop colour (portrait prompt) to the new `--bg`.
4. Make SVG charts use the same vars, or the literal hex values in SVG attributes.

## Preset: YC (used for YC Top 100)
`--bg #1a0c09`, `--or #ff6a1f`, `--or2 #ff9a5c`, `--amber #ffc46b`, `--cream #f6efe6`,
`--mute #a8958a`. Titles use Songti SC bold, numbers use Georgia bold, body uses PingFang SC.
The texture is a faint dot grid with orange radial glows.

## Layout rules (1080×1920, mobile)
- Header and progress bar sit at y 62–122. Kicker at y 168, title at y 214 (76px serif). Middle scenes push content +150px via `.mid`.
- The content zone is y 330–1380 and x 60–1020.
- Captions: band 1400–1820, text 52px at y 1470. Platform UI (like/comment buttons) sits on the right side and along the bottom 300px. Keep key numbers left and centre.
- Minimum font size: 24px for notes, 30px or more for anything that must be read.
- One idea per frame. Swap blocks (`swap()`) instead of stacking.
- The cover is the first frame and holds for 1.3s:
  - kicker, then a huge 2-line headline (128px) with the biggest number in the accent colour, then「背后的 N 个信号」
  - the key chart in a tilted, glowing card with a badge
  - the presenter below, and a source line at the bottom
