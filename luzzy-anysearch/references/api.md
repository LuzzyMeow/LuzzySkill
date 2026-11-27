# B站接口清单（本技能实际使用，2026-10-16 实测）

所有接口均为 **GET、只读**。除特别说明外，请求头都需要：

```
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36
Referer: https://www.bilibili.com/
```

## 1. 导航 / WBI 签名

| 接口 | 说明 |
| --- | --- |
| `GET https://api.bilibili.com/x/web-interface/nav` | 未登录也返回 `data.wbi_img.img_url/sub_url`（用于算 wbi key）；登录后 `data.isLogin=true`，含 `uname`/`mid` |

WBI 签名流程（2023-03 起 Web 端风控手段，脚本内已实现）：

1. 从 `nav` 取 img_url / sub_url 的文件名 → `img_key` / `sub_key`（每日更替，脚本缓存 1 小时）；
2. `raw = img_key + sub_key`，按下面这张 64 位表重排后取前 32 位 = `mixin_key`；
3. 参数加 `wts`（秒级时间戳）→ 按 key 升序排列 → 过滤 `!'()*` 字符 → urlencode → `w_rid = md5(query + mixin_key)`。

```js
MIXIN_KEY_ENC_TAB = [46,47,18,2,53,8,23,32,15,50,10,31,58,3,45,35,27,43,5,49,33,9,42,19,29,28,14,39,12,38,41,13,37,48,7,16,24,55,40,61,26,17,0,1,60,51,30,4,22,25,54,21,56,59,6,63,57,62,11,36,20,34,44,52]
```

签名失效的表现**不是 -403**，而是返回 `v_voucher`；风控语义由 `-352` 承担。

## 2. 视频元数据

| 接口 | 参数 | 关键返回 |
| --- | --- | --- |
| `GET /x/web-interface/wbi/view`（需 WBI）或 `/x/web-interface/view` | `bvid` 或 `aid` 任选一 | `bvid/aid/cid/title/desc/pubdate/duration/owner{name,mid}/stat{view,like,reply,danmaku}/pic/pages[]` |

- `pages[]`：`cid`、`page`（从 1 开始）、`part`（分P标题）、`duration`；**分P视频要用各自 cid 重新调 playurl / 字幕接口**。
- `pic` 为封面原图（去掉 `@` 及其后参数），http 换成 https。

## 3. 字幕（AI 字幕）

| 接口 | 参数 | 关键返回 |
| --- | --- | --- |
| `GET /x/player/wbi/v2` | `bvid` + `cid` | `data.subtitle.subtitles[]`（`lan`/`lan_doc`/`subtitle_url`/`ai_status`/`ai_type`/`id_str`）、`data.need_login_subtitle` |

实测结论（重要）：

- **必须带登录 cookie**：未登录时 `subtitles=[]` 且 `need_login_subtitle=true`；带 SESSDATA 后 `need_login_subtitle=false`，直接返回轨道，**不需要**社区文章里说的 `/x/v2/subtitle/web/view` Protobuf 新接口。
- AI 字幕轨道用 `lan` 以 `ai` 开头识别（如 `ai-zh`，`lan_doc="中文"`，`ai_status=2`）；人工字幕是 `zh-Hans`（`ai_type=0`）。脚本默认优先 ai-zh，其次 zh-Hans。
- `subtitle_url` 形如 `//aisubtitle.hdslb.com/bfs/subtitle/xxx.json?auth_key=...`，**带签名时效，拿到后要立即下载**（延迟会 403，需重新查询）。
- 字幕 JSON 的 `body[]`：`from`/`to`（秒，浮点）/`content`；脚本可导出 `txt` / `srt`（`00:00:01,070 --> 00:00:02,449`）/ `json`。
- 已实测样本：BV1MfYez2E2J（zh-Hans 188 行）、BV1BbKw6XEWq（ai-zh 1790 行）、BV16vKb6YEqt（ai-zh 3553 行）。

## 4. 评论

| 接口 | 参数 | 说明 |
| --- | --- | --- |
| `GET /x/v2/reply/wbi/main`（需 WBI） | `type=1`、`oid=<aid>`、`mode=3`（0/3 仅热度，1 热度+时间，2 仅时间）、`ps`、`plat=1`、`web_location=1315875` | 热门评论（懒加载流）；签名错误返回 `-403` |
| `GET /x/v2/reply/reply` | `type=1`、`oid=<aid>`、`root=<rpid>`、`ps=1..49`（实际最多 20 条）、`pn` | **二级评论，不需要 WBI**；返回 `data.replies[]`，含 `member.uname`、`content.message`、`parent_str`（父 rpid） |

