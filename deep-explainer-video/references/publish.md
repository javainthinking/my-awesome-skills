# Publishing (视频号 / 小红书) with ego-browser

Run `ego-browser skill` first and follow its guide. Use a task space. The user
must be logged in; if a login wall appears, hand off and wait for 「登录好了」.
Confirm the publish options with the user unless they already said exactly what to do.

Prepare first:
- `out/video.mp4` and `out/cover.png`
- A short title: 视频号短标题 is 6–16 characters, e.g.「YC百强榜背后的5个信号」. 小红书 title is ≤20 characters, e.g.「YC百强榜1.6万亿背后的5个信号」.
- A description of 3–5 lines covering the signals, plus 5–7 topics (#YC #AI #硅谷 #独角兽 #OpenAI #创投 …).

## 视频号 (channels.weixin.qq.com → 发表视频)
- Upload with `setInputFiles` on the file input and wait for the upload to finish.
- Fill the description, which includes #topics, and the 短标题.
- 位置 defaults to the IP city. Set it to「不显示位置」if the user says no location. The picker sits inside shadow DOM, so coordinate clicks may be needed.
- 原创: tick it only when the user asks. You must agree to「原创声明须知」.
- Press 发表. Success shows the toast「已发表」, then redirects to /platform/post/list.

## 小红书 (creator.xiaohongshu.com → 发布笔记 → 上传视频)
- Before the page loads, deny geolocation through CDP `Browser.setPermission` (geolocation: denied) for both creator.xiaohongshu.com and www.xiaohongshu.com. Otherwise a location prompt interrupts the flow.
- Upload the video. The cover defaults to frame 0, which is the designed cover. Replace it with out/cover.png only if needed.
- Title and body: insert topics one at a time.
  - Type `#tag`, wait for the suggestion list, and click the first item **only if it equals the tag exactly**. Otherwise delete the typed text.
  - Plain-text #tags are not real topics, and duplicates happen easily. Re-read the paragraph after inserting.
- 原创声明: toggle it on when asked, and agree to the terms. Leave 地点 empty.
- Press 发布. Success shows the page「发布成功」(/publish/success).

Afterwards, finish the task space. Report what was set on each platform (title, topics, 原创, location) and anything that could not be applied.
