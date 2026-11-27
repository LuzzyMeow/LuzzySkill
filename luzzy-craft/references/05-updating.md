# 05 · 更新机制

> 两套独立的更新源，不要混：
> **便携二进制**跟 GitHub Release；**源码仓**跟 git 历史。

## 一、上游在哪

| 工具 | 源码仓 | Release 页 |
|---|---|---|
| PhotoCraft | `storytold/photocraft` | `github.com/storytold/photocraft/releases` |
| PdfCraft | `storytold/pdfcraft` | 同上模式 |
| FilmCraft | `storytold/filmcraft` | 同上 |
| SoundCraft | `storytold/soundcraft` | 同上 |
| WordCraft | `storytold/wordcraft` | 同上 |
| GridCraft | `storytold/gridcraft` | 同上 |
| DeckCraft | `storytold/deckcraft` | 同上 |

发布物命名：`<tool>-<version>-windows-x64-portable.zip`，附 `SHA256SUMS.txt`。
另有共享仓库 `storytold/craft-contrib`（house rules、共享模块）与 `storytold/craft-common-actions`（CI）。

## 二、网络前提

本机到 GitHub 时常被重置（`Recv failure: Connection was reset`、`CONNECT tunnel failed`）。

- **API**（查最新版本）：`api.github.com` 一般可直连。
- **git**：直连 clone/fetch 常被重置 → 用 `https://gh-proxy.com/` 前缀，成功后把
  `origin` 改回真实地址（见 §4）。
- **下载 zip**：直连常失败 → 同样先走镜像；`curl -C -` 断点续传 + 重试能救回大文件。

镜像不是永久的，探测方式：`curl.exe -I https://gh-proxy.com/https://github.com/storytold/gridcraft`
返回 200 才算可用。

## 三、更新便携二进制

**没有一键脚本**：按下面 8 步做，每步核对。以 GridCraft 为例，其他工具把名字换掉即可。

```powershell
$R = 'D:\.Luzzy\Tool\.skills\luzzy-craft'
$tool = 'gridcraft'; $dir = 'GridCraft'

# 1) 现在是什么版本
& "$R\$dir\$tool-cli.exe" --version

# 2) 上游最新是什么
$rel = Invoke-RestMethod "https://api.github.com/repos/storytold/$tool/releases/latest"
$rel.tag_name
$rel.assets | Select-Object name, size, digest

# 3) 下载到 _update\cache（直连失败就加镜像前缀）
$asset = $rel.assets | Where-Object name -like '*-windows-x64-portable.zip'
$url = $asset.browser_download_url
curl.exe -L --fail -C - -o "$R\_update\cache\$($asset.name)" $url
#   失败时：curl.exe -L --fail -C - -o "$R\_update\cache\$($asset.name)" "https://gh-proxy.com/$url"

# 4) 双源校验（必须一致才继续）
(Get-FileHash "$R\_update\cache\$($asset.name)" -Algorithm SHA256).Hash.ToLower()
$asset.digest
Invoke-RestMethod "https://github.com/storytold/$tool/releases/download/$($rel.tag_name)/SHA256SUMS.txt"

# 5) 解压到暂存，确认核心可执行文件在
Expand-Archive "$R\_update\cache\$($asset.name)" "$R\_update\staging\$dir-new" -Force
Get-ChildItem "$R\_update\staging\$dir-new" -Recurse -Filter *.exe | Select-Object Name, Length

# 6) 旧版整目录移走（不要原地覆盖）
Move-Item "$R\$dir" "$R\_update\old\$dir-<旧版本>"

# 7) 装新的，并迁回便携标记与个人数据
Copy-Item "$R\_update\staging\$dir-new\*" "$R\$dir" -Recurse -Force
New-Item -ItemType File "$R\$dir\portable.txt" -Force
#    若旧目录有 *Data\ 或 data\，从 _update\old 复制回来

# 8) 冒烟：版本 + 签名 + MCP 握手
& "$R\$dir\$tool-cli.exe" --version
(Get-AuthenticodeSignature "$R\$dir\$dir.exe").Status      # 必须是 Valid
python "$R\_update\mcp_handshake.py" "$R\$dir\$tool-cli.exe" mcp
```

容易出事的三个点：

