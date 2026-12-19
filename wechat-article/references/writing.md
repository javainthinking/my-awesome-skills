# Writing a deep-analysis 公众号 article

The goal is an article a busy reader finishes: real analysis and opinions, but plain words, short paragraphs and a visible structure.

## Before writing

1. Read the whole source: every page of a PDF or deck, not only the summary.
   - `slides.py` writes `slides/text.txt` with the text of every page.
   - Look at the contact sheets so you know what each chart shows.
2. List the facts with their page numbers. Every number in the article must come from the source or be marked as yours.
3. Decide the angle: what is the ONE thing this source changes in how a reader sees the topic? It becomes the title and the opening.
4. Pick the images. Choose 15–25 slides for a long report, and only the ones that carry an argument:
   - Charts with a clear message, frameworks, comparisons.
   - Skip covers, section dividers, disclaimers, logo walls and agenda pages.
   - Keep every figure the article itself contains when the source is a web article.

## Structure (what worked)

1. **Opening**: who published what and when, then the single sentence that captures it. The second paragraph gives the big number behind it.
2. `:::lead` box, 三句话读懂: three conclusions, one line each.
3. `:::cards`: 4–6 headline numbers, each with a short label.
4. **8–10 numbered sections** `## 01 | …`. Each section:
   - a title that states a claim, not a topic: 「算力：需求是供给的 3.5 倍，巨头开始借钱建」, not 「算力」;
   - the data, with the slide right after the paragraph that talks about it;
   - the mechanism: why it happens;
   - `!! 我的判断`: your opinion. Agree, disagree, add a caveat, or say what it means for the reader.
5. **A section on blind spots**: the source's stance (e.g. a VC talking its own book), data caveats (one platform's numbers), and what could break the story.
6. **写在最后**: three take-aways as a list, then one memorable closing line.
7. `:::note`: source credit (title, date, authors), 「文中图片均来自原文」, and a disclaimer if the topic is about money.

## Style

- Short paragraphs of 2–4 sentences. One idea per paragraph.
- Bold only the one phrase per paragraph that a skimmer must see.
- Translate jargon on first use: 「ZIRP 时代（2018—2022 年零利率时期）」.
- Give numbers in Chinese units: 5260 亿美元, 3.9 万亿美元. Write ratios as 「3.5 倍」.
- Keep proper nouns in their original form (OpenAI, CoreWeave). Translate a slide's English labels into Chinese in captions.
- Captions say what to look at: 「红框：资本开支吃掉了全部经营现金流」, not 「图 9」. End them with 「｜图源：X」.
- Opinions must be specific and arguable. Avoid 「值得关注」「意义重大」.
- Include a China angle when the data has one. Readers care, e.g. Chinese open-weight models in the token data.

## Title

- 16–24 characters, with a hook plus a number or a contrast: 「AI开始“卖工作”：40万亿美元的新战场」.
- No clickbait the article can't back up. No 「震惊」.
- Summary (≤120 characters): the source, plus 2–3 findings with numbers.

## Check before building

- Re-add every sum and ratio you derived yourself (e.g. 1.8T ÷ 526B = 3.4–3.5×).
- Every image you reference exists.
- Use the account name for the platform: 公众号 is AI局中局; the video platforms use AI局座.
