---
name: luzzy-craft
description: |
  用 Craft 七件套（PhotoCraft / PdfCraft / FilmCraft / SoundCraft / WordCraft / GridCraft / DeckCraft）
  在本地真实地编辑图片、PDF、视频、音频、Word 文档、Excel 表格、PPT 演示。
  每款都同时提供 GUI、命令行 `*-cli.exe` 和 MCP 服务器，全部离线运行、读写原生格式
  （PSD / PDF / docx / xlsx / pptx / .pcraft / .scraft / .deckcraft / .fcproj）。
  也用于本工作区自身的维护：第一次接入 MCP 客户端、换机后重登记、把工具升级到上游新版本、
  把上游源码跟到最新、或排查「为什么 Agent 调不动这些工具」。
  当用户说「做个 Word/Excel/PPT/PDF」「改这张图/抠图/加图层」「剪这段视频/加字幕/导出」
  「降噪/混音/导出音频」「把文档转 PDF」「批量转换/OCR」「用 MCP 操作 Office 文件」
  「Craft / ArtCraft / PhotoCraft / PdfCraft / FilmCraft / SoundCraft / WordCraft / GridCraft / DeckCraft」
  「给 Craft 配 MCP」「升级/更新 Craft 工具」「Craft 工具放哪了」时必须使用。
  English triggers: craft apps, photocraft, pdfcraft, filmcraft, soundcraft, wordcraft, gridcraft, deckcraft,
  artcraft, edit PSD/png, edit pdf, merge/split pdf, ocr pdf, cut video, export h264/hevc, bounce audio,
  docx/xlsx/pptx automation, drive craft over MCP, headless document conversion, register craft MCP servers.
license: MIT (glue only); the seven Craft apps and their sources stay under MIT OR Apache-2.0, see NOTICE files
metadata:
  version: "1.2.0"
  created: "2026-11-15"
  updated: "2026-11-24"
  workspace_root: "D:\\.Luzzy\\Tool\\.skills\\luzzy-craft"
  app_versions: "PhotoCraft 0.23.1 · PdfCraft 0.21.1 · FilmCraft 0.20.1 · SoundCraft 0.20.1 · WordCraft 0.18.1 · GridCraft 0.19.1 · DeckCraft 0.18.1"
  upstream: "https://github.com/storytold"
---

# LUZZY · Craft 创作工具集

> 七款开源创作软件，装在一个可搬走的文件夹里。GUI 给人用，CLI 给脚本用，MCP 给 Agent 用。
> 全部离线、本地、读写原生格式，不碰云、不要账号。

## 0 · 先读这一段

**这个工作区就是全部**：`SKILL.md` + 7 个工具目录 + 7 个上游源码仓。
没有安装步骤、没有外部依赖、没有构建环节——**跑的是官方便携二进制，不是源码编译**（见 §8）。

维护动作（登记 MCP、升级工具、跟上游源码）**没有一键脚本**。它们是本技能教你怎么做的流程：
你自己读 §5、§6 的步骤，用 shell 一条条执行，边做边核对。

| 工具 | 干什么 | 原生格式 | CLI |
|---|---|---|---|
| **PhotoCraft** | 图片编辑（图层/蒙版/调整/画笔/文字/矢量） | `.pcraft`、PSD、PNG/JPG/TIFF/WebP/EXR | `PhotoCraft\photocraft-cli.exe` |
| **PdfCraft** | PDF 阅读/批注/页面组织/合并拆分/表单/OCR/签名 | PDF | `PdfCraft\pdfcraft-cli.exe` |
| **FilmCraft** | 视频剪辑（多轨时间线/调色/字幕/导出） | `.fcproj` | `FilmCraft\filmcraft-cli.exe` |
| **SoundCraft** | 音频工作站（录音/剪辑/混音/插件/bounce） | `.scraft` | `SoundCraft\soundcraft-cli.exe` |
| **WordCraft** | Word 文档（样式/修订/批注/邮件合并） | `.docx`（另有 odt/rtf/html/md/tex） | `WordCraft\wordcraft-cli.exe` |
| **GridCraft** | 电子表格（公式/条件格式/图表/透视） | `.xlsx`（另有 csv/tsv/json/html） | `GridCraft\gridcraft-cli.exe` |
| **DeckCraft** | 演示文稿（母版/版式/图表/转场） | `.pptx`、`.deckcraft` | `DeckCraft\deckcraft-cli.exe` |