- **`--version` 通过不代表能用**：签名和握手都要过。
- **个人数据被换掉**：`*Data\`/`data\` 默认跟着旧目录进 `_update\old\`，第 7 步要主动搬回。
- **便携标记丢失**：SoundCraft 等官方 zip 不自带 `portable.txt`，漏了设置就写进 `%APPDATA%`。

怀疑文件损坏时可以重装当前版本：跳到第 3 步下载同版本，`_update\old\` 里另存一份目录名区分即可。

### 升级后必须做的事

| 事项 | 原因 |
|---|---|
| 重启 magpie / 客户端 | 子进程仍在内存里跑旧二进制；重启后或用时重新拉起才用新的 |
| 逐条跑 `--version` + 握手 | 确认版本号、签名、`toolCount` |
| 检查 `portable.txt` | 便携模式若丢失，设置会写进 `%APPDATA%` |
| 检查个人数据目录 | `*Data\`、`data\` 在整目录替换时会被一起换掉 → 升级前先备份 |

> **个人数据位置**：PhotoCraft/`PhotoCraftData\`、PdfCraft/`PdfCraftData\`、FilmCraft/`data\`、
> SoundCraft/`SoundCraftData\` 在程序旁（便携）；WordCraft/GridCraft/DeckCraft 在 `%APPDATA%\<工具名>`。

## 四、更新上游源码仓

```powershell
cd D:\.Luzzy\Tool\.skills\luzzy-craft\vendor\upstream

# 缺失就克隆（浅克隆，够看文档）
git clone --depth 1 https://gh-proxy.com/https://github.com/storytold/gridcraft.git
git -C gridcraft remote set-url origin https://github.com/storytold/gridcraft.git

# 已有就更新
cd gridcraft
git fetch --depth 1 origin
git log --oneline -5 origin/HEAD
git reset --hard origin/HEAD
git log -1 --format='%h %cs %s'

# 想要完整历史（会变大很多，一般不必）
git fetch --unshallow
```

**注意**：`reset --hard` 会丢弃本地改动。要保留改动就自己 `git stash` / 开分支，
或把定制写成独立文件放在 `vendor/` 之外。

## 五、回滚

```powershell
# 看旧版有哪些
Get-ChildItem _update\old | Select-Object Name

# 回滚某个工具（先把现状挪开，别直接覆盖）
Move-Item .\GridCraft ".\_update\old\GridCraft-current"
Move-Item ".\_update\old\GridCraft-0.17.0" .\GridCraft

# 冒烟
.\GridCraft\gridcraft-cli.exe --version
```

源码回滚：

```powershell
cd vendor\upstream\gridcraft
git log --oneline -10
git reset --hard <老commit>
```

## 六、版本核对表

实时值用一条命令取（逐条核对，别凭记忆）：

```powershell
foreach ($t in 'PhotoCraft','PdfCraft','FilmCraft','SoundCraft','WordCraft','GridCraft','DeckCraft') {
  '{0,-12} {1}' -f $t, (& ".\$t\$($t.ToLower())-cli.exe" --version 2>&1 | Select-Object -First 1)
}
```

当前基线（2026-11-15 迁移时）：

| 工具 | 二进制版本 | 源码 HEAD（浅克隆时） |
|---|---|---|
| PhotoCraft | 0.23.1 | 见 `vendor/upstream/photocraft` |
| PdfCraft | 0.21.1 | 同上 |
| FilmCraft | 0.20.1 | 同上 |
| SoundCraft | 0.20.1 | 同上 |
| WordCraft | 0.18.1 | 同上 |
| GridCraft | 0.19.1 | 同上 |
| DeckCraft | 0.18.1 | 同上 |

**二进制版本通常落后源码 HEAD**（源码含未发布提交），这是正常的，不要用源码 HEAD 判断该不该升级。

## 七、什么时候该升级

升级会带来风险（便携数据被替换、工具栏行为变化、命令 id 改名），所以：

- **必须有理由**：需要新功能、修了你踩到的 bug、或安全更新（发布说明里常写 RUSTSEC）。
- **先 DryRun**，看版本跨度；跨大版本时读发布说明的 breaking 部分。
- **备份个人数据**（`*Data\`、你的工程文件）。
- **升级后做握手 + 一次真实小任务**（例如 `gridcraft eval`、`wordcraft convert`）。
- 只在 `_update\old\` 有旧版时才算可回滚；清空旧版前确认新版本跑得通。

## 八、发布说明去哪看

```powershell
# 最近 5 个 release 的名字
curl.exe -s "https://api.github.com/repos/storytold/gridcraft/releases?per_page=5" |
  ConvertFrom-Json | Select-Object tag_name, published_at, name
```

`UPSTREAM-README.md`（原 `Tool\README.md`）里有 2026-10-21 至 2026-11-13 的历次升级记录，
每条都写了「本次主要变化」，是判断某个特性从哪版开始有的好材料。
