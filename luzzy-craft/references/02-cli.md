# 02 · CLI 使用手册

> 7 个 `*-cli.exe` 共享同一套设计：**命令即 API**。GUI 的每个菜单项、按钮、手势都是一个命令，
> CLI、MCP、控制协议走的都是同一张命令表。

## 一、共同心智模型

```
*-cli.exe <子命令> [参数]
   ├─ 专用子命令（convert / info / render / export / check …）   ← 一把梭，最省事
   └─ run / exec + 命令 id + JSON 参数                            ← 任意组合，最灵活
              ^
              └── commands 列表拿 id 与参数；describe 看细节
```

**推荐顺序**：能用专用子命令就用（少出错）；需要多步、需要条件、需要回读时用 `run`/`exec` 串命令。

## 二、子命令一览

### PhotoCraft `photocraft-cli.exe`

| 子命令 | 用途 |
|---|---|
| `convert <IN> <OUT>` | 格式转换（`.pcraft`/PSD/PNG/JPG/TIF/WebP/EXR…），扩展名决定格式，可 `--format` |
| `info <FILE>` | 文档 JSON：尺寸、模式、位深、图层树 |
| `run <FILE\|--new JSON> --cmd <ID> --params <JSON> --out <FILE>` | 开档 → 跑命令 → 存 |
| `batch` | 对目录里每张图套同一动作列表 |
| `droplet` | 跑 Droplet（File › Automate › Create Droplet） |
| `commands [filter]` | 列引擎命令 |
| `serve [--port N]` | 常驻 headless 会话，JSON 行协议（stdio 或 127.0.0.1:PORT） |
| `mcp` | MCP 服务器（stdio） |

`--in-place` 允许 `--out` 与输入同名；`--approve-high-memory` 放行超预算的 PSD/PSB。

### PdfCraft `pdfcraft-cli.exe`

| 子命令 | 用途 |
|---|---|
| `info <file.pdf> [--password PW]` | 摘要 JSON（含 PDF/A、PDF/UA 级别） |
| `render <file.pdf> --page N [--dpi 96] --out x.png` | 渲一页（png/jpg/tif/pam） |
| `text <file.pdf> [--page N]` | 抽文本（多页用换页符分隔） |
| `edit <in> --out <out> [--rotate 1,3:90] [--delete 2,4] [--move 5:1] [--insert-blank 1]` | 页面编辑，选项按顺序执行 |
| `combine a.pdf b.pdf … --out all.pdf` | 合并 |
| `extract <in> --pages 1,3,5-8 --out out.pdf` | 提取页 |
| `split <in> (--every N \| --before 3,7) [--out-dir DIR]` | 拆分 |
| `check <files\|dirs> [--timeout 20] [--dpi 36] [--json out.json]` | 健康检查 |
| `audit <file.pdf>` | 找"假涂黑"（发现即失败退出） |
| `batch <files\|dirs> --steps convert,ocr,optimize --out-dir DIR [--language en] [--ocr-all-pages] [--ppi 150] [--quality 60]` | 批处理 |
| `tools [--json]` | 全部自动化工具 + JSON Schema |
| `run <tool> key=value … [--root DIR] [--out x.png]` | 跑单个工具 |
| `run --script steps.json [--root DIR] [--report]` | 跑脚本 `[{"tool":…,"args":{…}},…]` |
| `ui --control FILE <method> key=value …` | 驱动用 `--control FILE` 启动的 GUI |
| `mcp [--root DIR] [--compact] [--automation-read-root DIR] [--automation-write-root DIR]` | MCP 服务器 |

### FilmCraft `filmcraft-cli.exe`

| 子命令 | 用途 |
|---|---|
| `exec <id> [key=value …]` / `exec <id> '<json>'` | 跑一个命令，结果打印为 JSON |
| `run <script.jsonl\|->` | 逐行跑 `{"id","params"}`；`file.exportMedia` 会等文件写完 |
| `commands [filter] [--json]` | 命令表 |
| `describe <id>` | 单条命令 JSON（菜单/快捷键/参数/当前是否可用） |
| `inspect [project\|sequence]` | 工程树或活动序列 |
| `import <file>...` | 导入素材 |
| `export <out> [--preset name] [--format f] [--range r] [--start s --end s] [--scale f] [--quality 0-100] [--no-audio] [--queue] [--allow-offline]` | 导出活动序列并等待完成 |
| `export --list-presets [query]` | 列导出预设 |
| `render --seconds S --out f.png [--scale 0.5]` | 渲一帧 |
| `probe <media> [--image-sequence]` | 媒体信息 JSON（MXF/Ogg/BWF 细节） |
| `bench-decode <media> [--frames N]` | 解码基准 |
| `mcp [--bridge host:port]` | MCP 服务器 |