找不到该读哪份细节？看 [`references/00-index.md`](references/00-index.md)。

## 1 · 三条通道，先选对

同一套能力有三种用法。**默认优先 MCP，需要确定的脚本化流程用 CLI，需要人看着改才开 GUI。**

| 通道 | 什么时候用 | 怎么起 |
|---|---|---|
| **MCP** | 你在 Agent 里干活，要读回状态、看图确认、多步迭代 | 已由 magpie 托管，直接调工具；或 `*-cli.exe mcp` |
| **CLI** | 一次性确定操作、批量转换、CI/脚本、不想开窗口 | `.\GridCraft\gridcraft-cli.exe <subcommand>` |
| **GUI** | 需要人手动微调、看实时效果、演示 | 双击 `.\WordCraft\WordCraft.exe` 等 |

**MCP 已就绪**：本机 magpie 网关已把 7 个服务指向本工作区，共 142 个工具。
换机/换客户端要走 §5 的登记流程。

## 2 · 三条铁律

1. **PhotoCraft 只能在沙箱里读写。** 路径必须落在 `ArtCraft-Workspace/`，且**必须用正斜杠** `/`，
   反斜杠会被拒（`alternate separators are not allowed`）。相对路径也解析到该目录。
   其余 6 款不传根目录即不受限。
2. **先确认文件格式，再动手。** 这 7 款写的是真文件：覆盖前先另存，改完**回读校验**
   （`get_text` / `inspect_document` / `cat` / `info` / `text`），别假设写成功了。
3. **别信旧路径。** 2026-11-15 起工具已从 `D:\.Luzzy\Tool\<工具>` 迁到本工作区。
   任何还写着旧路径的 MCP 登记都会失效，按 §5 重新登记。

## 3 · 最常用的命令

```powershell
cd D:\.Luzzy\Tool\.skills\luzzy-craft

# 版本与签名（7 个都跑一遍，确认这套东西是活的）
.\GridCraft\gridcraft-cli.exe --version
(Get-AuthenticodeSignature .\GridCraft\GridCraft.exe).Status

# 算什么公式（不必建文件）
.\GridCraft\gridcraft-cli.exe eval "=SUM(1,2,3)"

# 文档互转 + 导出 PDF
.\WordCraft\wordcraft-cli.exe convert 报告.docx 报告.pdf
.\WordCraft\wordcraft-cli.exe info 报告.docx
.\WordCraft\wordcraft-cli.exe text 报告.docx

# 表格：把 A1:D20 打成 CSV 看
.\GridCraft\gridcraft-cli.exe cat 表.xlsx --range A1:D20 --csv

# 演示：样例幻灯渲染成 PNG
.\DeckCraft\deckcraft-cli.exe render --sample --all --scale 1 out\

# PDF：合并 / 提取 / 抽文本 / 渲染某页
.\PdfCraft\pdfcraft-cli.exe combine a.pdf b.pdf --out all.pdf
.\PdfCraft\pdfcraft-cli.exe extract in.pdf --pages 1,3,5-8 --out sel.pdf
.\PdfCraft\pdfcraft-cli.exe text in.pdf
.\PdfCraft\pdfcraft-cli.exe render in.pdf --page 1 --dpi 150 --out p1.png

# 视频：媒体信息 / 导出
.\FilmCraft\filmcraft-cli.exe probe clip.mp4
.\FilmCraft\filmcraft-cli.exe export out.mp4 --format h264

# 音频：信息 / 转换 / 混音导出
.\SoundCraft\soundcraft-cli.exe info song.wav
.\SoundCraft\soundcraft-cli.exe convert in.wav out.wav

# 图片：格式转换 / 读结构
.\PhotoCraft\photocraft-cli.exe convert in.psd out.png
.\PhotoCraft\photocraft-cli.exe info in.psd

# 查某工具的命令表
.\WordCraft\wordcraft-cli.exe commands
.\GridCraft\gridcraft-cli.exe commands --search chart
.\FilmCraft\filmcraft-cli.exe describe <commandId>
```

**命令即 API**：除少数专用子命令，所有功能都是「命令 id + JSON 参数」，用 `run --cmd 'id={...}'` 串起来。
细节见 [`references/02-cli.md`](references/02-cli.md)。

## 4 · MCP 怎么用

### 4.1 启动命令

