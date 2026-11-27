# ArtCraft 创作工具集（Windows 便携版）

> 本目录收录 **7 款开源创作软件** 的官方 Windows x64 便携版。全部来自 GitHub 组织
> [**storytold**](https://github.com/storytold)（ArtCraft 团队），100% 用 Rust 编写，
> 采用 **MIT OR Apache-2.0** 双开源许可，可免费使用、修改和分发。
>
> 文中 `<TOOL_ROOT>` 指本目录；路径变量与迁移方法见 [PATHS.md](PATHS.md)。
>
> 安装日期：2026-10-21　|　最近更新：2026-11-13（7 款全部升级到上游最新发布版）
> 　|　安装方式：官方 `*-windows-x64-portable.zip` 解压（免安装）
> 　|　占用空间：约 1.33 GB（另有 `_update\old\` 旧版备份约 1.3 GB）　|　全部 exe 均带有效的 Authenticode 数字签名（Learning Machines Inc）

```
<TOOL_ROOT>\
├── PhotoCraft\    图片编辑（Photoshop 替代）
├── PdfCraft\      PDF 阅读 / 编辑
├── FilmCraft\     视频剪辑（Premiere 替代）
├── SoundCraft\    音频录制 / 混音（Pro Tools 类 DAW）
├── WordCraft\     文字处理（Word 替代，.docx）
├── GridCraft\     电子表格（Excel 替代，.xlsx）
├── DeckCraft\     演示文稿（PowerPoint 替代，.pptx）
├── ArtCraft-Workspace\  PhotoCraft 的 MCP 文件工作区（仅 AI 调用 PhotoCraft 时使用）
├── _update\old\   2026-11-13 升级前的旧版本备份（PhotoCraft 0.21.0 等；确认新版无问题后可删除，见第七节）
├── .skills\       独立的技能库文件夹
└── README.md      本说明文件
```

---

## 一、工具一览

| 工具 | 版本 | 作用 | 程序文件 | 源码仓库 | 官网页面 |
| --- | --- | --- | --- | --- | --- |
| **PhotoCraft** | 0.23.1 | 图片编辑：图层、蒙版、调整图层、图层样式、文字、矢量、画笔，支持读写 PSD | `PhotoCraft\photocraft.exe` | [storytold/photocraft](https://github.com/storytold/photocraft) | [getartcraft.com/apps/photocraft](https://getartcraft.com/apps/photocraft) |
| **PdfCraft** | 0.21.1 | PDF 工作台：阅读、组织页面、合并/拆分、加密与签名、批注、OCR | `PdfCraft\pdfcraft.exe` | [storytold/pdfcraft](https://github.com/storytold/pdfcraft) | [getartcraft.com/apps/pdfcraft](https://getartcraft.com/apps/pdfcraft) |
| **FilmCraft** | 0.20.1 | 非线性视频剪辑：多轨时间线、调色、特效、字幕、音频、导出 | `FilmCraft\filmcraft.exe` | [storytold/filmcraft](https://github.com/storytold/filmcraft) | [getartcraft.com/apps/filmcraft](https://getartcraft.com/apps/filmcraft) |
| **SoundCraft** | 0.20.1 | 数字音频工作站（DAW）：多轨录音、剪辑、混音台、插件、MIDI、导出 | `SoundCraft\soundcraft.exe` | [storytold/soundcraft](https://github.com/storytold/soundcraft) | [getartcraft.com/apps/soundcraft](https://getartcraft.com/apps/soundcraft) |
| **WordCraft** | 0.18.1 | 文字处理：功能区界面、样式、表格、修订、引用、邮件合并，读写 .docx | `WordCraft\wordcraft.exe` | [storytold/wordcraft](https://github.com/storytold/wordcraft) | [getartcraft.com/apps/wordcraft](https://getartcraft.com/apps/wordcraft) |
| **GridCraft** | 0.19.1 | 电子表格：公式、函数、图表、条件格式、排序筛选，读写 .xlsx | `GridCraft\gridcraft.exe` | [storytold/gridcraft](https://github.com/storytold/gridcraft) | [getartcraft.com/apps/gridcraft](https://getartcraft.com/apps/gridcraft) |
| **DeckCraft** | 0.18.1 | 演示文稿：主题、版式、形状、图片、表格、图表、转场、动画，读写 .pptx | `DeckCraft\deckcraft.exe` | [storytold/deckcraft](https://github.com/storytold/deckcraft) | [getartcraft.com/apps/deckcraft](https://getartcraft.com/apps/deckcraft) |

每个工具目录内还附带：
- `<工具名>-cli.exe` —— 同功能的命令行版本（可脚本化、可被 AI/自动化调用）；
- `README.md` —— 原仓库的官方说明；
- `LICENSE-APACHE` / `LICENSE-MIT` —— 开源许可证原文；
- 若干 `OFL-*.txt` —— 内置字体的 SIL Open Font License；
- `models\`（仅 PdfCraft）—— OCR 离线模型。

---

## 二、各工具简介

### 1. PhotoCraft 0.23.1 —— 图片编辑
Adobe Photoshop 的开源、净室重实现，纯 Rust 原生程序。支持图层、图层蒙版、调整图层、
图层样式、文字排版、矢量形状、画笔与笔刷预设、裁剪/变换、滤镜，以及**原生读写 PSD 文件**。
离线运行，无需账号，无遥测。

### 2. PdfCraft 0.21.1 —— PDF 工作台
现代 PDF 阅读器 + 编辑器。可阅读并批注（含会话式评论）、页面组织（旋转/删除/重排）、
合并与拆分、加密解密、数字签名、表单填写、导出图片，并内置 OCR 模型（`models\` 目录）。
同样离线、无账号、无遥测。

### 3. FilmCraft 0.20.1 —— 视频剪辑
专业级非线性视频编辑器：素材箱、多轨时间线、剪辑/波纹/滚动编辑、转场、关键帧、
调色（色轮、曲线、LUT）、字幕与标题、音频波形与响度表、渲染导出。
支持常见视频/音频格式。

### 4. SoundCraft 0.20.1 —— 数字音频工作站
面向录音棚流程的 DAW：多轨录音与编辑、完整混音台（推子、声像、发送、编组）、
插件（EQ、动态、混响、延迟、调制、音高等）、MIDI 编辑、自动化、离线导出（bounce）。
所有操作都可从命令行或 AI Agent 调用。

### 5. WordCraft 0.18.1 —— 文字处理
现代文字处理器：功能区界面、样式库、页面布局、表格、图片、页眉页脚、脚注尾注、
目录、修订（Track Changes）、批注、邮件合并。**原生读写 .docx**，另支持 TXT / Markdown /
HTML / RTF / ODT / PDF 导入导出。

### 6. GridCraft 0.19.1 —— 电子表格
高性能电子表格：完整公式引擎与函数库、单元格格式、条件格式、排序筛选、
数据透视、冻结窗格、图表、迷你图，**原生读写 .xlsx**。

### 7. DeckCraft 0.18.1 —— 演示文稿
演示文稿设计工具：主题与母版、版式、文本框、形状、图片、表格、图表、转场动画、
全屏放映，**原生读写 .pptx**。

> 以上软件都带有 `*-cli.exe` 命令行版本和“命令即 API”的设计，可被脚本或 AI Agent
> 驱动；**7 款全部提供 `mcp` 子命令**，并已注册进 DeepSeek Harness（见第六节）。例如：

```powershell
# WordCraft：docx 转 pdf
.\WordCraft\wordcraft-cli.exe convert 报告.docx 报告.pdf

# GridCraft：直接算公式
.\GridCraft\gridcraft-cli.exe eval "=SUM(1,2,3)"

# DeckCraft：把示例幻灯片批量渲染成图片
.\DeckCraft\deckcraft-cli.exe render --sample --all --scale 1 out\

# SoundCraft：无界面执行命令并导出音频
.\SoundCraft\soundcraft-cli.exe run --demo --cmd "mix.volume={\"track\":\"Kick\",\"db\":-6}" --bounce out.wav

# 各 CLI 的完整参数
.\PhotoCraft\photocraft-cli.exe --help
```

---

## 三、如何使用

1. **图形界面**：进入对应目录，双击 `<工具名>.exe` 即可启动。首次启动可能稍慢（字体/缓存初始化）。
2. **创建快捷方式**：右键 exe →「发送到」→「桌面快捷方式」；或右键 →「固定到任务栏」。
   本安装为解压版，**没有**开始菜单项，也**不写注册表**。
3. **文件关联**：本版本未注册文件关联（.docx/.xlsx/.pptx/.pdf/图片等仍由系统默认程序打开）。
4. **命令行版**：`<工具名>-cli.exe`，常用于批处理、自动化或 AI Agent 调用，`--help` 查看用法。
5. **中文界面**？各软件跟随系统语言/可在设置中切换，具体以软件内「Settings / Preferences」为准。

### 数据存放位置（便携模式）

| 工具 | 数据存放位置 | 说明 |
| --- | --- | --- |
| PhotoCraft | `PhotoCraft\PhotoCraftData\` | 便携模式已开启，设置、笔刷预设、崩溃恢复都在程序旁 |
| PdfCraft | `PdfCraft\PdfCraftData\` | 便携模式已开启，设置、日志、自动保存、数字 ID 都在程序旁 |
| FilmCraft | `FilmCraft\data\` | 便携模式已开启，自动保存、日志等数据在程序旁 |
| SoundCraft | `SoundCraft\SoundCraftData\` | 已放置 portable.txt 标记，设置为便携；删除该标记则改用 `%APPDATA%\SoundCraft` |
| WordCraft / GridCraft / DeckCraft | `%APPDATA%\<工具名>` | 本安装**未放置** portable.txt，设置与日志写入用户配置目录（见下方说明） |

> 便携模式的含义：整个工具文件夹可以直接复制 / 移动到 U 盘或其它电脑，设置随文件夹走，
> 不在 `%APPDATA%` 留下痕迹。删除对应目录里的 `portable.txt` 即可恢复为普通安装行为。
>
> **2026-11-08 起的变化**：WordCraft / GridCraft / DeckCraft 的二进制里已内置 `portable.txt`
> 判定（与其余四款同一套 craft-config 逻辑），也就是说这三款现在**也支持**在程序旁放一个
> `portable.txt` 切到便携模式。本次安装没有放置该标记——因为一旦切换，数据目录会从
> `%APPDATA%` 改到程序旁，已有的个人设置不会自动搬过去。需要便携时手动放一个空
> `portable.txt` 即可（首次切换建议先把 `%APPDATA%\<工具名>` 里的设置复制到
> `<TOOL_ROOT>\<工具名>\data\`）。

### 卸载

本安装为绿色便携版，**直接删除对应的工具文件夹**即可完全卸载：
PhotoCraft / PdfCraft / FilmCraft 若已开启便携模式，删除后 `%APPDATA%` 中不残留设置；
WordCraft / GridCraft / DeckCraft 若要彻底清理，可另行删除 `%APPDATA%\WordCraft`、
`%APPDATA%\GridCraft`、`%APPDATA%\DeckCraft` 三个设置文件夹。

---

## 四、安装来源与校验（可追溯）

| 工具 | 发布版本 | 官方下载（GitHub Release） |
| --- | --- | --- |
| PhotoCraft | v0.23.1 | <https://github.com/storytold/photocraft/releases/tag/v0.23.1> |
| PdfCraft | v0.21.1 | <https://github.com/storytold/pdfcraft/releases/tag/v0.21.1> |
| FilmCraft | v0.20.1 | <https://github.com/storytold/filmcraft/releases/tag/v0.20.1> |
| SoundCraft | v0.20.1 | <https://github.com/storytold/soundcraft/releases/tag/v0.20.1> |
| WordCraft | v0.18.1 | <https://github.com/storytold/wordcraft/releases/tag/v0.18.1> |
| GridCraft | v0.19.1 | <https://github.com/storytold/gridcraft/releases/tag/v0.19.1> |
| DeckCraft | v0.18.1 | <https://github.com/storytold/deckcraft/releases/tag/v0.18.1> |

- 下载文件均为 `<工具名>-<版本>-windows-x64-portable.zip`，下载后逐一计算 SHA-256，与
  GitHub Release 公布的 asset 摘要（digest）以及发布页附带的 `SHA256SUMS.txt` **双向核对**，
  完全一致后才解压安装。
- 安装前核对过每个 exe 的 Authenticode 签名：**状态有效（Valid）**，签发者
  `CN=Learning Machines Inc, O=Learning Machines Inc`（与 GitHub 发布者一致）。
- 安装后用 `<工具名>.exe --version` 做了启动冒烟测试，7 个程序均正常输出对应版本号并退出；
  7 个 MCP 服务器也已全部切换到新版本并逐一实调通过。

便携版 zip 的 SHA-256（供日后重新下载核对，2026-11-13 更新版）：

| 文件 | SHA-256 |
| --- | --- |
| photocraft-0.23.1-windows-x64-portable.zip | `6317e764ecfa804227c38079311bea489283ab383ef040c81ef2fd6d86bd60b1` |
| pdfcraft-0.21.1-windows-x64-portable.zip | `dcbcc2ddc019d85cca90a8242d5e4dc380f1ff6bfb6b951a89152d1dbae14cb4` |
| filmcraft-0.20.1-windows-x64-portable.zip | `bfb00e2089df5f13e6f76aab117a4572a8d005d009c5818989688b140a502710` |
| soundcraft-0.20.1-windows-x64-portable.zip | `9769223e26f727866b249fc5176caa8b3791a98c7d89e901b78f5f48aff03b82` |
| wordcraft-0.18.1-windows-x64-portable.zip | `257f670514057cb14967b88c85ac82d165da43ee7671e185acead61420af0389` |
| gridcraft-0.19.1-windows-x64-portable.zip | `0b4bf8535f4904fac654326a360ff6d74ea6f4d184a8257c106388fafe74c9ac` |
| deckcraft-0.18.1-windows-x64-portable.zip | `6df6f60b2182065c427fe4c3fe1b5d74b92706b238c6f35f3f91e5f359042e99` |

---

## 五、注意事项

1. **软件成熟度**：这 7 款都是较新的开源项目（部分处于 early alpha / pre-alpha 阶段，
   官方 README 自己也这么标注）。功能已可日常使用，但**建议重要作品/工程随时另存备份**，
   不要把它们当作唯一副本。
2. **运行库**：它们是 Rust 程序，依赖 Windows 自带的 UCRT；万一提示缺少 `VCRUNTIME140.dll`，
   安装微软「Visual C++ 2015–2022 x64 运行库」即可（Win10/11 通常已自带）。
3. **显卡/性能**：界面基于 egui，GPU 加速为主，一般集成显卡即可；视频/音频处理性能取决于 CPU。
4. **中文显示**：内置了思源/Noto 等 OFL 字体的许可信息；若界面或文档出现方块字，
   可在软件设置中切换字体为系统字体（微软雅黑等）。
5. **本 README 中的 `.skills` 文件夹**：是另一套与本工具集无关的技能库内容，
   本次安装没有改动它。
6. **更新软件**：重新到上述 GitHub Releases 下载新版便携 zip，解压覆盖对应目录即可
   （覆盖前建议备份 `*Data` 文件夹中的个人设置；DSH 会自动用新二进制重启对应的 MCP 服务，
   无需改配置；WorkBuddy 侧重启客户端即可）。本次更新的具体做法与结果见第七节。
7. **启动时的更新提示**：2026-10-29 这批新版起，各程序都新增了「启动检查更新」弹窗，并带
   直接自更新能力。本目录是**解压式便携安装**，建议在该弹窗上选择「稍后/跳过」；升级仍按
   第 6 条手动整包替换，以免自更新把文件装到别处、破坏便携目录结构。
8. **命令行 `--version`**：本轮 7 款均为「打印版本号后立即退出」，0.14.0 时代 FilmCraft
   会接着启动图形界面的行为已修正；在脚本里调用仍建议加超时兜底。
9. **首次启动可能弹出「更新检查」**：新版二进制会主动连 GitHub 查版本，若网络被墙会静默失败，
   不影响使用；在意的话可在各程序设置里关掉启动检查。

---

## 六、AI 客户端集成（MCP：DSH + WorkBuddy）

这 7 款软件不只是给人点鼠标用的：每款都自带 `*-cli.exe`，其中 **`mcp` 子命令**会把软件
包装成一个 MCP（Model Context Protocol）服务器，任何支持 MCP 的 AI 客户端都能直接调用它们
完成真实操作（新建文档、写公式、剪辑、导出……）。

本机当前由 **magpie 网关**（`D:\magpie\magpie.exe`）托管这 7 个 MCP 服务器：客户端通过
magpie 的 `find_tools` / `call_tool` 访问，magpie 在需要时拉起对应的 `*-cli.exe mcp` 子进程。
2026-11-13 实测：杀掉子进程后并未立即重启，下一次工具调用时才以新二进制重新拉起（新进程
创建时间晚于升级完成时间）。也可以在任何标准 MCP 客户端里直接按下面的启动命令配置（stdio）。

| 托管方 | 方式 | 生效时机 |
| --- | --- | --- |
| **magpie 网关**（当前） | 由 `D:\magpie\magpie.exe` 按需拉起子进程 | 子进程退出后，下一次 `call_tool` 自动用磁盘上的新二进制重启 |
| 任意标准 MCP 客户端（自行配置） | 直接填 `<工具>-cli.exe mcp [...]` | 客户端重启或重连后 |

> 历史说明：2026-11-08 曾在 DSH 的 `<TOOL_ROOT>\dsh-mcp-tools\cordis.patch.yml` 与
> WorkBuddy 的 `<USERPROFILE>\.workbuddy\mcp.json` 注册过这 7 个服务器；2026-11-13 检查时
> `dsh-mcp-tools` 目录已不存在、WorkBuddy 配置中也已无 craft 条目，如需恢复可按 6.1 的命令重加。

### 6.1 注册信息

- **当前托管**：magpie 网关；7 个 `*-cli.exe mcp` 子进程的父进程均为 `magpie.exe`。
- 注册的 7 个服务器（MCP 传输方式均为 stdio，参数与旧配置一致）：

| 服务 id（两端同名） | 启动命令 | 暴露工具数 | 主要能力 |
| --- | --- | --- | --- |
| `mcp-photocraft` | `photocraft-cli.exe mcp --automation-read-root <TOOL_ROOT>/ArtCraft-Workspace --automation-write-root <TOOL_ROOT>/ArtCraft-Workspace` | 26 | 打开/保存图片、图层、蒙版、选区、滤镜、导出、智能对象替换 |
| `mcp-pdfcraft` | `pdfcraft-cli.exe mcp --compact` | 17（15 核心 + 2 元工具） | 打开/拆分/合并 PDF、文本提取、页面渲染、表单、批注 |
| `mcp-filmcraft` | `filmcraft-cli.exe mcp` | 17 | 建工程、导入素材、时间线编辑、渲染导出；**新增 UI 自动化**：`ui_screenshot` / `ui_click` / `ui_type` / `ui_drag` / `ui_key` / `ui_inspect` / `ui_elements` / `ui_control`，可对运行中的界面截图与操作 |
| `mcp-soundcraft` | `soundcraft-cli.exe mcp` | 17 | 建工程、导入音频、混音、自动化、导出 |
| `mcp-wordcraft` | `wordcraft-cli.exe mcp` | 18 | 新建/编辑/排版 Word 文档，导出 docx / pdf；**多文档**：`list_documents` 列文档、其余命令可用 `doc` 指定文档 id；新增 `ui_inspect` 界面检查工具 |
| `mcp-gridcraft` | `gridcraft-cli.exe mcp` | 22 | 读写 xlsx、写公式、格式化、图表、排序筛选；**多窗口**：`list_windows` 列窗口、命令可用 `window`/`doc` 指定 |
| `mcp-deckcraft` | `deckcraft-cli.exe mcp` | 25 | 新建幻灯片、版式、图表、导出 pptx / png |

合计 **142 个 MCP 工具**，比上一轮多 1 个：WordCraft 新增 `ui_inspect`。FilmCraft 仍是
「9 个工程/渲染工具 + 8 个 UI 自动化工具」，可在 headless 引擎之外直接对运行中的界面截图、
点击、输入。其中 PdfCraft 全量是 208 个工具，一次全注册会占用 AI 大量上下文，因此用
`--compact` 只暴露 17 个工具（15 个核心操作，另加 `tool_search` / `tool_call` 两个元工具），
可以按需检索并调用全部 208 个命令——功能没有删减。想要全量就直接删掉 `--compact`。

### 6.2 PhotoCraft 的文件工作区（唯一需要留意的限制）

PhotoCraft 的 headless MCP **必须显式授权一个「自动化根目录」**，否则所有打开/保存都会报
`automation filesystem access is not granted: write authority is absent`。因此给它单独挂了：

```
<TOOL_ROOT>\ArtCraft-Workspace\
```

作为唯一读/写根。AI 通过 MCP 让 PhotoCraft 处理文件时：

- 文件路径必须落在该目录内，写成 `<TOOL_ROOT>/ArtCraft-Workspace/xxx.png` 或直接写相对路径
  `xxx.png`（相对路径也解析到这个目录下）；
- **路径必须用正斜杠 `/`**，写成反斜杠会被拒绝
  （`alternate separators are not allowed`）；
- 若原始文件在别处，先复制进该目录，处理完再复制回去即可。

其余 6 款（PdfCraft / FilmCraft / SoundCraft / WordCraft / GridCraft / DeckCraft）实测
**不传根目录即不受限**，可直接用任意绝对路径读写。

### 6.3 已做过的端到端验证（2026-10-21 起，每轮升级后重跑）

通过 DSH 直接调用这 7 个 MCP 服务，全部成功：

| 工具 | 验证内容 | 结果 |
| --- | --- | --- |
| WordCraft | 新建文档 → 输入中文 → 导出 | `.docx` 6594 B + `.pdf` 21178 B |
| PdfCraft | 打开上一步的 PDF → 提取第 1 页文本 | 正确取回中文「ArtCraft MCP 测试：WordCraft 已可通过 DSH 驱动。」 |
| GridCraft | 新建表 → A4 写 `=SUM(A2:A3)` → 回读 | 1、2 → 3，保存 `.xlsx` 4083 B |
| DeckCraft | 新建演示 → 加内容页 → 保存 | `.pptx` 22666 B |
| SoundCraft | 新建工程 → 保存 | `.scraft` 2388 B |
| FilmCraft | 新建项目 → 检查工程信息 | 项目「MCP Test」创建成功 |
| PhotoCraft | 在工作区内新建 1920×1080 图 → 存为 PNG → 重新打开 | `dsh-test-abs.png` / `dsh-test-rel.png` 均成功 |

2026-10-22 升级到新版本后，7 个 MCP 服务已随新二进制自动重启，并再次逐一实调通过
（WordCraft `list_commands`、GridCraft `inspect_workbook`、PhotoCraft 建图/存图/关档、
PdfCraft `doc_inspect`、FilmCraft `project_inspect`、SoundCraft `inspect_session`、
DeckCraft `list_commands`），注册的工具数仍为 **138** 个。

2026-10-26 再次升级后同样自动重启并逐一实调通过：WordCraft `list_commands`、GridCraft
`inspect_workbook`、PhotoCraft `session_list`、PdfCraft `doc_inspect`、FilmCraft
`project_inspect`、SoundCraft `inspect_session`、DeckCraft `new_presentation` /
`inspect_document`（读到 11 个内置版式、主题 DeckCraft）。工具数由 138 增至 **139**
（PhotoCraft 0.16.0 新增 MCP 工具 `doc_replace_smart_object`，即「替换智能对象内容」）。

2026-10-29 第三次升级后同样自动重启并逐一实调通过：PhotoCraft `session_list`（返回里已带
新的 `historyOptions` 字段）并做了建图 → 存 PNG（1,970 B）→ 关档冒烟；PdfCraft
`doc_inspect`、FilmCraft `project_inspect`、SoundCraft `inspect_session`；
WordCraft 新的 `list_documents` 返回 `Document1`（id=1）；GridCraft 新的 `list_windows`
返回 `Book1`（window=1）；DeckCraft `list_commands`。工具数由 139 增至 **141**。

2026-11-08 第四次升级（本轮）后，改为**不依赖客户端**的 stdio JSON-RPC 直连验证：对 7 个
`*-cli.exe mcp` 逐一发 `initialize` + `tools/list` 握手，再在同一会话内串多步真实操作，
全部成功：

| 工具 | 本轮实调内容 | 结果 |
| --- | --- | --- |
| PhotoCraft | `session_list` → `doc_new` 1920×1080 → `doc_save` PNG → `doc_close` | `ArtCraft-Workspace\wb-verify-0.21.png` 9,012 B |
| PdfCraft | `doc_open` 打开 WordCraft 导出的 PDF → `text_extract` | 文档识别为 1 页、editable；文本层后来用 CLI 复核为中文原文 |
| FilmCraft | `project_inspect` | 返回 `Untitled`、revision 1、空素材树 |
| SoundCraft | `new_session`（48 kHz）→ `save_session` | `.scraft` 2,500 B |
| WordCraft | `new_document` → `type_text` 中文 → `get_text` → 存 docx + PDF | `.docx` 6,655 B、`.pdf` 23,714 B；两条路径回读中文均无损 |
| GridCraft | `new_workbook` → A1=1、A2=2 → A4 `=SUM(A1:A2)` → `get_cell` → 存 xlsx | A4 计算得 3，`.xlsx` 4,072 B |
| DeckCraft | `new_presentation` → `add_slide` → `inspect_document` → 存 pptx | 读到 11 个内置版式，`.pptx` 22,574 B |

> 验证脚本留在 `<TOOL_ROOT>\_update\`（`mcp_handshake.py` 握手、`mcp_call.py` 单步/多步调用，
> 2026-11-13 另加 `mcp_schema.py` 查参数 schema），下轮升级可直接复用：
> `python _update\mcp_handshake.py <exe> mcp [...]`。

2026-11-13 第五次升级后，同样用 stdio JSON-RPC 直连新二进制完成握手与真实操作，7 个服务
全部通过（合计 142 个工具）：

| 工具 | 本轮实调内容 | 结果 |
| --- | --- | --- |
| PhotoCraft | `session_list` → `doc_new` 1920×1080 → `doc_save` PNG → `doc_close` | `ArtCraft-Workspace\update-verify-0.23.1.png` 9,012 B |
| PdfCraft | `doc_open` 打开 WordCraft 导出的 PDF → `text_extract` → `doc_close` | 识别 1 页、editable，取回完整中文原文，正常关闭 |
| FilmCraft | `project_inspect` | 返回 `Untitled`、revision 1、空素材树 |
| SoundCraft | `new_session`（48 kHz）→ `save_session` | `.scraft` 2,506 B |
| WordCraft | `new_document` → `type_text` 中文 → `get_text` → 存 docx + PDF | `.docx` 6,646 B、`.pdf` 21,667 B；回读中文无损 |
| GridCraft | `new_workbook` → A1=1、A2=2 → A4 `=SUM(A1:A2)` → `get_cell` → 存 xlsx | A4 计算得 3，`.xlsx` 4,072 B |
| DeckCraft | `new_presentation` → `add_slide` → `inspect_document` → 存 pptx | 读到 11 个内置版式，`.pptx` 22,636 B |

### 6.4 自己启用 / 排查

- **启用别的 MCP 客户端**：按上面表格里的「启动命令」配置即可（stdio 传输）。
  例如在任意 MCP 客户端里填 `<TOOL_ROOT>\WordCraft\wordcraft-cli.exe` + 参数 `mcp`。
- **临时停用某个工具**：在对应客户端（magpie 的服务器列表，或自行配置的 DSH / WorkBuddy 等）
  删掉该条目后重启 / 重连即可。
- **启动失败想看原因**：把客户端条目里的启动错误显示打开（DSH 为 `failOnStartupError: true`），
  或查看各自日志（DSH：`<USERPROFILE>\.dsh\logs\`；magpie：`<LOCALAPPDATA>\magpie\logs\app.log`；
  WorkBuddy 在连接器面板里看每个服务器的状态与报错）。
- **想让 AI 操作正在运行的图形界面**（而不是 headless 引擎）：先给 GUI 加控制端口
  （如 `gridcraft.exe --control 7979`、`deckcraft.exe --control 7990`、`SoundCraft.exe --control 0`），
  再让 CLI 用 `mcp --connect <host:port>` 连上去。

---

## 七、更新记录

### 2026-11-13：全部 7 款升级到上游最新版

距上次 5 天，7 个仓库又各发了 2–3 个版本（最新均为 11-12 发布）。本轮已全部下载、
双源校验并整目录替换，同步迁移个人数据。

| 工具 | 版本变化 | 本次主要变化（摘自官方发布说明） |
| --- | --- | --- |
| PhotoCraft | 0.21.0 → **0.23.1**（跨 3 版） | 钢笔「Make Shape」转形状图层、形状工具新增 Path 模式、图层面板按组过滤、裁剪上下文任务栏；磁性套索 Caps Lock 切换宽度光标、魔棒橡皮擦按颜色扩散测容差、吸管右键菜单（采样大小/复制颜色 HTML/Hex）、透视裁剪 Shift/Alt 约束、可编辑 Photoshop 圆柱 Warp、智能对象平均色；新增泰语、希伯来语、乌尔都语、泰米尔语、阿塞拜疆语、罗马尼亚语、韩语界面；0.23.1 集中修复放置图像缩放上限、日志控制字符转义、文字光栅化预算、渐变/效果图预算、CLUT 预算、RAW 滤镜参数范围、Cryptomatte 层去重等安全与内存问题 |
| PdfCraft | 0.19.0 → **0.21.1**（跨 3 版） | 复制保留 HTML 格式、添加文本支持灰度与 CMYK、`doc_info` 列出不可读对象、`doc_batch` 干跑预览、签名外观显示真实验证状态、PDF→Word 保留表格线；渲染器修复 Indexed 图查找表、退化子路径、全零 dash、负线宽、零面积填充/裁剪、标准 14 字体 Euro 宽度；图层按 /Order 打开、相对链接按 base URI 解析、无障碍自动把图形/图片标为 artifact；0.21.1 对签名、优化、预检、涂黑、批注、XFA、表单、JS 做大范围边界与工作量加固 |
| FilmCraft | 0.18.0 → **0.20.1**（跨 3 版） | OGG 打开快 3–5 倍、FLAC 编码约 1.6 倍、MPA Layer I/II 解码约 2.5 倍且输出字节一致；GPU 启动失败自动回退并把错误列出、独显无法绘窗时退回核显；官方包内置自然语音旁白；同步锁定片段挡住 Ripple Delete 时置灰；OpenEXR ZIP/ZIPS 跨帧复用 deflate 表；截图/会话日志/配音默认写入私有临时目录；混音图异常延迟与 remix 计划、随机访问 sample 搜索、项目驱动缓冲区均加上限 |
| SoundCraft | 0.18.0 → **0.20.1**（跨 3 版） | 音量自动化改为逐采样读取（不再每块一次）、补偿托管乐器延迟、CLAP 宿主 reset 保留 note-off、Consolidate 对片段与有界尾部运行效果；导入拒绝超过 128 倍的采样率转换、修剪跳过锁定片段、替换硬链接导出目标、拒绝不支持的 stem bounce 格式；UI 修复方向键居中、Sub 计数器格式菜单、双击轨道颜色条开调色板、按住缩放键持续缩放；音频格式改由 craft-audio 提供 |
| WordCraft | 0.16.0 → **0.18.1**（跨 3 版） | ODT 兼容性大批修复（表格/行背景、文档语言、帧锚定页、图片尺寸、自定义大纲样式名、字号覆盖所有脚本、列比例、关闭样式继承、水印与奇偶页保存）；加密 .docx 可重新打开；CLI `--strict` 拒绝缺字形/图片；粘贴合成 CSS alpha、RTF 样式名支持 Unicode 转义；Save As 用首句建议文件名；MCP 新增 `ui_inspect`（工具数 17 → 18） |
| GridCraft | 0.17.0 → **0.19.1**（跨 3 版） | 公式引擎性能：MEDIAN/PERCENTILE/QUARTILE/LARGE/SMALL 改为选择算法、依赖图重建、结构编辑只重算变更公式、SUM/COUNT/AVERAGE 大区域复用常量结果；阿拉伯语完整支持（按字母排序、AutoFit 字宽、B1/B2 回历、字体回退、bidi 与阅读方向）；XLSX/XLS 旧公式按 Excel 隐式 `@` 计算；CJK 回退基线对齐；新增 20 个地区格式；PDF 导出与 Go To 的名称/合并区域索引修复 |
| DeckCraft | 0.16.0 → **0.18.1**（跨 3 版） | PPTX 保真：保留 3-D 场景与挤出 XML、多项式趋势线拟合与 x 尺度无关、小数后不大写；打开时索引字体族与内嵌字体（不再反复扫描）；Ink 笔画就地延伸并限制采样、形状编辑单次完成、Undo 内存预算计入备注/批注/标签；H.264 解码工作量与 MP4 样本表校验、Metafile 裁剪上限、日志控制字符转义；`shape.adjust`/`quickStyle` 拒绝非法索引、段落对齐名修复、功能区下拉无障碍命名 |

- **校验**：7 个 zip 的 SHA-256 与 Release asset digest、`SHA256SUMS.txt` 双向一致；14 个 exe
  的 Authenticode 签名均有效（Learning Machines Inc）；`--version` 冒烟测试全部通过。
- **体积**：由约 1.25 GB 增至约 **1.33 GB**（1,327 MB）。PhotoCraft 282 MB、PdfCraft 245 MB、
  WordCraft 225 MB、FilmCraft 214 MB、DeckCraft 206 MB、GridCraft 108 MB、SoundCraft 47 MB。
- **备份 / 回滚**：升级前的版本完整保留在 `<TOOL_ROOT>\_update\old\<工具名>-<旧版本>\`
  （PhotoCraft-0.21.0、PdfCraft-0.19.0、FilmCraft-0.18.0、SoundCraft-0.18.0、WordCraft-0.16.0、
  GridCraft-0.17.0、DeckCraft-0.16.0，合计约 1.3 GB）；确认新版无问题后可删除。回滚时把对应
  目录移回 `<TOOL_ROOT>\<工具名>` 即可。
- **个人数据**：整目录替换；PhotoCraft / PdfCraft / FilmCraft 的新 zip 已自带 `portable.txt`，
  SoundCraft 的标记已从备份手工补回，四款便携模式保持开启；FilmCraft 升级前的 `data\`
  （图形起始配置与日志）已迁回新目录。
- **MCP**：7 个服务器的启动命令与注册位置未变（仍是各目录下的同名 `*-cli.exe mcp`），
  因此无需改客户端配置。新二进制已用 stdio JSON-RPC 独立验证（142 个工具，详见 6.3）；
  升级时 magpie 网关拉起的 7 个旧子进程仍在内存中运行旧版，**重启 magpie / 对应客户端后
  新二进制生效**。
- **下载备注**：本轮 GitHub 直连 `github.com/…/releases/download/…` 被重置（`Recv failure:
  Connection was reset`），`api.github.com` 正常；改用 `https://gh-proxy.com/` 镜像下载，
  速度约 7–29 MB/s，7 个包一次拿全。

### 2026-11-08：全部 7 款升级到上游最新版，并接入 WorkBuddy

距上次 10 天，7 个仓库又累计发了 5–6 个版本。本轮已全部下载、双源校验并整目录替换，
同时把 7 个 MCP 服务器**同时注册进 DSH 与 WorkBuddy**。

| 工具 | 版本变化 | 本次主要变化（摘自官方发布说明） |
| --- | --- | --- |
| PhotoCraft | 0.17.0 → **0.21.0**（跨 5 版） | 内存与稳健性为主：PSD/PSB/EXR 改为按有界分带流式导入，保存不再在内存里存两份编码结果，PSD 导入上限按可用 RAM 推算，关闭文档后把内存还给系统，新增受控临时存储与自有内存监管；像素改动只损坏实际变化的图块，每帧记录各阶段耗时并留存慢帧；线工具可编辑箭头、图层面板新增图案填充、段落框溢出显示红色溢出端口、.pcraft 可选保存「展平后整幅」；PSD 路径文字与 ATN 动作（含 Camera Raw 滤镜步骤）导入导出大批修复；新增阿拉伯语（首个从右到左界面）、芬兰语、挪威语 |
| PdfCraft | 0.15.0 → **0.19.0**（跨 6 版） | 新增 3D 支持：PRC 读取 crate 与无头渲染器，可把 U3D/PRC 模型带海报加到页面；书签树可导出/导入/复制，支持剪切复制粘贴子树；JBIG2 编解码全面加固（优化不再保存自己画不出的图）；加密读取覆盖全部合法形式（crypt filter 按引用、流自身过滤器、完整保存保留 /Encrypt）；连续视图预渲染下一页、滚轮平滑；扫描件整页栅格按屏幕页数分配，屏幕尺寸清晰、放大平滑；批注可跨文档复制粘贴、各要素独立不透明度、椭圆/圆形边框；搜索与涂黑支持 IBAN 识别 |
| FilmCraft | 0.14.0 → **0.18.0**（跨 5 版） | 安全加固为主：MP4 sample extent 先校验再分配、AVI 子块不越出容器、DNX 解码帧内存设上限、APV alpha 帧按 tile 解码后再定尺寸、TTML 未闭合 `<` 转义；交换格式修复（AAF 顶层 composition 带注册 Usage_TopLevel、EDL 按文件名引用的片段标离线而非丢弃、EDL 时码重链接、OTIO 采样率、OMF 位深只收 16/24）；字幕导出写轨道语言、SCC/MCC 报告丢弃或替换的字符；**MCP 新增 8 个 UI 自动化工具**，可直接对运行中的界面截图、点击、输入；补译俄语/简中缺串 |
| SoundCraft | 0.14.0 → **0.18.0**（跨 5 版） | MIDI 控制器按通道与类型去重；混音台把自动化 lane 与 insert 参数一次合并匹配、循环 aux 深度单趟计算；速度映射的 tick/sample 转换改二分查找；WAV bounce 写入 BWF `bext` TimeReference（带时间码位置）；新增完整 Preferences 窗口与实时设置；工具栏独立链接图标与「Insertion Follows Playback」开关；文件夹内轨道缩进、立体声轨道显示立体声输入对；会话上限 256 MiB 且不再用 Value 树解析 |
| WordCraft | 0.12.0 → **0.16.0**（跨 6 版） | **ODT 完整打开/编辑/保存**（无编辑时保存无损）；打印支持 N-up 与折页小册子、Return 触发打印、PDF 导出时刷新 SEQ/STYLEREF/REF 域；撤销步骤共享样式表与列表定义（到上限时 1.2 GB → 21 MB）；行頭禁則支持小假名与长音符（JIS X 4051 §4）；标出未安装的文档字体；SmartArt 可按项自定义颜色；DIB 位图解码快 3–7 倍；对话框改为模态（同 Word）；保留复合边框线、图片亮度/对比度/透明度（VML washout、a:lum、a:alphaModFix） |
| GridCraft | 0.13.0 → **0.17.0**（跨 5 版） | 新增 **SYLK（.slk）导入**（值、R1C1 公式、数字格式、列宽）；数据验证与条件格式的相对公式锚定所有区域左上单元格；工作表保护覆盖列移动、筛选、分级显示、行列尺寸、图片、数据透视与编辑区域；XLSX 兼容一批修复（复选框不再让 Excel 触发修复、页面边距按小数写、R1C1 引用风格往返保留、可显示/隐藏工作表标签与滚动条、保存时保留并执行「删除个人信息」）；冻结列滚动时保留文字与网格线；GROUPBY 深度 ≥2 加小计；查找替换可限定选定区域；支持粘贴系统剪贴板图片、点模式拖列头扩展引用、活动行高亮 |
| DeckCraft | 0.12.0 → **0.16.0**（跨 5 版） | 动画按形状索引 morph 匹配、效果按父时间节点延迟正确落位；转场预览从上一张播放；PPTX 保真大批修复（文本溢出设置、兼容行距、字符高度、泰文分散对齐、RTL 表格方向、备用 run 语言、反射变换、项目符号点数）；表格居中锚定、自定义表格样式随复用幻灯片带过来、复用幻灯片适配目标尺寸；分组图片按显示尺寸压缩；图表箱线图与堆叠和单趟计算；导出时索引媒体/版式/节/表格样式、run 属性每个 run 只序列化一次；删除幻灯片会同步移出自定义放映 |

- **校验**：7 个 zip 的 SHA-256 与 Release asset digest、`SHA256SUMS.txt` 双向一致；14 个 exe
  的 Authenticode 签名均有效（Learning Machines Inc）；`--version` 冒烟测试全部通过。
- **体积**：由约 1.17 GB 增至约 **1.25 GB**（1,275 MB）。PhotoCraft 259 MB、PdfCraft 229 MB、
  WordCraft 224 MB、FilmCraft 206 MB、DeckCraft 205 MB、GridCraft 107 MB、SoundCraft 45 MB。
- **备份 / 回滚**：升级前的版本完整保留在 `<TOOL_ROOT>\_update\old\<工具名>-<旧版本>\`
  （合计 1.17 GB）；确认新版无问题后可直接删除。回滚时把对应目录移回 `<TOOL_ROOT>\<工具名>` 即可。
- **个人数据**：仍为整目录替换。PhotoCraft / PdfCraft / FilmCraft 的新版 zip 已自带
  `portable.txt`，SoundCraft 的标记已手工补回，四款便携模式保持开启；FilmCraft 升级前的
  `data\`（图形起始配置与日志）已迁回新目录。
- **MCP 注册（本轮重点）**：
  - DSH：`<TOOL_ROOT>\dsh-mcp-tools\cordis.patch.yml` 追加 7 个 `mcp-*` 条目（原有
    windows / anysearch / unity 保留），该 bundle 由 profile 的 `dsh.profile.bundles` 加载。
    **旧 README 里记的 `%APPDATA%\dsh-desktop\harness\profiles\web\cordis.patch.yml` 已不存在**，
    现役 profile 在 `<USERPROFILE>\.dsh\profiles\desktop\`。
  - WorkBuddy：`<USERPROFILE>\.workbuddy\mcp.json` 新增 7 条 `mcp-<工具名>`，保留原有
    anysearch / windows / unity-mcp，共 10 个服务器。
  - 两侧参数一致：PhotoCraft 带 `--automation-read-root` / `--automation-write-root`
    指向 `ArtCraft-Workspace`，PdfCraft 带 `--compact`，其余 5 款只传 `mcp`。
  - 验证方式改为直接对 CLI 发 stdio JSON-RPC（`initialize` + `tools/list` + 多步
    `tools/call`），7 个服务全部通过，合计 141 个工具；详见 6.3。
- **下载备注**：本轮 GitHub 直连多次出现 `CONNECT tunnel failed, response 502` 与
  `schannel: server closed abruptly`，靠 `curl -C -` 断点续传 + 重试全部拿全；
  `plan.txt` 若末行无换行，`while read` 会漏掉最后一条（wordcraft 曾因此整包未下载），已修正。

### 2026-10-29：全部 7 款升级到上游最新版

距上次 3 天，7 个仓库又各发了新版本，已全部下载、校验并替换（流程同上：逐一下载 →
SHA-256 双源核对 → 解压到暂存目录 → 目录整体换名替换）。本批 7 款的共同变化：迁移到
**egui 0.37**、新增**启动更新提示 + 直接自更新**、补 Windows 安装策略文档、Clippy 代码规范、
craft-contrib 共享模块布局、craft-ui 统一下拉框（部分程序还统一了面板停靠）。

| 工具 | 版本变化 | 本次主要变化（摘自官方发布说明） |
| --- | --- | --- |
| PhotoCraft | 0.16.0 → **0.17.0** | 新建文档可直接是画板（artboard）、图层转画板可自定尺寸；TIFF 读写附加通道（专色 + alpha）；PSD 路径文字可存回 Txt2；PSD/PSB 改为按需分段读取；RAW 提速（AHD 去马赛克约 1.6×、按带编码、半尺寸预览）；选区羽化/扩展收缩边界最高 40× 提速；.pcraft/PSD 保存更快且输出字节一致；历史快照与非线形历史；字体菜单收藏/最近/相似过滤；Dehaze 去光晕、色相饱和度面板拉伸等修复 |
| PdfCraft | 0.14.0 → **0.15.0** | XFA/FormCalc 一批修复（AFNumber 大数印成 inf、Round 溢出、URL 解码误收 `+`、图片哈希非十六进制）；M2/M3/M4/M6/M7/M9/M10 一致性与无障碍修复（DeviceCMYK 亮度软掩码、命名打开目标取页码、Word 导出保留句中斜体、附件行双击打开等）；Windows 上保存文件保留隐藏/系统属性；页面图像导出改用工作线程（墙钟时间约减 80%）；侧面板迁到 craft-ui，新增波斯语界面 |
| FilmCraft | 0.13.0 → **0.14.0** | Trim Mode 联动编辑链接音频、Lift/Extract 把移除范围放进剪贴板、蒙版顶点可框选/Shift 多选后一起移动；10-bit Y'CbCr 按码值表归一化；Alt 拖动只修剪链接的一侧；H.264 导出快约 1/5 且输出字节一致；导出可设 CPU 线程上限 `maxThreads`；关掉 alpha 时 PNG 序列写 RGB；未压缩 QuickTime（raw 24-bit RGB / 2vuy / v210）可解码；文字工具的 IME 预编辑显示在画面上 |
| SoundCraft | 0.13.1 → **0.14.0** | 混音 bounce 快约 20%、输出字节一致；电平表保留每块峰值直到 UI 取走；Tracks/Groups/Clips 改为全高停靠列；`soundcraft-cli` 参数改用 clap 解析；Auto Pan 保留立体声声像；下拉菜单搜索无结果后恢复高度；Linux Wayland 下文件拖放默认走 XWayland |
| WordCraft | 0.11.0 → **0.12.0** | 大规模安全加固（布局线性时间、.doc 读取预算、字体摄取上限、DOCX 包加固、MCP 权威校验、Zotero 桥预算、渲染/PDF/图元预算）；**多文档**：每文档一个原生窗口、视图 › 新建窗口、MCP/控制/CLI 按文档 id 寻址；可打开 AES 加密的 Word（标准加密）；列表支持阿拉伯字母编号；LaTeX `\genfrac`；正则替换展开捕获组；PDF 导出快约 24%；任务窗格改用 craft_ui::panes，样式库可停靠/浮动 |
| GridCraft | 0.12.1 → **0.13.0** | **每工作簿独立窗口**（草稿留在本工作簿、切换窗口、引擎层窗口、两个窗口不复制工作簿、全部重排）；`--control` 服务器强制鉴权令牌；打开工作簿可跳过重算；重写时保留每张表的 sheetId；一批公式修复（PERCENTRANK、MINVERSE、ISOWEEKNUM/WEEKNUM、YEARFRAC、IMSQRT、区域重复工作表名解析）；删除行列时移除迷你图；XLSX 打开时逐个提示跳过的绘图对象/图表；AutoSum 对选中行在右侧求和；行高对话框按磅；XLSX 保存提速 |
| DeckCraft | 0.11.1 → **0.12.0** | 单位偏好（英寸/厘米）覆盖格式窗格、功能区尺寸框、幻灯片大小与标尺；放映中 Ctrl+滚轮缩放；重用幻灯片可挑选另一文件的具体页；Ctrl+Shift+点击范围选中；PDF 导出只保留网页/邮件链接；媒体解码器加固、H.264 逆变换系数按规范钳位；不支持编解码器的视频提示「只播音频」；Windows 更新后保留快捷方式图标；PDF 导出复用相同背景提速 |

- **校验**：7 个 zip 的 SHA-256 与 Release asset digest、`SHA256SUMS.txt` 双向一致；14 个 exe
  的 Authenticode 签名均有效（Learning Machines Inc）；`--version` 冒烟测试通过
  （FilmCraft 0.14.0 打印版本后会进入界面，脚本里需加超时）。
- **体积**：由约 977 MB 增至约 **1.17 GB**（1,196.8 MB）。新版二进制普遍变大，
  例如 PhotoCraft 目录由 195 MB 增至 254 MB。
- **备份 / 回滚**：升级前的版本（PhotoCraft 0.16.0 等）完整保留在 `<TOOL_ROOT>\_update\old\`
  （914 MB），确认新版无问题后可直接删除；若需回滚，把对应目录移回 `<TOOL_ROOT>\<工具名>` 即可。
- **个人数据**：仍为整目录替换；PhotoCraft / PdfCraft / FilmCraft / SoundCraft 的手工
  `portable.txt` 便携标记（官方 zip 均未自带）已逐个补回，便携模式保持开启。
- **下载备注**：本轮 GitHub 直连速度只有约 0.4 MB/s，并行下载会出现连接重置/断流，
  最终改为逐个下载 + `curl -C -` 断点续传才全部拿全（`gh release download` 会卡在 0 字节）。

### 2026-10-26：全部 7 款再次升级到上游最新版

距上次升级 4 天，7 个上游仓库又各发了新版本，已全部下载、校验并替换（流程同上：
`gh release download` → SHA-256 双源核对 → 解压到暂存目录 → 目录整体换名替换）：

| 工具 | 版本变化 | 本次主要变化（摘自官方发布说明） |
| --- | --- | --- |
| PhotoCraft | 0.12.0 → **0.16.0** | 画笔「按步距/程序化图元」的安全上限、液化性能、MCP 性能（改为移动行而非克隆）、DPX/Cineon 位深丢弃告警、文字按字形光栅化、裁剪「拖动框下图像」吸附、Windows 资源管理器选中文件修复、简体中文状态提示；新增 MCP 工具 `doc_replace_smart_object` |
| PdfCraft | 0.11.0 → **0.14.0** | 面向恶意/超大文件的大量加固（对 cos/content/filters/crypt/model/render/print/无障碍/表单/XFA 的解码与工作量设上限）、审计修复、FormCalc `Str()`/`-0`/单位名修复、签名列表中隐藏字段的可见性、升级 ctutils 0.4.5（RUSTSEC-2026-0385） |
| FilmCraft | 0.10.0 → **0.13.0** | 新增富士 F-Log / F-Log2 / F-Log2 C 色彩空间、桌面控制改用会话令牌鉴权、解析器加固（SCC 时码、WebVTT NOTE 注释、XML 属性转义）、时间线剪辑菜单滚动、工程 next_id |
| SoundCraft | 0.11.0 → **0.13.1** | 主要为 CI / 依赖 / 代码风格维护；另含自动保存按会话分目录、源文件路径解析、WAVE RIFF 校验、大会话编辑窗口性能、Linux 系统主题 |
| WordCraft | 0.9.0 → **0.11.0** | 「限制编辑」命令与跟踪、ODT 丢弃 U+FFFE/U+FFFF、VML 路径上限、中文数字「零」修复、高棉文整形、共享文本框故事在存 docx 时只写一次、选择性粘贴队列上限、PNG 导出扩展名校验 |
| GridCraft | 0.10.0 → **0.12.1** | 结构化引用中的 `!` 存 xlsx 时保留、过宽重复填充显示 `####`、`run --script` 遇未知键即停止、渲染前加载字体目录、Ctrl+点击超链接、冻结行 Page Up、自动填充选项、显示分级显示符号、TEXTBEFORE/AFTER 空 instance_num |
| DeckCraft | 0.9.0 → **0.11.1** | 「由个人浏览」放映改为窗口内放映、无填充/无轮廓形状的发光、粘贴 HTML 换行按空格、滚轮翻页步进、设置背景「全部应用」可达母版、批注命名空间、复制偏移、媒体查找、缩放吸附、图标弹出面板 |

- **校验**：7 个 zip 的 SHA-256 与 Release asset digest、`SHA256SUMS.txt` 双向一致；14 个 exe
  的 Authenticode 签名均有效（Learning Machines Inc）；`--version` 冒烟测试全部通过。
- **体积**：由约 914 MB 增至约 **977 MB**。
- **备份 / 回滚**：本次升级前的版本（PhotoCraft 0.12.0 等）完整保留在 `<TOOL_ROOT>\_update\old\`，
  确认新版无问题后可直接删除；若需回滚，把对应目录移回 `<TOOL_ROOT>\<工具名>` 即可。
- **个人数据**：仍为整目录替换；SoundCraft 的手工 `portable.txt` 便携标记（官方 zip 未自带）
  已再次补回新目录，便携模式保持开启。FilmCraft / WordCraft 新版额外附带了若干 Noto 字体
  的 OFL 许可文件，属正常新增。

### 2026-10-22：全部 7 款升级到上游最新版

逐一检查了 7 个上游仓库的最新 Release，均有更新，已全部下载、校验并替换（`gh release download`
→ SHA-256 双源核对 → 解压到暂存目录 → 目录整体换名替换）：

| 工具 | 版本变化 | 本次主要变化（摘自官方发布说明） |
| --- | --- | --- |
| PhotoCraft | 0.11.1 → **0.12.0** | 新增内容感知移动（Content-Aware Move）、DDS 保存（BC1–BC3，可带 mipmap）、打印对话框横/竖版、平板笔侧键；PSD 智能滤镜映射由 14 项扩到 41 项；多项性能与稳定性修复 |
| PdfCraft | 0.9.0 → **0.11.0** | 涂黑（redaction）与 OCMD 可见性、页面替换后超大 GPU 纹理、图层面板隐藏层打印时仍隐藏、图像 EXIF 方向、RTL 文本按逻辑顺序提取等修复 |
| FilmCraft | 0.9.0 → **0.10.0** | SDR 导出写入 `colr` box、字幕属性可编辑、多机位、预览文件就地读取、界面缩放复位、MCP `doc_inspect` 修复等 |
| SoundCraft | 0.10.0 → **0.11.0** | 本版仅 CI / Dependabot 维护性变更，无功能变化 |
| WordCraft | 0.8.0 → **0.9.0** | OpenType 全名解析、表格跨页单元格上边距、记住导航窗格可见性、Markdown 前导全角空格/NBSP、Web 版式宽度、PDF 中 REF 超链接等 |
| GridCraft | 0.9.0 → **0.10.0** | 本版仅 CI / Dependabot 维护性变更，无功能变化 |
| DeckCraft | 0.8.0 → **0.9.0** | HTML 粘贴保留裸 `&`、大纲标题、无法读取的 PPTX 幻灯片给出提示、序数上标自动格式、透明背景 PNG 导出、对齐到幻灯片等 |

- **校验**：7 个 zip 的 SHA-256 与 Release asset digest、`SHA256SUMS.txt` 双向一致；14 个 exe
  的 Authenticode 签名均有效（Learning Machines Inc）；`--version` 冒烟测试全部通过。
- **体积**：由约 906 MB 增至约 **914 MB**。
- **备份 / 回滚**：旧版本完整保留在 `<TOOL_ROOT>\_update\old\`（确认无误后可直接删除；若需回滚，
  把对应目录移回 `<TOOL_ROOT>\<工具名>` 即可）。
- **个人数据**：升级采用整目录替换，旧目录原样保留在 `_update\old\`；替换前各程序目录内
  尚未生成 `*Data\` 个人数据，因此没有丢失任何设置或预设。SoundCraft 的手工 `portable.txt`
  便携标记（官方 zip 未自带）已补回新目录，便携模式保持开启。

---

*本 README 于 2026-10-21 由安装脚本生成，2026-10-22、2026-10-26、2026-10-29、2026-11-08、2026-11-13 随 7 款软件升级更新；工具版本、来源与校验信息均以当时官方发布为准。*
