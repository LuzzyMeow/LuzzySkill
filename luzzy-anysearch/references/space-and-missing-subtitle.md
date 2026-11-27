# UP 主投稿列表（space）与「这个视频没有字幕」怎么办

2026-10-17 实测补充。**本册专门讲两类「正常流程走不通」的情况**：想按 UP 主列全部投稿，以及想看的视频根本没有字幕。
结论先行：**前者要 WBI 签名 + 登录 cookie；后者不是登录问题，改走作者给的图文版/文档站。**

## §1 UP 主投稿列表（含合集信息）

> **先用脚本，别手搓**：`node scripts/bili.mjs space <mid 或空间URL> [--all] [--limit N] [--page N] [--size N(≤50)] [--order pubdate|click]`
> 例：`node scripts/bili.mjs space 2796549 --all --limit 100`。脚本已内置 WBI 签名与 Cookie；未登录时会先告警，若仍被拒会明确提示「HTTP 412 = 缺 cookie」。下面的接口细节用于排查脚本报错或需要扩展时。

| 项 | 值 |
| --- | --- |
| 接口 | `GET https://api.bilibili.com/x/space/wbi/arc/search` |
| 必填参数 | `mid`、`ps`、`pn`、`order`（`pubdate` 按发布 / `click` 按播放）、`platform=web`、`web_location=1550101` |
| 签名 | **必须 WBI 签名**（见 `api.md` §1 的签名流程） |
| 登录态 | **必须带登录 cookie** |
| Referer | `https://space.bilibili.com/`（`https://www.bilibili.com/` 亦可） |

返回结构：

- `data.page = { pn, ps, count }` —— 分页信息，`count` 是投稿总数；
- `data.list.vlist[]` —— 每条含 `bvid` / `title` / `created`（时间戳）/ `length`（`mm:ss`）/ `play` / `video_review`（弹幕）/ `comment` / `pic` / `description` / `aid` / `meta`；
- `data.list.slist[]` —— 合集中的条目（一般为空）；
- **`meta` = 合集/系列信息**：`meta.id` / `meta.title` / `meta.intro` / `meta.ep_count` / `meta.stat{view,favorite,like,...}`。

> 一次请求即可拿到「投稿列表 + 合集归属」。`meta.intro` 常含作者的环境声明——例：VRLearn 的合集 intro 是「相关游戏：VRChat，使用Unity版本：2022.3.22f1」，`ep_count=16`，`id=5657615`。

### §1.1 鉴权矩阵（2026-10-17 实测，mid=2796549，ps=5）

| 请求方式 | 结果 | 含义与处理 |
| --- | --- | --- |
| **WBI 签名 + cookie** | HTTP 200，`code 0`，`count=17` ✅ | 唯一可用组合 |
| WBI 签名，**不带 cookie** | **HTTP 412** + **HTML 错误页**（不是 JSON，没有 `code` 字段） | 缺登录态 → **补 cookie 后重试** |
| **不带签名** + cookie | HTTP 200，`code -403 访问权限不足` | 缺 WBI 签名 → **补签名后重试** |
| 不带签名、不带 cookie | HTTP 200，`code -352 风控校验失败` + `v_voucher` | 两者都缺 |

**⚠️ 这是本技能里最容易误判的一处：`-412` 的语义随接口而变。**

- 在**评论/其它普通接口**上，`-412` 通常表示 IP 被风控 → 停更久、必要时换网络；
- 在 **space 接口**上，`HTTP 412 + HTML` 表示**这个请求没带 cookie**（带签名但不带 cookie 就会被这样拒），**补上 cookie 就能立刻成功**，不需要等 30 分钟。
- 因此：遇到 `-412` 时先看它出现在哪个接口、以及是 **HTTP 状态码**还是**响应体里的 `code`**。**不要无条件套用「立即停止更久」**。

### §1.2 不要用的旁路（实测失败）

