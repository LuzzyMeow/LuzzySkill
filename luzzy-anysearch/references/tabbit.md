# Tabbit 说明（浏览器自动化 + 本技能如何用它取登录态）

## Tabbit 是什么

Tabbit 是本机安装的 AI 浏览器（Lightyear AI 出品，免费，支持 Windows/macOS；2026-03-02 公测、2026-06-09 发布 1.0）。它自带一个本地 CLI `tabbit-cli`，通过 Playwright 驱动真实浏览器完成导航、点击、读页面、读 cookie 等操作。

- 官网（**没装就提示用户到这里下载**）：https://www.tabbit.ai/
- 中文落地页：https://go.tabbit.ai/rabbit-browser/zh-cn
- 本机 CLI 路径：`<USERPROFILE>\AppData\Local\Tabbit\LocalAgent\bin\tabbit-cli.exe`

检测是否已安装（PowerShell）：

```powershell
Test-Path "$env:LOCALAPPDATA\Tabbit\LocalAgent\bin\tabbit-cli.exe"
```

**若返回 False：告诉用户“本机未检测到 Tabbit，请到 https://www.tabbit.ai/ 下载安装并登录 B站 后重试；也可以用 `$env:BILI_SESSDATA` 手动提供 SESSDATA。”——不要静默失败。**

## 本技能为什么依赖它

B站 字幕必须登录才能取（见 `cookie.md`），而 Tabbit 的 Playwright 接口能**直接读出 httpOnly 的 SESSDATA**，比解密 Chrome 的加密数据库（要 DPAPI + AES-GCM，还可能被文件锁挡住）更省事、更可靠。`scripts/get-cookie.mjs --source tabbit` 就是这么实现的。

## 命令速记

```powershell
$cli = "$env:LOCALAPPDATA\Tabbit\LocalAgent\bin\tabbit-cli.exe"
& $cli create --task "任务名"                                  # 建任务（拿到 task 名）
Get-Content -Raw -Encoding UTF8 script.js | & $cli nodejs --task "任务名" --request-id 唯一ID --timeout-ms 120000
& $cli finish --task "任务名"                                  # 收尾
```

要点：

- `--request-id` **每次都要换新的**，重复 ID 只会返回上一次的 receipt 而不重跑。
- 内联 JS 支持 top-level `await` / `return`；返回值在 `result.value`。
- 默认 60 秒截止，`--timeout-ms` 最大 `180000`。
- 可用全局对象：`page`、`pages()`、`usePage`、`context`、`browser`、`tabbit`、`expect`、`assert`、`artifactPath`、`reportIssue`。
- 读 cookie 的一行写法：`const cookies = await context.cookies('https://www.bilibili.com')`。
- 可上报的错误码：`AUTHENTICATION_REQUIRED`（没登录）、`SITE_ACCESS_BLOCKED`、`BROWSER_ERROR_PAGE`、`SITE_RATE_LIMITED`。

## 完整 Tabbit 技能在哪（项目内自带）

用户要求“完整提取 tabbit 技能、不要精简”，并且希望这个技能自带依赖，因此**整份 Tabbit 技能已经打包进本项目**：

- **`vendor/tabbit/`** —— 完整原样拷贝：62 个文件、1,066,827 字节，未做任何删减。
  - 技能说明：`vendor/tabbit/SKILL.md`（260 行）、`vendor/tabbit/agents/openai.yaml`、`vendor/tabbit/references/{recovery.md,advanced-operations.md}`
  - **14 个站点 playbook**：`vendor/tabbit/playbooks/<站点>/manifest.json`（amazon、bilibili、bytedance-resume、feishu-base、github、goofish、google、jingdong、taobao、weibo、x-com、xiaohongshu、xiaoyuzhou、youtube）；bilibili 另有 `webmcp.md` + `webmcp.js`
