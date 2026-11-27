# 03 · MCP 使用手册

> 7 款工具各自都是一个 **stdio MCP 服务器**。Agent 通过 MCP 就能建文档、写公式、剪视频、导出 PDF，
> 并且能**回读**结果（结构 JSON、纯文本、渲染图），所以能做验证闭环而不是"盲写"。

## 一、总览

| 服务 | 启动命令（相对本工作区） | 工具数 | 备注 |
|---|---|---|---|
| `photocraft` | `PhotoCraft\photocraft-cli.exe mcp --automation-read-root <ROOT>/ArtCraft-Workspace --automation-write-root <ROOT>/ArtCraft-Workspace` | 26 | **必须**给根目录 |
| `pdfcraft` | `PdfCraft\pdfcraft-cli.exe mcp --compact` | 17 | 全量 208；`--compact` = 15 核心 + `tool_search`/`tool_call` |
| `filmcraft` | `FilmCraft\filmcraft-cli.exe mcp` | 17 | 9 工程/渲染 + 8 UI 自动化 |
| `soundcraft` | `SoundCraft\soundcraft-cli.exe mcp` | 17 | |
| `wordcraft` | `WordCraft\wordcraft-cli.exe mcp` | 18 | 多文档 + `ui_inspect` |
| `gridcraft` | `GridCraft\gridcraft-cli.exe mcp` | 22 | 多窗口 |
| `deckcraft` | `DeckCraft\deckcraft-cli.exe mcp` | 25 | |
| | | **142** | |

`<ROOT>` = 本工作区的绝对路径（`D:\.Luzzy\Tool\.skills\luzzy-craft`）。

## 二、本机现状：magpie 托管

7 个服务由 **magpie 网关**（`D:\magpie\magpie.exe`）登记，配置在
`%USERPROFILE%\.config\magpie\library.json`，客户端通过 `find_tools` / `call_tool` 访问；
magpie 在需要时拉起对应 `*-cli.exe mcp` 子进程。

**2026-11-15 已随工具迁移更新路径**。查询与重登记的完整流程见
[`SKILL.md` §5](../SKILL.md)；核心约束：`mcp set` 改不了 command/args，必须 `rm` + `add`，
且 `add` 要带 `agents=` 否则丢勾选。

```powershell
$M = 'D:\magpie\magpie.exe'
& $M library mcp show photocraft     # 先看它现在指向哪
& $M library sync                    # 重登记后写进各 Agent
```

## 三、PhotoCraft 的唯一硬约束

headless PhotoCraft 不给根目录时，所有 open/save 都失败：

```
automation filesystem access is not granted: write authority is absent
```

规则：

- 读写根都指向 `ArtCraft-Workspace/`（本工作区里的那个目录）。
- 路径**必须用正斜杠** `/`；反斜杠报 `alternate separators are not allowed`。
- 相对路径（`out.png`）也解析到该根下。
- 原始文件在别处 → 先复制进工作区，处理完再复制回去。

其余 6 款不传根目录 = 不受限，可用任意绝对路径。一旦传了，就按传入的根受限。

## 四、通用工具形状

几乎每款都有这四类。**记住形状，不必背每个工具名**：

| 类别 | 典型名字 | 用途 |
|---|---|---|
| 发现 | `list_commands` / `commands` / `tool_search` | 列命令与参数；PdfCraft `--compact` 下用它找工具名 |
| 执行 | `execute` / `run_command` / `command_run` / `tool_call` | 跑一条：`{command: "id", params: {…}}` |
| 批量 | `batch` / `command_batch` | 顺序多条，遇错即停（非原子） |
| 回读 | `*_inspect` / `get_*` / `render_*` / `text_extract` | 结构 JSON、纯文本、渲染图 |

**验证闭环**：写 → `inspect` 回读 → 必要时 `render` 看图 → 再保存。写完就宣布完成是本工作区最常见的事故。

## 五、逐款 MCP 工具

### PhotoCraft（26）

