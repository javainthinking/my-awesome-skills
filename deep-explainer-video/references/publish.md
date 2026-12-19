# Publishing (视频号 / 小红书) with ego-browser

Proven on two posts (YC Top 100, AI funding Top 50). Run `ego-browser skill` first
and follow its guide. Use one task space for both platforms, e.g.
`createTaskSpace("publish <topic> video")`. Each code block below is one
`ego-browser nodejs <<'EOF' … EOF` round. Use absolute paths for files.

Confirm the options before pressing 发表 / 发布, unless the user already said to publish
and named them. Default for this user: **原创 on, no location**.

## 0. Prepare the copy
- `VIDEO`: `out/<name>.mp4`. The cover is frame 0, so no separate cover upload is needed.
- 视频号短标题: 6–16 characters, e.g.「AI融资前50轮的6个信号」.
- 小红书标题: ≤20 characters, e.g.「3870亿AI融资背后的6个信号」.
- Body:
  - one hook line ending with「我拆出了N个信号👇」
  - one line per signal, `1️⃣ 关键词：一句数据`
  - the source credit, e.g.「数据：X 整理自公开报道，部分金额为估算」
  - a question for the comments
- Topics: 5–7, e.g. #AI #人工智能 #融资 #OpenAI #创投, plus the companies in the video.

## 1. Window first (prevents "no login prompt" and failed clicks)
ego lite's window can shrink to about 500×400. Then the QR code never renders,
screenshots time out, and clicks land outside the viewport. Fix the window before
any hand-off, and whenever `innerWidth` is under 1000:
```js
const task = await useTaskSpace(NAME); const p = task.page("p1");
const { targetInfo } = await p.cdp("Target.getTargetInfo");
const w = await task.cdp("Browser.getWindowForTarget", { targetId: targetInfo.targetId });
await task.cdp("Browser.setWindowBounds", { windowId: w.windowId, bounds: { windowState: "normal" } }).catch(() => {});
await task.cdp("Browser.setWindowBounds", { windowId: w.windowId, bounds: { left: 80, top: 60, width: 1280, height: 900 } });
await p.cdp("Page.bringToFront");
console.log(await p.evaluate(() => [innerWidth, innerHeight]));
```

## 2. Login check and hand-off
- 视频号: open `https://channels.weixin.qq.com/platform/post/create`. If the snapshot shows「登录视频号助手」or a `login.html` link, the login has expired.
- 小红书: open `https://creator.xiaohongshu.com/publish/publish?source=official&from=tab_switch&target=video`. When logged in, the account name (e.g. AI局座) shows.
- Do the logged-in platform first. Then for the other one:
  1. Run section 1.
  2. `goto` the login page.
  3. Take a screenshot to confirm the QR code is visible. If it shows「加载失败」, reload.
  4. `task.handOff()`, and tell the user to scan and reply「登录好了」.
  5. Resume with `takeOverTaskSpace(NAME)` and use `task.page("p1")`. `userPage()` can be undefined.

## 3. 小红书
```js
// a) deny geolocation for both origins (else a location prompt takes over)
const { targetInfo } = await p2.cdp("Target.getTargetInfo");
for (const o of ["https://creator.xiaohongshu.com", "https://www.xiaohongshu.com"])
  await p2.cdp("Browser.setPermission", { permission: { name: "geolocation" }, setting: "denied", origin: o, browserContextId: targetInfo.browserContextId });
// b) upload
await p2.waitForSelector("input[type=file]", { state: "attached", timeout: 15000 });
await p2.setInputFiles("input[type=file]", [VIDEO]);
await p2.waitForFunction(() => /上传成功|重新上传|替换视频/.test(document.body.innerText), undefined, { timeout: 300000 });
// c) title + body (tiptap editor)
await p2.fill("input[placeholder='填写标题会有更多赞哦']", TITLE);
await p2.evaluate(() => { const e = document.querySelector(".tiptap"); e.scrollIntoView({ block: "center" }); e.focus(); });
for (const l of LINES) { await p2.keyboard.insertText(l); await p2.keyboard.press("Enter"); }
```
**Topics.** Add them one at a time, and accept a topic only when the first suggestion matches exactly:
```js
const toEnd = () => p2.evaluate(() => { const e = document.querySelector(".tiptap"); e.focus(); const s = getSelection(); s.selectAllChildren(e.lastElementChild); s.collapseToEnd(); });
const items = () => p2.evaluate(() => [...document.querySelectorAll("[role=tooltip] *, .tippy-box *")].filter(n => n.children.length === 0 && n.offsetParent && n.textContent.trim().startsWith("#")).map(n => n.textContent.trim()));
for (const tag of TAGS) {
  await toEnd(); await p2.keyboard.type("#" + tag); let ok = false;
  for (let k = 0; k < 20 && !ok; k++) { await new Promise(r => setTimeout(r, 500));
    if ((await items())[0] === "#" + tag) ok = await p2.evaluate(t => { const n = [...document.querySelectorAll("[role=tooltip] *, .tippy-box *")].find(n => n.children.length === 0 && n.offsetParent && n.textContent.trim() === t); if (!n) return false; n.parentElement.click(); return true; }, "#" + tag); }
  if (!ok) for (let i = 0; i <= tag.length; i++) await p2.keyboard.press("Backspace");   // never leave plain-text #tags
}
```
Real topics render as `#名称[话题]#` in the editor's innerText. Some tags (e.g. #AI, #DeepSeek) may get no exact match. After a few topics the suggestion list can also stop appearing. Keep the ones that worked, and report the missing ones.