| 服务 | 启动 | 说明 |
|---|---|---|
| `photocraft` | `photocraft-cli.exe mcp --automation-read-root <ROOT>/ArtCraft-Workspace --automation-write-root <ROOT>/ArtCraft-Workspace` | 必须给根目录 |
| `pdfcraft` | `pdfcraft-cli.exe mcp --compact` | `--compact` 只暴露 17 个（含 `tool_search`/`tool_call`），可按需调用全部 208 个命令 |
| `filmcraft` | `filmcraft-cli.exe mcp` | 含 8 个 UI 自动化工具 |
| `soundcraft` | `soundcraft-cli.exe mcp` | |
| `wordcraft` | `wordcraft-cli.exe mcp` | 多文档：`list_documents` + `doc` 参数 |
| `gridcraft` | `gridcraft-cli.exe mcp` | 多窗口：`list_windows` + `window`/`doc` |
| `deckcraft` | `deckcraft-cli.exe mcp` | |

### 4.2 通用工具形状

| 类别 | 典型名字 | 用途 |
|---|---|---|
| 发现 | `list_commands` / `commands` / `tool_search` | 列命令与参数 |
| 执行 | `execute` / `run_command` / `command_run` / `execute_command` / `tool_call` | 跑一条命令 |
| 批量 | `batch` / `command_batch` | 顺序多条，遇错即停 |
| 回读 | `*_inspect` / `get_*` / `render_*` / `text_extract` | 结构 JSON、纯文本、渲染图 |

**验证闭环**：写 → `inspect` 回读 → 必要时 `render` 看图 → 才说完成。

### 4.3 目录约束与桥接

`--automation-read-root` / `--automation-write-root` 读写分开授权；只给读 = 无法落盘。
想让 Agent 操作**已经打开的窗口**就用桥接：`.\WordCraft\WordCraft.exe --control 7981` 再
`wordcraft-cli.exe mcp --connect 127.0.0.1:7981`（桥接与 root flags 互斥）。
细节见 [`references/03-mcp.md`](references/03-mcp.md)。

## 5 · 登记 MCP（你自己做，没有脚本）

本机用 **magpie** 做网关（`D:\magpie\magpie.exe`，配置在 `%USERPROFILE%\.config\magpie\library.json`）。
换机、换盘符、或客户端说"工具不存在"时按下表操作。**关键约束：`magpie library mcp set` 改不了
command/args，只能 `rm` + `add`；`add` 不带 `agents=` 会丢勾选，所以先读出原 agents 再写回。**

```powershell
$M = 'D:\magpie\magpie.exe'
$R = 'D:/.Luzzy/Tool/.skills/luzzy-craft'      # 正斜杠：magpie 原样存
$W = "$R/ArtCraft-Workspace"

# 1) 看现状：command 是不是还指向旧位置
& $M library mcp show photocraft                   # 逐条看，共 7 条

# 2) 先备份配置（写失败要能退回来）
Copy-Item "$env:USERPROFILE\.config\magpie\library.json" `
          "D:\.Luzzy\Tool\.skills\luzzy-craft\_update\magpie-backup\library.json.bak" -Force

# 3) 逐条重登记（把 agents= 换成 show 里读到的实际列表）
& $M library mcp rm photocraft
& $M library mcp add photocraft "$R/PhotoCraft/photocraft-cli.exe" mcp `
    --automation-read-root $W --automation-write-root $W `
    agents=codebuddy,codex,dsh,qoder-cn,workbuddy,zcode

& $M library mcp rm pdfcraft
& $M library mcp add pdfcraft "$R/PdfCraft/pdfcraft-cli.exe" mcp --compact agents=...

& $M library mcp rm filmcraft
& $M library mcp add filmcraft "$R/FilmCraft/filmcraft-cli.exe" mcp agents=...

& $M library mcp rm soundcraft
& $M library mcp add soundcraft "$R/SoundCraft/soundcraft-cli.exe" mcp agents=...

& $M library mcp rm wordcraft
& $M library mcp add wordcraft "$R/WordCraft/wordcraft-cli.exe" mcp agents=...

& $M library mcp rm gridcraft
& $M library mcp add gridcraft "$R/GridCraft/gridcraft-cli.exe" mcp agents=...

& $M library mcp rm deckcraft
& $M library mcp add deckcraft "$R/DeckCraft/deckcraft-cli.exe" mcp agents=...

# 4) 写进各 Agent，然后重启 magpie / 客户端
& $M library sync