- 评论字段：`rpid`、`member.uname`、`content.message`、`like`、`ctime`、`rcount`、`replies[]`（首屏少量二级）。
- B站 评论接口据称最多只能取到最近约 1000 条，无法全量回溯。
- 实测 BV1MfYez2E2J：8 条主评论 + 12 条二级评论，全 `code=0`。

## 5. 发现类（热门 / 排行 / 搜索 / 每周必看）

| 接口 | 参数 | 实测 |
| --- | --- | --- |
| `GET /x/web-interface/popular` | `ps` ≤50、`pn`，**外加 WBI 签名 + `web_location=333.934`** | ✅ 综合热门；`data.list[]` 含 bvid/title/owner.name/stat.view。⚠️ 2026-10 实测：**不带 WBI 签名与 `web_location` 参数时一律返回 -352**（游客与登录相同），脚本已按签名方式调用 |
| `GET /x/web-interface/ranking/v2` | `rid=0`（全站）、`type=all\|rokkie\|origin` | ✅ 1-100 名。⚠️ **必须带登录态**：未登录固定返回 -352（脚本会在无 cookie 时直接给出提示） |
| `GET /x/web-interface/wbi/search/type`（需 WBI） | `search_type=video`、`keyword`、`page`、`page_size`；可选 `order`(totalrank/click/pubdate/dm/stow/scores)、`duration`(0-4)、`tids` | ✅ 标题含 `<em>` 标签需清洗；`numResults` 上限 1000、`numPages` 上限 50；自 2022-08-24 起要求带 Cookie（含 `buvid3` 时最稳，只带 SESSDATA 亦可） |
| `GET /x/web-interface/popular/series/list` | 无 | ✅ 每周必看全部期数（如第 395 期 10.09-10.15） |
| `GET /x/web-interface/popular/series/one` | `number=<期号>` | ❌ 本机实测**带不带 cookie 都返回 -352**（文档里 -352 就是它的已知错误码），属于接口常态而非 cookie 问题 |

## 6. 播放地址与下载

| 接口 | 参数 | 说明 |
| --- | --- | --- |
| `GET /x/player/wbi/playurl` | `bvid`、`cid`、`fnval`、`qn`、`platform=pc`、`high_quality=1` | 返回播放流地址 |

- `fnval`：`1`=MP4（仅 H.264，与 DASH 互斥）、`16`=DASH、`64`=HDR、`128`=4K、`2048`=AV1、`4048`=全部 DASH 流。
- **MP4 单文件路线（免 ffmpeg）**：`fnval=1` 返回 `data.format=mp4` 且 `durl[]` 只有 1 段且**含音轨**。实测 `qn=32` → `quality=16`、`size=17,040,548` 字节；`qn=64/80` → 都降级为 `quality=64`（mp4720）、`size=40,448,806`。
- DASH 实测：`fnval=4048&qn=80` → `quality=80`、`dash.video` 12 条（id=80 1920x1080，codecid 7/12/13）、`dash.audio` 3 条；`accept_description=[高清 1080P, 高清 720P, 清晰 480P, 流畅 360P]`。
- 清晰度：16=360P、32=480P、64=720P、74=720P60、80=1080P、112=1080P+、116=1080P60、120=4K、125=HDR。**720P 及以上需登录**，1080P60/1080P+/HDR/杜比需大会员。
- 音频流 id：30216=64K、30232=132K、30280=192K；取流 URL **有效期约 120 分钟**。
- **必须带 Referer**：不带 `Referer` 请求流地址返回 403；带了 Range 探测得 `206` + `magic=ftyp`。
- 本机 ffmpeg：`<USERPROFILE>\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin\ffmpeg.exe`

## 7. 封面

- `view.data.pic` 即封面地址；图片域名要求 `Referer` 留空或在 `.bilibili.com` 下（脚本用 `https://www.bilibili.com/`，实测 200）。
- 实测：BV1MfYez2E2J 封面 `image/jpeg` 156,798 字节，magic `ffd8ffe0`。
- 想要小图/其他格式可用 `@` 参数（搜索接口返回的是协议相对地址 `//i1.hdslb.com/...`）：`…jpg@112w_63h.webp`、`…jpg@1x_1c`；**去掉 `@` 及其后内容即原图**。