**原创声明.**
1. Turn on the switch in its row: give it an id, then click it.
2. In the dialog that opens, click the checkbox simulator, then the button.
```js
await p2.evaluate(() => { const t = [...document.querySelectorAll("*")].find(n => n.children.length === 0 && n.textContent.trim() === "原创声明"); t.closest("div").parentElement.querySelector(".d-switch").id = "orig-sw"; });
await p2.click("#orig-sw", { label: "turn on original declaration" });
// dialog「笔记完成原创声明后…」: tick terms + 声明原创
await p2.evaluate(async () => { const ft = [...document.querySelectorAll(".footer")].find(f => /声明原创/.test(f.innerText));
  ft.querySelector(".d-checkbox-simulator").click(); await new Promise(r => setTimeout(r, 500)); ft.querySelector("button").click(); });
// verify: row's .d-switch-simulator has "checked"; dialog header no longer visible (offsetParent null)
```
**Location.** Leave 添加地点 empty.

**Publish.** The 发布 button is not found by `querySelectorAll("button")`. Take a `snapshot({ scope: "full_page" })`, find `button [ref=N, loc=role:button[name="发布"]]`, then call `p2.click("@N")`. Success means the URL contains `/publish/success` and the page shows「发布成功」.

## 4. 视频号
The form lives partly in shadow DOM. Find the targets with a shadow-walking `evaluate`, then click with the mouse.
```js
// a) upload: the upload area is a button in the snapshot (text「支持上传 8 小时以内…」)
const ch = p1.waitForFileChooser({ timeout: 10000 });
await p1.click("@<upload ref>", { label: "open video upload" });
await (await ch).setFiles(VIDEO);
// done when the snapshot under「发表动态」shows the preview + text "删除" (poll the snapshot;
// do NOT scan all leaf text for "%" — <style> nodes match and flood the output)
// b) description + topics + short title
await p1.click("@<描述 ref>", { label: "focus video description" });   // container under「视频描述」
await p1.keyboard.paste(BODY + "\n");
await p1.keyboard.type(TAGS.map(t => "#" + t).join(" ") + " ");      // 视频号 parses #topics from text
await p1.fill("input[placeholder='填写短标题有机会获得更多流量']", SHORT_TITLE);
```
**Location.** It defaults to the IP city, e.g. 香港特别行政区. That city text appears **twice**: once in the preview (small) and once as the form field (wider than 60px). Click the form field, then click「不显示位置」:
```js
const pick = txt => p1.evaluate(({ txt }) => { let el = null; const walk = r => r.querySelectorAll("*").forEach(n => { if (n.shadowRoot) walk(n.shadowRoot);
  if (n.children.length === 0 && n.textContent.trim() === txt && n.getBoundingClientRect().width > (txt === "不显示位置" ? 0 : 60)) el = el || n; }); walk(document);
  if (!el) return null; el.scrollIntoView({ block: "center" }); const b = el.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; }, { txt });
const city = await pick("<当前城市>"); await p1.mouse.click(city[0], city[1], { label: "open location picker" });
await new Promise(r => setTimeout(r, 1500));
const hide = await pick("不显示位置"); await p1.mouse.click(hide[0], hide[1], { label: "hide location" });
// verify: snapshot text after "位置" is "不显示位置"
```
**原创.** Do these in order:
1. Click the checkbox that follows the text「声明原创」in the snapshot.
2. A「原创权益」dialog opens. Take a screenshot and click its agreement checkbox by coordinates, at about (253, 472) in a 1028-wide viewport.
3. Click the dialog's `button[name="声明原创"]` ref.
4. Verify with a screenshot that the 声明原创 checkbox is ticked.

**Publish.** Click `loc=role:button[name='发表']`, then wait for the URL to match `/post\/list/`. The list is in shadow DOM, so check that the new description appears first with a shadow-walking text read.

## 5. Finish and report
Run `task.finish({ keep: [] })`. Then report for each platform:
- title and short title
- the topics that actually attached, and the ones that did not
- 原创 on, and which terms were agreed to on the user's behalf
- location setting

Both posts still go through platform review. Status is in 视频号助手 → 视频管理 and in 小红书 → 笔记管理.
