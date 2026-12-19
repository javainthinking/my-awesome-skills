# Scene patterns

Every pattern below exists in working form in `examples/yc-top100-2026/film.html`
(search the id prefix). That example uses global line indexes `L(i)`. In new films
prefer the template's `SL(scene,k)` so script edits don't shift every beat.
The template also has the helpers `swap`, `countUp` and `hbars`.

| Pattern | When | Example ids | Notes |
|---|---|---|---|
| Hero number | hook: the shocking total | `#hk_val`, `.hk_s` | 250px Georgia in the accent colour, `back.out` scale-in on line 0. The promise chips (01..0N) stagger in on the "N 个信号" line. |
| Source image card + Ken Burns | showing the original chart | `#ru_wall`, `#ru_wallimg` | `.card` with overflow hidden. Scale the image 1→1.12 over the scene. Fade it out before your own animated version. |
| Chip row | rules, criteria | `#ru_chips` | Stagger the chips 0.5s apart, timed to the clauses of the line. |
| Range bar | time span, coverage | `#ru_span`, `#ru_bar` | Width 0→100% over 2.4s, with labels at both ends. |
| Count-up | totals (jobs, users) | `#ru_jobsn` | `countUp(sel, 57000, t, v => …)`. Add "+" only at the end. |
| Ranked list (2 columns) | top 10 | `.pw_r` | Grid with 5 rows × 2. Accent the top 3, then dim the rest on the next line. |
| Stacked share bar + brace | concentration ("前2名≈6成") | `#pw_b1..3`, `#pw_brace` | Widths proportional to value, each segment grows on the line that names it. The brace shows the share. Put the `.note` disclaimer under it. |
| Big-vs-dots field | power law / long tail | `.pw_big`, `.pw_d` | Two big circles plus 98 small dots fading in with a 0.012s stagger. |
| SVG column chart + callouts | distribution over time | `#bt_svg`, `.bt_r`, `#bt_c1..3`, `#bt_gpt` | Animate attr y/height. `dimExcept([...])` spotlights bars. Use a dashed event marker ("ChatGPT 发布"). Rotate x labels -60°. Keep callouts above the bars and inside x 60–1030. |
| 10×10 dot grid | "39 of 100" shares | `.sp_d`, `.sp_l1/2` | Colour the subset, then glow a sub-subset. Later fly dots out (y -140) for "已退出". |
| Rank ladder | a mover climbing the ranks | `#sp_ladder`, `#sp_mk` | A vertical rail with #1/#21/#50/#100 marks. The marker and its label tween `top` together. |
| Horizontal bars by category | sector mix | `.se_b`, `#se_sum` | Recolour the bars by group on the line that regroups them (e.g. hard tech in amber). The template's `hbars()` covers the basic case. |
| Icon cards | 2 standout examples | `.se_c`, `ICON` | Inline SVG line icons (stroke var(--amber)). Quote the object keys. |
| Flow statement | cause → effect | `#se_flow` | Card → arrow → card. |
| Bubble map | geography | `.ge_b`, `#ge_70`, `#ge_out` | Radius = 30·√v, placed roughly by geography (not a real map). Accent the big ones. Use country chips for the rest. |
| Equation | derived number | `#cv_eq` | 「$1.6T ÷ 57,000 岗位 ≈ $2,800万 / 岗位」 |
| Two-point timeline ≠ | non-comparable values | `#cv_time`, `.cv_p` | |
| Two cards: this vs that | metric critique (估值 vs 收入) | `#cv_rev` | Use a dashed border for the hypothetical card. |
| Numbered conclusions | outro 3 lines | `.ou_i` | Each row enters on its own line. Fade the kicker and title before the quote. |
| Quote | metaphor line | `#ou_quote` | 72px serif, accent on one word. |
| Ask + chip | comment prompt | `#ou_ask` | |
| Follow card | last line | `#ou_follow`, `#ou_ecgp`, `#ou_btn`, `#ou_ring` | The ECG path draws with a moving dot, then the button pops and the rings pulse 3 times. Text is「关注 AI局座 / 把握最新脉搏 / ＋关注」. Don't add any other tagline. |

## Timing habits
- A block that answers a line enters 0.2–0.6s after `SL(scene,k)`. The block it replaces fades out 0.3s before.
- The scene fades in at `SC[id].start` and out 0.45s before `SC[id].end`. Don't put a beat in the last 0.5s.
- Stagger lists by 0.1–0.2s, and dot fields by 0.01s.
- `hostSpan` only in hook (from +1.4s, after the cover fades at 1.3s) and outro.

## Gotchas
- Captions: `#cap` is a flex container, so its text must be wrapped in one `<span>`. The template already does this.
- Object keys that are words used as identifiers must be quoted when building icon maps, or the page hangs.
- Everything must be deterministic in `seek(t)`: no `setTimeout`, no CSS animations, no `Date`. Use only GSAP on the paused `tl` plus `onUpdate`.
- Image paths are relative to `film/`, so assets go in `film/assets/`.