全局：`--project <p.fcproj>`、`--demo`、`--save`、`--save-as`、`--data-dir`、`--compact`、`--keep-going`。

### SoundCraft `soundcraft-cli.exe`

| 子命令 | 用途 |
|---|---|
| `info <audio\|.scraft>` | 音频格式 JSON，或 session 摘要 |
| `convert <in> <out>` | 重采样 / 改位深 / 归一化 |
| `run [--in S.scraft \| --demo] --cmd <ID[=JSON]> … [--bounce OUT] [--save OUT] [--inspect] [--compact]` | 跑命令后 bounce/保存/检查 |
| `script <file>` | 逐行 `ID JSON` |
| `commands` / `describe <id>` | 命令表 / 单条细节 |
| `plugins` | 内置插件（30 个） |
| `app <…>` | 调运行中 app 的控制通道 |
| `parity` | 功能对等报告（markdown） |
| `mcp [--connect PORT] [--demo] [--automation-read-root DIR] …` | MCP 服务器 |

### WordCraft `wordcraft-cli.exe`

| 子命令 | 用途 |
|---|---|
| `convert <in> <out> [--markup] [--update-fields] [--strict] [--format wordml2003\|flatopc]` | 格式互转（含 PDF/PNG） |
| `info <file>` | 页数、字数、段落、属性 JSON |
| `text <file>` | 纯文本 |
| `inspect <file>` | 结构 JSON |
| `render <file> <out.png> [--page N] [--scale S] [--strict]` | 渲一页 |
| `run [--file F \| --template T] [--script FILE\|-] --cmd 'id={json}' … [--save OUT] [--print] [--author NAME]` | headless 跑命令后保存 |
| `commands [--json]` | 全部命令 |
| `parity [--markdown]` | 功能对等报告 |
| `mcp [--connect HOST:PORT \| --author NAME] [--automation-read-root DIR] [--automation-write-root DIR]` | MCP 服务器 |

`--script` 的 JSON 形状：`{"file"?, "template"?, "commands": [{"command": id, "params": {…}} | id, …], "save"?: [OUT, …]}`。
脚本内相对路径按**脚本所在文件夹**解析；命令参数里的路径按**工作目录**解析。脚本上限 4 MiB。

### GridCraft `gridcraft-cli.exe`

| 子命令 | 用途 |
|---|---|
| `info <file> [--json]` | 工作表、已用区域、表格、图表、名称 |
| `convert <in> <out> [--sheet NAME]` | xlsx/csv/tsv/json/html/pdf 由扩展名决定 |
| `eval <formula> [--in FILE] [--sheet S] [--cell A1] [--json]` | 直接算公式 |
| `cat <file> [--range A1:D20] [--sheet S] [--formulas] [--csv]` | 打印单元格 |
| `check <file-or-dir>... [--json] [--tolerance 1e-9]` | 计算 oracle + 往返保真（有差异退出 1） |
| `run [--in FILE \| --sample budget\|sales\|grades] [--cmd 'id={json}']… [--script FILE.jsonl] [--out FILE] [--print RANGE\|used]` | 跑命令后保存并打印 |
| `commands [--json] [--search X]` | 命令表（可搜） |
| `functions [--json] [--search X] [--category C]` | 函数表（可搜） |
| `mcp [--connect PORT] [--in FILE \| --sample NAME]` | MCP 服务器 |
| `send <port> <method> [json]` | 向 `gridcraft --control 7979` 发一条控制请求 |
| `sandbox-check` | 检查当前系统是否对程序做沙箱限制 |
| `version` | 版本 |

### DeckCraft `deckcraft-cli.exe`

| 子命令 | 用途 |
|---|---|
| `info` | 幻灯片、版式、主题 JSON |
| `render` | 幻灯片渲成 PNG |
| `render-transition` | 渲转场帧 |
| `convert` | 按 OUT 扩展名保存 |
| `run [--cmd 'id={json}'] … [--save OUT] [--export OUT]` | 跑命令后保存/导出 |
| `commands` / `describe <cmd>` | 命令表 / 单条说明 |
| `app` | 向 `deckcraft --control PORT` 发命令 |
| `mcp [--connect PORT] [--sample] [--automation-read-root DIR]…` | MCP 服务器 |
| `bench` / `links` | 性能基准 / 社区链接 |