## 8. UP 主投稿列表（space，2026-10-17 实测）

> 日常直接用 `node scripts/bili.mjs space <mid> [--all] [--limit N] [--page N] [--size N] [--order pubdate|click]`，无需自己拼签名；本节用于排查其报错。

| 接口 | 参数 | 实测 |
| --- | --- | --- |
| `GET /x/space/wbi/arc/search`（**需 WBI 签名**） | `mid`、`ps`、`pn`、`order=pubdate\|click`、`platform=web`、`web_location=1550101`，**必须带 cookie** | ✅ `code 0`，`data.page{pn,ps,count}` + `data.list.vlist[]`（bvid/title/created/length/play/video_review/comment/description/aid/**meta**）；实测 mid=2796549 → count 17；`vlist[].meta` 即**合集信息**（id/title/intro/ep_count/stat） |
| `GET /x/polymer/web-space/seasons_series_list` | `mid`、`page_num`、`page_size` | ✅ `code 0`（有无 cookie 皆可），`data.items_lists` |
| `GET /x/space/arc/search`（旧接口） | 同上传参 | ❌ `code -799 请求过于频繁` |
| `GET /pugv/view/web/season/` | `season_id` | ❌ HTTP 404（只适用于付费课程） |

**鉴权矩阵（同一 URL，只改签名与 cookie）**：

| 组合 | 结果 |
| --- | --- |
| WBI 签名 + cookie | HTTP 200 / `code 0` ✅ |
| WBI 签名，**无 cookie** | **HTTP 412 + HTML 错误页**（**没有 `code` 字段**）→ 缺 cookie |
| 无签名 + cookie | HTTP 200 / `code -403 访问权限不足` → 缺签名 |
| 无签名、无 cookie | HTTP 200 / `code -352 风控校验失败` + `v_voucher` |

> ⚠️ `-412` **不是**只有「IP 被风控」一种含义：在 space 接口上它是**缺 cookie**的握手失败，补 cookie 立即成功。详见 `space-and-missing-subtitle.md` §1.1。

## 8.1 无字幕视频的替代来源（实测）

| 来源 | 结果 |
| --- | --- |
| `/x/web-interface/view` 的 `desc` | ✅ 作者常把配套文档站写在这里（例：「学习文档：start.gamemode1.com」）——**这是首选入口** |
| `/x/web-interface/view/conclusion/get`（AI 总结，需 WBI） | ❌ `code 0` 但 `model_result.result_type=0`、`summary=""`、`outline=[]`（实测 BV1f7XLB6E5s）→ 无内容 |
| 作者图文/文档站 | ✅ 用 `scripts/site-grab.mjs` 整站抓（VitePress：`robots.txt` → `sitemap.xml` → `<main>…</main>` → Markdown；slug **不能猜**） |

## 8.2 其它实测

- **没有字幕**：`/x/player/wbi/v2` 正常返回但 `data.subtitle.subtitles=[]`，脚本抛 `[错误] 该视频没有字幕轨道`（退出码 1）。这是**视频本身没有字幕**，重试/换 cookie/刷新 wbi 都无效。
- **AI 字幕密度**：逐句转写，信息量约为实际讲话的 1/3（实测 18:51 视频 → 13,803 字节 / 351 行）。

## 9. 错误码

| code | 含义 | 处理 |
| --- | --- | --- |
| -352 | 风控校验失败（UA 或 wbi 参数不合法） | 立即停止，等待后重试 |
| -412（**响应体 code**） | 请求被拦截（IP 被风控） | 立即停止更久，必要时换网络 |
| **HTTP 412（状态码，非 body code）** | 出现在 **space 接口**：这次请求**没带 cookie** | **补 cookie 重试即可**，不必等待；见 §8 鉴权矩阵 |
| -403 | 访问权限不足（评论接口的签名错误也会报这个） | 检查 WBI 签名 |
| -404 | 不存在 | 检查 bvid/cid/期号 |
| -101 | 未登录 | 配置 cookie |
| -509 | 超出限制 | 降低频率 |
| -799 | 请求过于频繁 | 降低频率 |

来源：bilibili-API-collect 文档（`docs/misc/errcode.md` 等）+ 本机 2026-10-16 实测。社区 fork 可读地址：https://github.com/pskdje/bilibili-API-collect
