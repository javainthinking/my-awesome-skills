# Publishing to 公众号 with ego-browser (proven 2026-12-19)

Run `ego-browser skill` first and follow its rules. Coordinates below are for a 1280×900 window (viewport about 1028×848); take a screenshot and adjust if yours differ.

Defaults: author **麻辣戈壁**, 原创 on, 赞赏 on (赞赏作者 → 麻辣戈壁), 原文链接 = `source` from the front matter, 群发通知 on. Always ask before pressing 发表 unless the user already said to publish.

## 1. Login (needs the user)

```js
const task = await createTaskSpace("publish wechat article <slug>");
const p = task.page("p1");
const { targetInfo } = await p.cdp("Target.getTargetInfo");
const w = await task.cdp("Browser.getWindowForTarget", { targetId: targetInfo.targetId });
await task.cdp("Browser.setWindowBounds", { windowId: w.windowId, bounds: { windowState: "normal" } }).catch(() => {});
await task.cdp("Browser.setWindowBounds", { windowId: w.windowId, bounds: { left: 80, top: 60, width: 1280, height: 900 } });
await p.goto("https://mp.weixin.qq.com/");
await p.cdp("Page.bringToFront");
```

- If the URL stays on `mp.weixin.qq.com/` with a QR code, call `task.handOff()` and ask the user to scan the code **on the page** with the admin WeChat. A QR code relayed elsewhere (Feishu, a screenshot) does not work.
- Enlarge the window first: in a small window the QR code doesn't render, and the user sees nothing to scan.
- After login the URL is `/cgi-bin/home?...&token=NNN`. Read the token from it.

## 2. New article

Go straight to the editor; `text=文章` on the home page is ambiguous.

```js
await p.goto(`https://mp.weixin.qq.com/cgi-bin/appmsg?t=media/appmsg_edit_v2&action=edit&isNew=1&type=77&createType=0&token=${TOKEN}&lang=zh_CN`);
```

1. Title: click (450,209), then `keyboard.insertText(title)`.
2. Author: click (400,245), then `insertText(author)`.
3. Body: click (400,287), then paste the built HTML:
   ```js
   const html = await fs.readFile(P + "/out/article.html", "utf8");
   await p.keyboard.paste({ text: html.replace(/<[^>]+>/g, "\n"), html });
   ```
   - Wait about 8 s. Every data-URI image is uploaded to `mmbiz.qpic.cn` by itself.
   - To verify, find the longest `.ProseMirror` and check its `img[src^="https://mmbiz"]` count = image count, all with `naturalWidth > 0`.
   - Bare `img.ProseMirror-separator` tags are editor internals; ignore them.
4. Click **保存为草稿** (600,815). Look for「已保存」.
   - The footer may keep showing「自动保存失败」after a big paste. It's harmless as long as manual saves succeed: the 历史版本 list shows「手动保存」.

## 3. Settings below the body

Scroll there with `scrollIntoView` on the element whose text is 「未声明」 or 「赞赏」, then take a screenshot to get coordinates.

- **摘要**: click the summary box right of the cover, press `ControlOrMeta+a`, then `insertText(summary)`.
- **封面**:
  1. Hover the cover box, then choose 「从图片库选择」.
  2. Click the dialog's「上传文件」(about 919,186) under `waitForFileChooser`, and `setFiles(out/cover.png)`. The new image is selected automatically.
  3. Click 「下一步」 with a JS click on the visible dialog button.
  4. In 编辑封面, the 2.35:1 crop is fine. Click the **1:1** preview on the right (about 811,393): its crop box starts at the left edge.
  5. Drag the box to the centre: `mouse.down` at its centre, move in steps, `mouse.up`. With the image shown 594px wide the square is 252px, so the box's centre goes to x≈378.
  6. Click 确认 (557,816).
- **原创**:
  1. Click 「未声明」. The dialog defaults to 文字原创, with the author filled in and 快捷转载 on.
  2. Tick 「我已阅读并同意」 (306,644), then click 确定 (449,689).
- **赞赏**: click the 赞赏 row's value. The dialog is pre-filled with 赞赏作者 → 麻辣戈壁 and the agreement ticked; click 确定 (452,694).
- **原文链接**:
  1. Click 「未添加」 next to 原文链接. A popover opens above it with `input[placeholder*="原文链接"]`.
  2. `p.fill()` the input, then click the popover's 确定 by coordinates. Get them from the visible buttons whose text is 确定.
  3. A JS `.click()` on a parent search misses it, and clicking elsewhere closes the popover without saving.
  4. Check that the row shows the URL.
- 创作来源 becomes 「无需声明」 by itself.

Save the draft again.

## 4. Check, then publish

1. Scroll the editor in steps of 640px and take screenshots. Stitch them into strips and look at every one: formatting kept, no missing or broken images.
2. Ask the user to confirm, unless they already said to publish.
3. Click **发表** (821,815). The dialog shows 群发通知 on with「还有N次通知次数」. Click 发表 (449,563), then 继续发表 (449,607).
4. A **微信验证** QR dialog appears; the admin must scan it on the page and confirm on the phone.
   - `bringToFront`, `task.handOff()`, and tell the user.
   - When the page shows「扫码成功，请在扫码的微信上按提示操作」, the remaining step is on their phone.
5. After the user says done, `takeOverTaskSpace`, go to the home page, and read 「近期发表」.
   - The new item shows「发表中」for a minute, then「已发表」.
   - WeChat may also make a 贴图 draft from the article. Mention it; don't publish it unasked.
6. `task.finish({ keep: [] })`.