# 5) 核对：7 条 command 都应指向本工作区
foreach ($n in 'photocraft','pdfcraft','filmcraft','soundcraft','wordcraft','gridcraft','deckcraft') {
  (& $M library mcp show $n | Out-String | ConvertFrom-Json).command
}
```

**没有 magpie 的机器**：直接在客户端里按 4.1 的启动命令填，二进制路径用本工作区的绝对路径。
各客户端片段见 [`references/03-mcp.md`](references/03-mcp.md#八客户端配置)。

**登记完必须验证**（不要靠"看起来对了"）：

```powershell
python _update\mcp_handshake.py ".\GridCraft\gridcraft-cli.exe" mcp
# {"server": {...}, "toolCount": 22, "tools": [...]}  ← 有 toolCount 就是通的
```

## 6 · 升级（你自己拉，没有脚本）

两种升级互相独立。**先判断该不该升，再动手；每步都核对，别整包盲替。**

| 对象 | 怎么升 | 代价 |
|---|---|---|
| **便携二进制**（7 个工具目录） | 从 GitHub Release 下 `windows-x64-portable.zip`，校验、备份、替换 | 会替换整个目录；个人数据需手工迁回 |
| **上游源码**（`vendor/upstream/*`） | `git fetch` + `git reset --hard origin/HEAD` | 丢弃本地改动；不影响正在跑的程序 |

### 6.1 升级二进制（完整流程）

```powershell
$R = 'D:\.Luzzy\Tool\.skills\luzzy-craft'
$tool = 'gridcraft'          # 仓库名；目录名是 GridCraft
$dir  = 'GridCraft'

# ① 现在是什么版本
& "$R\$dir\$tool-cli.exe" --version

# ② 上游最新是什么（直连不通就用 gh-proxy 前缀）
$rel = Invoke-RestMethod "https://api.github.com/repos/storytold/$tool/releases/latest"
$rel.tag_name; $rel.assets | Select-Object name, size, digest

# ③ 下载到缓存（直连被重置时换成 https://gh-proxy.com/ + 原地址）
$asset = $rel.assets | Where-Object name -like '*-windows-x64-portable.zip'
curl.exe -L --fail -C - -o "$R\_update\cache\$($asset.name)" $asset.browser_download_url

# ④ 双源校验：本地哈希 vs 发布摘要 + SHA256SUMS.txt
(Get-FileHash "$R\_update\cache\$($asset.name)" -Algorithm SHA256).Hash.ToLower()
$asset.digest
Invoke-RestMethod "https://github.com/storytold/$tool/releases/download/$($rel.tag_name)/SHA256SUMS.txt"

# ⑤ 解压到暂存，确认里面真有 cli.exe
Expand-Archive "$R\_update\cache\$($asset.name)" "$R\_update\staging\$dir-new" -Force
Get-ChildItem "$R\_update\staging\$dir-new" -Recurse -Filter *-cli.exe

# ⑥ 备份旧版（整目录移走，不要原地覆盖）
Move-Item "$R\$dir" "$R\_update\old\$dir-<旧版本>"

# ⑦ 换上新的；把便携标记与个人数据迁回来
Copy-Item "$R\_update\staging\$dir-new\*" "$R\$dir" -Recurse -Force
New-Item -ItemType File "$R\$dir\portable.txt" -Force    # 若原来是便携模式
#   *Data\ / data\ 里的设置按需从 _update\old 复制过来

# ⑧ 冒烟：版本 + 签名 + 一次真实调用
& "$R\$dir\$tool-cli.exe" --version
(Get-AuthenticodeSignature "$R\$dir\$dir.exe").Status     # 必须是 Valid
python "$R\_update\mcp_handshake.py" "$R\$dir\$tool-cli.exe" mcp

# ⑨ 重启 magpie / 客户端：旧子进程还在内存里跑旧二进制
```

### 6.2 更新上游源码

```powershell
cd D:\.Luzzy\Tool\.skills\luzzy-craft\vendor\upstream\gridcraft
git fetch --depth 1 origin
git log --oneline -5 origin/HEAD       # 先看改了什么
git reset --hard origin/HEAD           # 确认要跟再执行（会丢本地改动）
git log -1 --format='%h %cs %s'
```

首次缺仓时：

```powershell
git clone --depth 1 https://gh-proxy.com/https://github.com/storytold/gridcraft.git
git -C gridcraft remote set-url origin https://github.com/storytold/gridcraft.git
```

### 6.3 判断该不该升

- 有理由才升：需要新功能、修了你踩到的 bug、或安全修复（发布说明常写 RUSTSEC）。
- 先看版本跨度与发布说明的 breaking 部分；跨大版本风险高。
- `_update\old\` 里没有旧版时，你**没有**回滚余地——先备份再动手。
- 升级后至少跑一次真实小任务（`gridcraft eval`、`wordcraft convert`），别只看 `--version`。

回滚、日志位置、历史版本表见 [`references/05-updating.md`](references/05-updating.md)。

## 7 · 可搬运性

- 文档与命令示例只用相对路径；需要绝对路径时**运行时推导**（`$PWD`、`Resolve-Path`），不写死盘符。
- 换机后按 §5 重新登记 MCP，第一步永远是 `library mcp show` 看它指向哪。
- 源码仓自带 `.git` 和 `origin`，换机后直接 `git fetch` 可用。
- 大文件（exe / 模型 / 个人素材）不进仓库 git：用 release zip 或网盘分发，见
  [`references/07-distribution.md`](references/07-distribution.md)。

## 8 · 二进制 vs 源码：会不会影响使用

**不会。** 这套工作区实际运行的是**官方便携二进制**，`vendor/upstream/` 只是源码参考。

| 问题 | 答案 |
|---|---|
| 现在跑的是什么？ | `PhotoCraft\photocraft-cli.exe` 等官方 release 产物，字节未改 |
| 克隆仓库替代了二进制吗？ | 没有。两者并存，互不覆盖 |
| 需要用 cargo 编译吗？ | 不需要。本机未装 Rust 工具链（`cargo` 不存在），也不需要 |
| 源码更新了，程序会自动变新吗？ | 不会。要新功能得升二进制（§6.1） |
| 源码版本和二进制不一致有问题吗？ | 不影响运行。实测 7 个仓的 `Cargo.toml` 版本与二进制一致（DeckCraft 源码 0.19.0、二进制 0.18.1，属正常发布滞后） |
| 卸载/搬运会坏吗？ | 都是自包含目录，整目录搬走即可；MCP 只需重登记路径 |

源码的用途只有三个：查文档（`docs/mcp.md`、`docs/cli.md`）、查命令定义、将来真要自己改/编译时用。

## 9 · 硬规则

1. **不删 LICENSE / NOTICE / OFL**：分发时必须保留每个工具目录与源码仓里的许可文件。
2. **不改上游源码仓的文件**（包括把 `AGENTS.upstream.md` 改回 `AGENTS.md`）：它们是 `git fetch` 的目标。
   要做定制就开分支并记录。
3. **不写死盘符**：新文档、新命令一律相对路径 + 运行时解析。
4. **不绕过 MCP 目录约束**：被拒就是被拒，别用 `..`、符号链接或换工具绕。
5. **不宣称未验证的结果**：没跑握手、没回读文件，就标 `NOT_RUN`。
6. **大文件不进 git**：`*.exe`、`models/`、`*Data/`、`ArtCraft-Workspace/` 内容都被忽略。
7. **升级前先备份**：`_update\old\` 没有旧版就等于不能回滚。

## 10 · 索引

| 想知道 | 读 |
|---|---|
| 全库导航 / 按任务找文档 | [`references/00-index.md`](references/00-index.md) |
| 每款工具能做什么、不能做什么 | [`references/01-tools.md`](references/01-tools.md) |
| CLI 子命令、参数约定、脚本写法 | [`references/02-cli.md`](references/02-cli.md) |
| MCP 工具清单、目录约束、桥接、客户端配置 | [`references/03-mcp.md`](references/03-mcp.md) |
| 常见任务的端到端配方 | [`references/04-workflows.md`](references/04-workflows.md) |
| 升级流程、回滚、版本核对 | [`references/05-updating.md`](references/05-updating.md) |
| 报错与排障 | [`references/06-troubleshooting.md`](references/06-troubleshooting.md) |
| 打包分享、换机、新机器上手 | [`references/07-distribution.md`](references/07-distribution.md) |
| FilmCraft 视频剪辑技能包（本地转写/说话人分离/游戏实况粗剪） | [`FilmCraft/SKILL.md`](FilmCraft/SKILL.md) |

> FilmCraft 的本地转写/粗剪子技能是 Python 胶水，换机后需按 `FilmCraft/SKILL.md` §5 安装依赖；七款主程序本身仍免安装。

上游权威文档在源码仓里：`vendor/upstream/<tool>/docs/mcp.md`、`docs/cli.md`、
`docs/control-protocol.md`、`docs/architecture.md`。