- 项目内**只有这一份**：原先 `<VRCHAT_ROOT>\skills\tabbit\` 的独立拷贝已于 2026-10-16 删除（两份逐文件 SHA256 完全一致，删的是纯重复）。共用浏览器的中文补充说明在 `vendor/USAGE-NOTES.zh-CN.md`。
- 原始安装位置：`<USERPROFILE>\AppData\Local\Tabbit\LocalAgent\skills\tabbit`（另有说明文件 `<USERPROFILE>\.agents\skills\tabbit\SKILL.md`）。

> **上游与更新**：Tabbit 侧内容为 Tabbit 应用**安装时自带**的官方技能，随应用升级而更新。需要最新版时，从上述应用目录重新拷贝覆盖 `vendor/tabbit/`（保持逐字节原样），**不要手工改写上游文件**。anysearch 侧同样为上游技能，拉取与更新方式见项目根 `SKILL.md` 的「上游来源与更新」一节。

## 共用浏览器纪律（最重要，务必遵守）

Tabbit 用的是**用户自己的浏览器和登录态**，不是沙箱、不是无头浏览器：

> **你打开的页面，用户在屏幕上直接看得到；你的导航、点击、输入都发生在用户眼前。**

因此每次用 Tabbit 都必须做到：

1. **只操作自己的页面**。`page` / `pages()` 只会列出**本任务拥有的**标签页；需要用户的既有标签页时，必须先用 `create --task NAME` + `tabbit-cli tabs --state available|owned|claimed` 明确获取（`--tab/--group`），**未经用户同意不要去获取，更不要关闭用户的标签页**。
2. **不碰用户原有的标签页**：不做 `close()`、不导航、不刷新、不改变用户正在填写的内容（导航会丢掉用户未保存的输入）。
3. **不要打开与任务无关的页面**；需要抓取多个页面时优先在**自己的临时页**里做（`const tab = await context.newPage()` … `await tab.close()`，官方 recipe 里就是这么保持用户原页面的）。
4. **任务完成后关掉自己开的页面**，顺序是：
   - 先把自己建的临时页逐个关掉（`page.close()` / `tab.close()`）；
   - 再 `tabbit-cli finish --task "任务名"` 释放所有权（**不要加 `--discard`**）。
   - ⚠️ 官方语义：不带参数的 `finish` 只是释放所有权，**剩下的标签页会保留**；而 `--discard` 会关闭**所有本任务标签页，包括从用户那里获取的标签页** —— 所以只有用户明确说“全关了”时才用 `--discard`。
5. **该留的页面要留**：登录页、用户要看的结果页、需要用户接管的页面（验证码/支付/提交）**不要关**，并在回复里明确告诉用户“这个页面我留着，你看完自己关”。
6. **中断了也别乱开新页**：任务没做完就断了，页面可能还开着；恢复时用 `tabbit-cli resume` / `tabs --task NAME` 找回本任务的那个组继续操作。
7. **关闭前确认**：关闭页面之前先确认它确实是本任务建的（`pages()` 里能列出、或 `tabs --task NAME` 里状态是 owned/claimed）；无法确认就不要关。

**一句话总结：自己的页面自己收，用户的页面一根手指都别碰。**

## 备选路线：Tabbit 的 bilibili playbook

如果不想用 API（例如不方便拿 cookie），Tabbit 自带的 bilibili playbook 也能操作浏览器页面：`vendor/tabbit/playbooks/bilibili/webmcp.js`

| 函数 | 行号 | 输入 | 说明 |
| --- | --- | --- | --- |
| `bilibili_get_video_context` | webmcp.js:8 | — | 读当前页标题/作者/时长/字幕/可用格式 |
| `bilibili_download_video` | webmcp.js:172 | — | 页面上触发下载 |
| `bilibili_export_subtitles` | webmcp.js:376 | `{language 必填, format: srt\|vtt\|json}` | 导出已加载字幕 |
| `bilibili_extract_comments` | webmcp.js:579 | `{limit 1-200, cursor, includeReplies}` | 读已挂载评论 |

限制（playbook 原文）：**不绕过登录、DRM 或地区限制**；评论单次最多 200 条；只读当前已渲染的评论，不滚动、不展开回复、不请求后续页；媒体保存需配合 `vendor/tabbit/playbooks/media-assets.js` 的 `saveMediaAssets(page, result.assets, {site:"bilibili", sourceOrigin})`，浏览器 fetch 传输上限 8 MiB（字幕 5 MiB）。

> 结论：**字幕/评论/下载优先用本技能的 `bili.mjs`（可控、可翻页、能拿 AI 字幕）**；Tabbit playbook 作为没有 API 通路时的兜底。
