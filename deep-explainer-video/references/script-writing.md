# Script writing: 深度解读

The script is `script.json`, a list of `{scene, lines[]}`. Each line becomes one
TTS clip, one caption run and one animation beat. Length target: 3–4.5 min, about
35–45 lines (the YC film: 40 lines, 4:06).

## Structure
| Scene | Lines | Job |
|---|---|---|
| hook | 3 | Open with the single most shocking number, then name the source and date, then promise "N 个信号". The presenter is on screen here. |
| rules / context | 2–3 | How the data was made: what's included, the time window, the scale. This is what builds credibility. |
| signal 1..N | 3–5 each | Line 1 is「信号X：<claim>」. Then the data, then the mechanism (why it happens), then the implication (so what). One signal per scene. |
| caveat | 3–4 | 泼冷水: the limits of the data, such as selection bias, timing, or a metric that is not the right metric. This is what makes it "深度". |
| outro | 5–7 | 「我的结论是三句话」and three short lines, then a quote line (a metaphor), then a question for the comments, then the last line「关注AI局座，把握最新脉搏。」. The presenter is back. |

## Depth rules (the part viewers share)
- Every signal must go past restating the chart. Each one needs at least one of:
  - a cause (零利率 → 2021 批次多)
  - a structural reading (幂律 = VC 底层逻辑)
  - a counter-reading (速度是真的，幸存者效应也是真的)
  - a derived number (1.6T ÷ 57k 岗位 ≈ 2800万/岗位)
- Do derived arithmetic yourself and check it. Say "约" when rounding.
- Name the bias of the source, e.g. "已上市的公司进了名人堂，不在榜上".
- Take positions: the outro's three conclusions are opinions, not summaries.

## Line rules (for TTS + captions)
- 12–45 Chinese characters per line. Split longer thoughts into two lines; each split is another animation beat.
- Write numbers the way they should be read:
  - 「8520亿美元」, not「$852B」
  - 「2021年冬季批次」, not「W21」
  - 「六成」or「60%」, not「0.6」
  - 「从零到十亿美元」
- Use full-width punctuation. Captions split on ，。：；？！、 into chunks of about 26 characters or fewer.
- English proper nouns are fine (Yunxi reads them). Avoid unexplained acronyms.
- No filler such as「大家好」「那么」「我们来看看」. The first line is the number.

## Fact discipline
- Facts from the primary source: state them plainly.
- Facts from the user's pasted analysis, or from public reports: hedge in narration (「据公开估值」) and add an on-screen note (`.note`) in that scene.
- Never invent a tagline, slogan or channel description for the user. Use only「关注AI局座，把握最新脉搏」 unless they give more.