| 旁路 | 结果 |
| --- | --- |
| `/x/space/arc/search`（不带 `wbi` 的旧接口） | `code -799 请求过于频繁`，即便频率很低 |
| `/x/space/top/arc/search` | HTTP 404 HTML 错误页 |
| `/pugv/view/web/season/?season_id=…`（想按合集取） | HTTP 404（该接口只适用于付费课程） |
| 服务端直接 fetch `space.bilibili.com/<mid>/video` 页面 | 返回拦截页，不是渲染结果 |
| Node 里直连空间 API 且无签名 | `-352` / `-403`，见上表 |

**合集可用**：`GET /x/polymer/web-space/seasons_series_list?mid=<mid>&page_num=1&page_size=20` → `code 0`，`data.items_lists`（带不带 cookie 都能通）。

### §1.3 想要「UP 主页渲染后的列表」时

用 Tabbit 浏览器读 DOM（浏览器侧已登录，最省事；用法与纪律见 `tabbit.md`）：

- 打开 `https://space.bilibili.com/<mid>/video`，`waitUntil:'domcontentloaded'` 后 `page.evaluate` 读 DOM；
- 卡片选择器：`.upload-video-card, .bili-video-card, .small-item, .video-card`；取 `a[href*="/video/BV"]` 的 BV 号与 `innerText`；
- ⚠️ **响应式布局会把同一张卡片渲染两次**，按 BV 去重；
- ⚠️ 在 space 页面里 `fetch("/x/web-interface/nav")` 会打到 `space.bilibili.com` 而得到 404 HTML（**相对路径 ≠ api 域**）；要调 API 得用绝对地址，且仍受风控约束——**读 DOM 更省事**。

## §2 「这个视频没有字幕」怎么判断、怎么补救

### §2.1 现象与含义

```text
[错误] 该视频没有字幕轨道      （脚本退出码 1）
```

**含义：该视频既没有人工字幕，也没有 AI 字幕**（B站只对一部分视频生成 AI 字幕）。
**这不是**登录态问题，**也不是**签名问题 —— 重跑、换 cookie、刷新 wbi key 都无效，**别浪费请求**。

实测（2026-10-17）：`BV1GXV96CEwM`、`BV1hKZCBnE2r`、`BV1vV3R6GEw1`、`BV1NvuvzUEch` 均报此错；其中 `BV1GXV96CEwM` **重复抓取仍无字幕**（可复现）。

### §2.2 排查顺序（3 步，别跳）

1. `node scripts/bili.mjs info <BV>` —— 若元数据正常返回，说明网络、签名、登录态都没问题，问题**在视频本身没有字幕**；
2. `subtitle` / `watch` 仍报「没有字幕轨道」→ **停止重试**；
3. 走替代来源（§2.3）。

### §2.3 替代来源（按优先级）

| 优先级 | 来源 | 说明 |
| --- | --- | --- |
| 1 | **视频简介 `desc`** | 作者常在这里放配套资料地址。例：VRLearn 系列简介里有「学习文档：start.gamemode1.com」→ 顺着就能找到**比字幕更完整的图文版** |
| 2 | **作者自己的图文/文档站** | 有图文版就优先图文版，见 §3；作者本人往往声明「图文版优先于视频」 |
| 3 | **评论 / 置顶** | 作者会在评论区补充（`comments` 子命令） |
| 4 | 视频页 DOM（Tabbit） | 读网页里的简介、分P、章节 |
| ❌ | `/x/web-interface/view/conclusion/get`（AI 总结） | 实测（WBI 签名，BV1f7XLB6E5s）：`code 0` 但 `model_result.result_type=0`、`summary=""`、`outline=[]` → **没有 AI 总结可拿，不要当兜底** |

### §2.4 附带事实：AI 字幕本身也不等于全文

AI 字幕是**逐句转写**，信息密度约为实际讲话的 **1/3**（实测：18:51 的视频只 13,803 字节 / 351 行）。
→ **只能拿流程骨架**；对「照着做」的教程，**图文版/文档站优先**，字幕用来补上下文。

## §3 从视频找到图文版，并把全文抓下来

### §3.1 适用站点