| 工具 | 作用 |
|---|---|
| `doc_new` / `doc_open` / `doc_close` | 新建 / 打开 / 关闭文档 |
| `doc_save` / `doc_export` / `doc_place` | 保存 / 按扩展名导出 / 置入文件 |
| `doc_inspect` / `doc_select` | 尺寸·模式·位深·图层树 / 选区 |
| `doc_render_preview` / `render_preview` | 渲预览图 |
| `command_list` / `command_run` / `command_batch` | 命令表 / 跑一条 / 跑多条 |
| `doc_export_layers` | 导出顶层图层（组会合并；隐藏层与纯调整层在 `skipped` 里） |
| `doc_export_data_sets` / `doc_import_data_sets` | 数据组导入导出（CSV） |
| `doc_replace_smart_object` | 替换智能对象内容 |
| `session_list` | 列出 headless 会话中的文档 |
| `jobs_list` / `jobs_cancel` | 长任务（滤镜、内容感知等）的列表与取消 |
| `ui_inspect` / `ui_pointer` / `ui_screenshot` / `ui_set` / `ui_menu_invoke` | UI 自动化（桥接） |
| `control_call` | 桥接模式：直调控制协议任意方法 |

### PdfCraft（`--compact` 下 17）

核心（15）：`doc_open`、`doc_info`、`doc_inspect`、`doc_save`、`doc_close`、`page_render`、
`render_preview`、`text_extract`、`text_find`、`doc_combine`、`doc_split`、`edit_undo`、
`command_list`、`command_run`、`command_batch`

元工具：`tool_search`（按词/分类找 208 个工具）、`tool_call`（按名执行）

> 用法范式：`tool_search {query:"redact"}` → 拿到工具名与 schema → `tool_call {name:…, arguments:{…}}`。

### FilmCraft（17）

工程/渲染（9）：`project_inspect`、`sequence_inspect`、`doc_inspect`、`media_import`、
`render_frame`、`render_preview`、`command_list`、`command_run`、`command_batch`

UI 自动化（8，需 `--bridge`）：`ui_screenshot`、`ui_click`、`ui_type`、`ui_drag`、
`ui_key`、`ui_inspect`、`ui_elements`、`ui_control`

> 建工程/建序列/导出用命令通道：`command_run {command:"file.newSequence", …}`、
> `command_run {command:"file.exportMedia", …}`。

### SoundCraft（17）

会话/音频（8）：`new_session`、`open_session`、`save_session`、`inspect_session`、
`import_audio`、`bounce_mix`、`parity`、`list_commands`

命令通道（2）：`execute`、`batch`

UI 自动化（7，需 `--connect`）：`screenshot`、`ui_inspect`、`ui_set`、`menu_invoke`、
`click`、`drag`、`key`

> 导入 MIDI、导出 stems/MusicXML、加插件等走 `execute {command:"file.import_midi", params:{…}}`。

### WordCraft（18）

| 工具 | 作用 |
|---|---|
| `new_document` | 空白 / sample / letter / resume / report |
| `open_document` / `save_document` | 读 docx/doc/odt/rtf/html/md/tex/txt/json；存 docx/pdf/png |
| `list_documents` | 打开的文档（`id`/`title`/`path`/`dirty`/`active`） |
| `type_text` | 在光标处输入（`paragraphs:true` 分行成段，算一个撤销步；上限 10,000 行） |
| `select_text` | 选中第 n 次出现的文本 |
| `get_text` / `inspect_document` | 回读纯文本 / 结构 |
| `render_page` | 页面渲成 PNG |
| `insert_table` | 一次插入带数据的表格 `{values:[[…]], header:true}` |
| `execute` / `batch` / `list_commands` / `parity` | 命令通道 |
| `screenshot` / `click` / `key` / `ui_inspect` | 仅 `--connect` |

**多文档**：`new_document`/`open_document` 会在已有文档旁再开一个并设为活动。
`execute`/`batch`/`type_text`/`get_text`/`insert_table`/`inspect_document`/`render_page`/`save_document`
都接受 `doc: <id>`，操作指定文档而**不切换活动文档**。