## 三、发现命令

```powershell
.\WordCraft\wordcraft-cli.exe commands                 # 全部（长）
.\GridCraft\gridcraft-cli.exe commands --search chart  # 过滤
.\GridCraft\gridcraft-cli.exe functions --search lookup
.\FilmCraft\filmcraft-cli.exe describe file.newSequence
.\SoundCraft\soundcraft-cli.exe describe file.bounce_mix
.\DeckCraft\deckcraft-cli.exe describe slide.new
.\PdfCraft\pdfcraft-cli.exe tools | Select-Object -First 40
```

`commands` 的输出格式各工具略有差异：

- **WordCraft / SoundCraft / PhotoCraft / FilmCraft / GridCraft**：`id` + 菜单路径 + 快捷键 + 参数说明
- **DeckCraft**：`id — Label: {params}`
- **PdfCraft**：`tools` 输出完整 JSON Schema（208 个工具），不是命令列表

## 四、参数写法

三种形式，按工具支持选用：

```powershell
# 1) key=value（一对一个）—— FilmCraft exec / PdfCraft run
.\FilmCraft\filmcraft-cli.exe exec file.newSequence name=Reel1

# 2) 'id={json}' —— 所有 run 子命令
.\GridCraft\gridcraft-cli.exe run --cmd 'cell.set={"cell":"A1","input":"hi"}' --out a.xlsx

# 3) 整段 JSON —— FilmCraft exec 的第二参数
.\FilmCraft\filmcraft-cli.exe exec file.newSequence '{"name":"Reel1"}'
```

JSON 引号规则（PowerShell 最容易翻车的地方）：
- 外层用**单引号**，内层 JSON 用双引号：`--cmd 'cell.set={"cell":"A1"}'`
- 需要变量插值时用双引号并把内部双引号转义 `` ` ``，或先 `ConvertTo-Json` 再拼
- 路径里有空格时整体加引号，但**不要**在 JSON 内部再套一层反斜杠转义（用 `/` 或 `\\`）

## 五、脚本化

### 单文件脚本（推荐）

```powershell
# 表格：三步 + 保存 + 回读
.\GridCraft\gridcraft-cli.exe run --in book.xlsx `
  --cmd 'home.bold={"range":"A1:C1"}' `
  --cmd 'cell.set={"cell":"D2","input":"=B2*C2"}' `
  --cmd 'edit.fillDown={"range":"D2:D20"}' `
  --out book.xlsx --print A1:D5
```

```json
// wordcraft job.json
{"template": "sample",
 "commands": [{"command": "select.text", "params": {"text": "Membership"}},
              {"command": "format.bold"},
              "caret.docEnd"],
 "save": ["out.docx", "out.pdf"]}
```

```powershell
.\WordCraft\wordcraft-cli.exe run --script job.json
```

### 流水线脚本（.jsonl）

```text
# gridcraft steps.jsonl  —— # 和 // 开头是注释，空行跳过
cell.set={"cell":"A1","input":"名称"}
cell.set={"cell":"A2","input":123}
cell.set={"cell":"A4","input":"=SUM(A2:A3)"}
```

```powershell
.\GridCraft\gridcraft-cli.exe run --script steps.jsonl --out out.xlsx --print used
```

FilmCraft 的 `.jsonl` 是 `{"id":"…","params":{…}}` 每行一条；PdfCraft 的脚本是 JSON 数组（`--script steps.json`）。

## 六、退出码与输出

| 约定 | 含义 |
|---|---|
| `0` | 成功 |
| `1` | 业务失败（命令报错、离线素材、`check` 有差异） |
| `2` | 用法错误（参数不认识） |
| `3` | `--strict` 质量闸门失败（WordCraft：有字符画不出/图片缺失，什么也没写） |

**stderr 放错误，stdout 放结果**（JSON 行 / 表格 / 路径）。要机读就解析 stdout 的 JSON 行。

## 七、headless vs 桥接

```powershell
# headless：自己开一个无窗口引擎
.\WordCraft\wordcraft-cli.exe mcp

# 桥接：驱动你已经打开的 GUI（能看到你的改动、能截图点击）
.\WordCraft\WordCraft.exe --control 7981
.\WordCraft\wordcraft-cli.exe mcp --connect 127.0.0.1:7981
```

桥接的代价：**不能再传 automation root**（会报错），且受 GUI 当前状态影响（有哪些文档打开、光标在哪）。