**VitePress**（服务端预渲染的静态文档站）最常见，例如 `https://vrclearn.gamemode1.com/`。
判断特征：`robots.txt` 里有 `Sitemap:` 行，页面 HTML 里正文装在 `<main ...>` 内。
**这类站不需要浏览器，纯 `fetch` 即可**（`mcp__anysearch__extract` 或 `web_fetch` 对这类站常常也能取，但要逐页调用；批量抓用脚本更稳）。

### §3.2 抓取流程（5 步）

1. `GET <站点>/robots.txt` → 找 `Sitemap: <url>`；
2. `GET sitemap.xml` → 收全部 `<loc>`；
   **⚠️ 不要猜 slug**：猜错的页面会 `extract_failed`。真实 slug 举例：`/docs/unity/install-unity-hub`（而不是 `/docs/start/starter-install-unity-hub`）——**先用 sitemap 拿到真实 URL 再抓**；
3. 逐页 `GET`（**串行、间隔 ≥ 1200ms**）→ 截取 `<main …>` 到 `</main>` 之间的片段；
4. 片段跑一个轻量 html2text：`h1-h6` → `#`～`######`、`<li>` → `- `、`<pre>` → 代码块、`<tr>/<td>` → 表格行、`<img alt="x">` → `[图片: x]`；最后解码 HTML 实体、合并空白；
5. 落盘：`<板块>__<slug>.md`（首行 `# 标题` + `> 来源: URL`），并写一份 `_index.json`（`slug/url/title/chars/bvs`）。

**顺手做一件很有用的事**：提取每页里的 `BV[0-9A-Za-z]{10}`，建立 **BV ↔ 图文页映射** —— 这样「某视频没有字幕」时可以直接跳到对应正文（VRLearn 的实测映射见下）。

### §3.3 实现要点（照抄不会踩坑）

- 正文容器的属性顺序是 `<main class="main" data-v-…><div style="position:relative;" class="vp-doc _docs_…">`;
  **用 `<div class="vp-doc` 前缀匹配会失败**，**必须从 `<main` 起切、切到 `</main>`**。
- 站点若把正文放在别处，退路是：`article` / `.vp-doc` / `#content` / `main`，取长度最大的那个块。
- 遵守 `robots.txt`，串行慢抓；这只是公开文档页的只读访问。

### §3.4 实测结果（VRLearn，2026-10-17）

- sitemap 共 **39 个 `/docs/...` URL**（另 1 个 `/`），全部抓取成功；正文长度 59–4095 字符；
- 落盘目录：`<VRCHAT_ROOT>\tools\vrlearn-docs\`，命名为 `docs__<板块>__<slug>.md`，板块 ∈ {`alcom`, `avatarsdk`, `howtouse`, `onemorething`, `start`, `unity`}；
- 4 条无字幕视频里，**3 条能找到对应图文页**（`BV1hKZCBnE2r` → `onemorething__videotogether`；`BV1GXV96CEwM` → `avatarsdk__rusk-hoshinoai-12`；`BV1vV3R6GEw1`、`BV1NvuvzUEch` 属尚未出图文的世界/预告类，**无对照页**）。

> 结论：**「没有字幕」不等于「没有内容」**。先读简介 → 找作者的文档站 → 用本册 §3 的方法整站抓下来，往往比字幕更完整。

## §4 其它实测小坑

| 现象 | 真相 | 处理 |
| --- | --- | --- |
| `get-cookie.mjs --save` 提示已写入，但 **PowerShell 里退出码是 1** | 脚本把中文提示写到 stderr，PowerShell 会当成 `NativeCommandError` | **别据此判定失败**；用 `node scripts/bili.mjs cookie` 复核（会打印 `hasCookie/sessLen/source`） |
| `bili_cookie.txt` 里只有一行、没有 `DedeUserID` | 正常。脚本按 `key === 'SESSDATA'` 解析，单行 `SESSDATA=<值>` 就够（实测 `sessLen 222`，2027-04-14 到期） | 不需要手改格式 |
| `-412` 到底停不停 | 见 §1.1：**先看是哪个接口、是 HTTP 状态还是 body code** | space=缺 cookie → 补 cookie；其它接口 → 按 `safety.md` 停 |