```json
{"name": "execute", "arguments": {"command": "text.insert", "params": {"text": "Hello"}, "doc": 3}}
```

### GridCraft（22）

| 工具 | 作用 |
|---|---|
| `new_workbook` / `open_workbook` / `save_workbook` | 文件 |
| `inspect_workbook` | 工作表、已用区域、表格、图表、名称 |
| `get_cell` / `set_cell` / `read_range` / `write_range` | 单元格与区域读写 |
| `evaluate_formula` / `list_functions` | 算公式 / 查函数表 |
| `format_range` / `insert_chart` / `create_table` / `sort_range` / `filter` | 格式、图表、表格、排序、筛选 |
| `select` / `undo` / `redo` | 选择与撤销 |
| `list_windows` | 窗口列表 `{window, doc, title, dirty, active}` |
| `execute_command` / `list_commands` | 命令通道（其余功能走这里） |
| `screenshot` | 仅 `--connect` |

**多窗口**：`list_windows` 拿窗口 id；`execute_command` 可带 `window` 或 `doc`。

### DeckCraft（25）

| 工具 | 作用 |
|---|---|
| `new_presentation` / `open_presentation` / `save_presentation` | 文件 |
| `export` | pptx / deckcraft / pdf / png / jpeg / outline / rtf / gif |
| `inspect_document` / `inspect_slide` | 结构（形状、文本、占位符、动画） |
| `render_slide` | 渲一页给模型看 |
| `add_slide` / `go_to_slide` | 按版式加页 / 跳页 |
| `add_shape` / `add_text_box` / `set_text` | 形状与文本 |
| `insert_picture` / `insert_table` / `insert_chart` | 内容 |
| `select` / `pointer` / `select_tool` / `key` / `type_text` | 与 UI 同源的选择与输入 |
| `run_command` / `batch` / `list_commands` | 命令通道 |
| `screenshot` / `call_app` | 仅 `--connect` |

工具会拒绝 schema 里没有的参数，报错会列出可用参数名，例如：
`insert_chart: unknown argument "data" (expected: categories, h, series, title, type, w, x, y)`。

## 六、目录约束细节

```powershell
.\WordCraft\wordcraft-cli.exe mcp --automation-read-root D:/work/in --automation-write-root D:/work/out
```

- **读根**：`open_document`/`file.open`、`file.newFromTemplate`、`insert.textFromFile`、`insert.picture`、
  `mailings.recipients`、`review.compare`、模板与样式来源、字典文件夹…
- **写根**：`save_document`、`file.save`/`saveAs`/`rename`、`exportPdf`/`exportPng`/`printPdf`、
  `saveTemplate`、`mailings.finish`、字体目录变更…
- 读写**分开授权**；只给读 = 无法落盘。整个根都给就给两次同一个目录。
- 路径先按服务器工作目录变绝对，再**跟随链接**；链接指向根外就算根外。
- 不存在的文件：最近的已存在目录跟随链接，其余必须是不含 `..` 的普通名字。
- 比较按**完整目录名**：`/work2/x` 不算在 `/work` 内。
- Windows 忽略大小写；UNC 与盘符路径同等对待；保留设备名（`CON`/`NUL`/`COM1`…）一律拒绝。
- 根必须是**已存在**的目录，不存在会让服务器启动失败；每个 flag 可给多次（`--flag <dir>` 或 `--flag=<dir>`）。

被拒的样子（普通工具错误，Agent 可读可改）：

```
automation path rejected: outside the write root /work/out: /etc/x.docx
automation filesystem access is not granted: write authority is absent: /work/out/x.docx
```

**根不覆盖什么**：不接路径的命令（`text.insert`、对已打开文档的 `execute`）仍能改当前文档；
`get_text`/`inspect_document` 仍能返回内容。根是"把 Agent 限制在给定文件"，不是"防本机其他程序"。

**与桥接互斥**：`--connect`/`--bridge` 与 root flags 同时给 = 错误（运行中的 app 不受根约束）。

## 七、桥接：操作正在运行的窗口

