# 登录态（Cookie）获取与维护

## 为什么必须登录

B站 的字幕接口 `/x/player/wbi/v2` 在未登录时返回 `data.subtitle.subtitles=[]` 且 `data.need_login_subtitle=true`。**想要 AI 字幕就必须带有效的 SESSDATA**，这是硬门槛，没有绕过办法（也不应该绕过）。

## 首选：Tabbit 浏览器自动读取（推荐）

Tabbit 是本机安装的浏览器，它的 Playwright 接口能**直接读出 httpOnly 的 SESSDATA**，不用解密数据库、不用手动导出：

```powershell
node scripts/get-cookie.mjs --source tabbit        # 只读不打印明文
node scripts/get-cookie.mjs --source tabbit --save  # 顺便写入 scripts/bili_cookie.txt
```

成功输出示例（2026-10-16 实测）：

```json
{ "source": "tabbit", "uname": "沐梓溪Luzzy", "mid": "3690972504394108",
  "sessLen": 222, "expiry": "2027-04-14T10:46:18.000Z", "saved": null }
```

前提：用户已在 Tabbit 里登录 bilibili.com。若没装 Tabbit，**提示用户到 https://www.tabbit.ai/ 下载**（Windows/macOS 免费），或让用户手动把 SESSDATA 交给环境变量。

## 备选一：环境变量 / 本地文件

```powershell
$env:BILI_SESSDATA = "粘贴SESSDATA"
$env:BILI_DEDEUSERID = "粘贴DedeUserID"   # 可选
node scripts/bili.mjs info BV1MfYez2E2J
```

或把 `node scripts/get-cookie.mjs --save` 生成的 `scripts/bili_cookie.txt` 放在脚本同目录（内容形如 `SESSDATA=xxx; DedeUserID=yyy`）。**该文件只应留在本机，绝不要提交到 git 或写进任何共享目录。**

检查当前用的是哪一份：

```powershell
node scripts/bili.mjs cookie     # {"hasCookie":true,"sessLen":222,"dede":"...","source":"bili_cookie.txt"}
```

## 备选二：从本机 Chromium 系浏览器解密（Windows）

```powershell
node scripts/get-cookie.mjs --source chromium
```

原理（Windows DPAPI/AES-GCM 四步，脚本已实现）：

1. 找到浏览器配置目录 `<User Data>\<Profile>\Network\Cookies`（SQLite）与同级的 `Local State`；
2. `Local State` → `os_crypt.encrypted_key`（base64）→ 去掉前 5 字节 `DPAPI` 前缀 → `[System.Security.Cryptography.ProtectedData]::Unprotect(...,'CurrentUser')` 解出 32 字节 AES-256 key；
3. 复制 Cookies（避开浏览器独占锁）→ 读 `encrypted_value` BLOB：`v10`/`v11` 前缀 → nonce=bytes[3:15]、tag=末 16 字节、密文=中段，用 `aes-256-gcm` 解密；
4. **解密后明文前还有 32 字节域绑定前缀，必须切掉**（用 `latin1` 转字符串，用 utf8 会得到 \uFFFD 字符并让 fetch 报 `Cannot convert argument to a ByteString ... 65533`）。

本机实测（2026-10-16）：该回退**不可用** —— 其它 Chromium 系浏览器要么被占用（`EBUSY: resource busy or locked`，如 dsh-desktop、QQ、PICO Developer Center），要么 cookie 已过期（hanako 的 SESSDATA 到 2026-09-14）。因此本机应始终用 Tabbit 路线；此回退仅作跨机器兜底。

**先判断"到底有没有登录"再折腾解密**（2026-11-01 实测教训）：解出来的 cookie 若只有 `buvid3`/`buvid4`/`_uuid`/`b_nut` 这类 v20 匿名项、**没有 `SESSDATA`**，说明该浏览器从来没登录过 B站 —— 此时怎么解密都拿不到登录/会员档位（当时 Edge 的 18 条 bilibili cookie 全是匿名态，白折腾一圈）。最快的判断是直接看浏览器里 bilibili.com 右上角是否已登录。

补充：
- Cookies 库被运行中的浏览器独占（`The process cannot access the file ... being used by another process`）时，除退出浏览器外，还可用 WMI 建 **VSS 快照**再读（`Get-WmiObject Win32_ShadowCopy`），从 `\\?\GLOBALROOT\Device\HarddiskVolumeShadowCopyN\...` 取 `Cookies` + `Local State`；本机实测可行。
- 下载高清/会员档位时的 cookie 用法（`yt-dlp --cookies-from-browser`）见 `references/yt-dlp-download.md` §6。

## 有效期

SESSDATA 值内部带过期时间（URL 解码后形如 `xxxx,1791618866,xxxx`，第二段是秒级时间戳）。`get-cookie.mjs` 会把它解析成 `expiry` 并**跳过已过期的候选**。实测有效账号的 SESSDATA 有效期约 180 天。

## 安全须知

- 只需要 `SESSDATA`（只读），`bili_jct` 是写操作用的 —— **我们从不带它**。
- cookie 等同于登录凭据：不要外传、不要贴进回答、不要写进工作区文件或 git 仓库。
- `get-cookie.mjs` 默认**不打印明文**，只有显式加 `--show` 才打印。
- 不要用带 cookie 的会话配代理跳 IP，容易触发风控。