```powershell
# 1) 给 GUI 开控制端口（端口随意挑，只要不冲突）
.\WordCraft\WordCraft.exe --control 7981
.\GridCraft\GridCraft.exe --control 7979
.\DeckCraft\DeckCraft.exe --control 7990
.\SoundCraft\SoundCraft.exe --control 7975
.\FilmCraft\FilmCraft.exe --control 7982

# 2) CLI 桥接上去
.\WordCraft\wordcraft-cli.exe mcp --connect 127.0.0.1:7981
.\GridCraft\gridcraft-cli.exe mcp --connect 7979
.\DeckCraft\deckcraft-cli.exe mcp --connect 7990
.\SoundCraft\soundcraft-cli.exe mcp --connect 7975
.\FilmCraft\filmcraft-cli.exe mcp --bridge 127.0.0.1:7982
.\PhotoCraft\photocraft-cli.exe mcp --bridge 127.0.0.1:7983
```

要点：

- **桥接能看见人在界面上的操作**，也能截图/点击/输入；headless 完全看不到界面。
- **不确定性**：连接一旦开始发送，写/刷失败可能意味着 app 已收到请求。因此会返回
  `outcome unknown` 且**绝不自动重放**；重试前先看文档状态。
- 只读检查与内存内 `ui.render`/`ui.screenshot` 可重试一次；**带 `path` 的渲染/截图不重试**。
- WordCraft 的桥接会读 `WORDCRAFT_CONTROL_KEY` 或 app 启动时写的 key 文件，且只发给 loopback。
- 桥接服务器可先于 app 启动：调用会返回"not reachable … will retry on each call"，app 端口开了就成功。
- PhotoCraft 的桥接要 `--control-token`（64 位十六进制）或 `PHOTOCRAFT_CONTROL_TOKEN`，仅 `--bridge` 时可用。

## 八、客户端配置

先取两个值，后面全部套用（不要手抄盘符，换机就错）：

```powershell
$R = (Resolve-Path 'D:\.Luzzy\Tool\.skills\luzzy-craft').Path -replace '\\','/'
$W = "$R/ArtCraft-Workspace"
$R; $W
```

### 通用 JSON 形状

```json
{
  "mcpServers": {
    "wordcraft": {
      "command": "D:/.Luzzy/Tool/.skills/luzzy-craft/WordCraft/wordcraft-cli.exe",
      "args": ["mcp"]
    },
    "photocraft": {
      "command": "D:/.Luzzy/Tool/.skills/luzzy-craft/PhotoCraft/photocraft-cli.exe",
      "args": ["mcp",
               "--automation-read-root", "D:/.Luzzy/Tool/.skills/luzzy-craft/ArtCraft-Workspace",
               "--automation-write-root", "D:/.Luzzy/Tool/.skills/luzzy-craft/ArtCraft-Workspace"]
    }
  }
}
```

7 条完整清单（照抄，只替换根路径）：

| 服务 | command | args |
|---|---|---|
| photocraft | `<R>/PhotoCraft/photocraft-cli.exe` | `mcp --automation-read-root <W> --automation-write-root <W>` |
| pdfcraft | `<R>/PdfCraft/pdfcraft-cli.exe` | `mcp --compact` |
| filmcraft | `<R>/FilmCraft/filmcraft-cli.exe` | `mcp` |
| soundcraft | `<R>/SoundCraft/soundcraft-cli.exe` | `mcp` |
| wordcraft | `<R>/WordCraft/wordcraft-cli.exe` | `mcp` |
| gridcraft | `<R>/GridCraft/gridcraft-cli.exe` | `mcp` |
| deckcraft | `<R>/DeckCraft/deckcraft-cli.exe` | `mcp` |

Windows 下 `command` 写**正斜杠绝对路径**最稳；反斜杠要写成 `\\`，`args` 里的根路径同理。

### Codex（`~/.codex/config.toml`）

```toml
[mcp_servers.gridcraft]
command = "D:/.Luzzy/Tool/.skills/luzzy-craft/GridCraft/gridcraft-cli.exe"
args = ["mcp"]

[mcp_servers.pdfcraft]
command = "D:/.Luzzy/Tool/.skills/luzzy-craft/PdfCraft/pdfcraft-cli.exe"
args = ["mcp", "--compact"]
```

改完重启 Codex，或在会话里重连 MCP。

### Claude Code

```powershell
claude mcp add wordcraft -- "D:/.Luzzy/Tool/.skills/luzzy-craft/WordCraft/wordcraft-cli.exe" mcp
claude mcp add pdfcraft  -- "D:/.Luzzy/Tool/.skills/luzzy-craft/PdfCraft/pdfcraft-cli.exe" mcp --compact
claude mcp list          # 确认已注册
```

### 其他客户端

任何支持 stdio MCP 的客户端填「可执行文件 + 参数」即可；不支持 stdio 的用 magpie 网关的
`find_tools`/`call_tool` 走 HTTP。

## 九、验证（不依赖客户端）

用仓库自带的握手脚本（`_update/`，随工具一起迁过来的）直接对 CLI 发 stdio JSON-RPC：

```powershell
cd D:\.Luzzy\Tool\.skills\luzzy-craft

python _update\mcp_handshake.py ".\GridCraft\gridcraft-cli.exe" mcp
# {"server": {"name": "gridcraft", ...}, "toolCount": 22, "tools": [...]}

python _update\mcp_handshake.py ".\WordCraft\wordcraft-cli.exe" mcp
python _update\mcp_handshake.py ".\PdfCraft\pdfcraft-cli.exe" mcp --compact
```

它发 `initialize` + `tools/list` 并打印工具名；`toolCount` 出现即为通。
要跑真实调用就写一个 spec 交给 `_update\mcp_call.py`；
要看某个工具的完整参数用 `_update\mcp_schema.py`。

**升级后必须重跑**：新二进制能否握手、工具数是否变化（工具增减意味着行为可能变了）。

一次性核对 7 个：

```powershell
$specs = @{
  photocraft = @('PhotoCraft\photocraft-cli.exe','mcp','--automation-read-root','D:/.Luzzy/Tool/.skills/luzzy-craft/ArtCraft-Workspace','--automation-write-root','D:/.Luzzy/Tool/.skills/luzzy-craft/ArtCraft-Workspace')
  pdfcraft   = @('PdfCraft\pdfcraft-cli.exe','mcp','--compact')
  filmcraft  = @('FilmCraft\filmcraft-cli.exe','mcp')
  soundcraft = @('SoundCraft\soundcraft-cli.exe','mcp')
  wordcraft  = @('WordCraft\wordcraft-cli.exe','mcp')
  gridcraft  = @('GridCraft\gridcraft-cli.exe','mcp')
  deckcraft  = @('DeckCraft\deckcraft-cli.exe','mcp')
}
foreach ($n in $specs.Keys) {
  $a = $specs[$n]
  $line = python _update\mcp_handshake.py $a[0] @($a | Select-Object -Skip 1) 2>&1 | Out-String
  if ($line -match '"toolCount":\s*(\d+)') { "{0,-11} ok  {1} tools" -f $n, $Matches[1] }
  else { "{0,-11} FAILED: {1}" -f $n, $line.Trim() }
}
```

## 十、常见陷阱

| 现象 | 原因 | 处理 |
|---|---|---|
| `write authority is absent` | PhotoCraft 没给写根 | 加 `--automation-write-root` |
| `alternate separators are not allowed` | 用了 `\` | 改 `/` |
| 上下文被工具列表撑爆 | PdfCraft 全量 208 工具 | 加 `--compact` |
| 工具调用报"unknown argument" | 参数名不在 schema | 读报错里列出的可用参数 |
| `outcome unknown` | 桥接写失败 | **不要重放**，先 `inspect` 看状态 |
| 改了文件但读回没变 | 只 `execute` 没 `save` | 调 `save_document`/`save_workbook` |
| 客户端看不到新工具 | 子进程缓存 | 重启 magpie / 重连客户端 |
