# 06 · 排障

> 按症状查。每条都给了"先确认什么"。别一开始就重装。

## 启动与运行

| 症状 | 先确认 | 处理 |
|---|---|---|
| 双击 exe 没反应，或一闪而过 | 命令行跑 `.<Tool>\<tool>.exe --version` | 有输出说明 exe 正常，问题在快捷方式/权限；无输出看事件查看器 |
| 提示缺 `VCRUNTIME140.dll` | `Get-Item C:\Windows\System32\vcruntime140.dll` | 装「Visual C++ 2015–2022 x64 运行库」 |
| 界面卡在启动画面 | 显卡驱动、是否远程桌面 | 用 `--no-gpu` 或 CLI 版本（`*-cli.exe` 无需 GPU 就绪） |
| 中文显示成方块 | — | 程序设置里切字体（微软雅黑）；或确认系统有 CJK 字体 |
| 提示 macOS 才是原版 | — | 这是 Windows 便携版，功能对齐以发布说明为准 |

**通用兜底**：GUI 出问题就用 `*-cli.exe`——它跑同一个引擎，不需要窗口。

## 路径与权限

| 症状 | 原因 | 处理 |
|---|---|---|
| `automation filesystem access is not granted: write authority is absent` | PhotoCraft 没给写根（其他工具给了读根但没给写根也一样） | 加 `--automation-write-root <DIR>` |
| `alternate separators are not allowed` | PhotoCraft 用了 `\` | 全部改 `/` |
| `automation path rejected: outside the write root …` | 路径不在授权根内 | 把文件搬进根目录，或把根扩到它 |
| `automation root … does not exist` / 服务器直接退出 | 根目录不存在 | 建目录，或修正拼写 |
| 写入目标被拒但看着在根内 | 根内某层是指向根外的符号链接 | 用真实路径，别用链接 |
| 保存后 `%APPDATA%` 里出现了设置 | 便携标记丢了 | 在工具目录放一个空 `portable.txt` |

## MCP

| 症状 | 先确认 | 处理 |
|---|---|---|
| 客户端连不上 / 工具列表为空 | `python _update\mcp_handshake.py "<exe>" mcp` | 能握手 → 客户端配置问题；不能 → 二进制/参数问题 |
| 工具调用报"路径不存在" | `magpie library mcp show <name>` 看 command | 指向旧位置 → 按 `SKILL.md` §5 `rm` + `add` 重登记 |
| 上下文被工具列表吃满 | 哪个服务工具最多 | PdfCraft 加 `--compact` |
| `unknown argument "x" (expected: …)` | — | 按报错里列出的名字改；`list_commands`/`tool_search` 看完整 schema |
| `no open document with id N`（PdfCraft `run`） | 是不是分多次 `run` | 一次进程内跑 → 用 `--script` |
| `outcome unknown`（桥接） | — | **不要重放**；先 `inspect` 确认是否已生效 |
| 桥接报 root 不能与 connect 同时用 | — | headless 和桥接是两种模式，二选一 |
| 改了文件但读回还是旧的 | 有没有 `save` | 调 `save_document`/`save_workbook`/`file.save` |
| magpie 里看到旧路径 | `magpie library mcp show <name>` | 脚本 `rm`+`add` 更新；`set` 改不了 command/args |

## 命令与参数

| 症状 | 原因 | 处理 |
|---|---|---|
| `--new: invalid parameters for file.new: mode must be rgb, gray, grayscale, cmyk or lab` | PhotoCraft 不接受 `rgb8` | 用 `rgb` |
| PowerShell 把 JSON 拆散了 | 引号用法 | 外层单引号、内层双引号：`--cmd 'cell.set={"cell":"A1"}'` |
| 命令跑完没保存 | 只 `--cmd` 没 `--out`/`--save` | 加输出 |
| 两个 `--save` 只写了一个 | WordCraft 只认最后一个 | 用 `file.saveAs` + `file.exportPdf`，或 `--script` 的 `save` 数组 |
| `select.text` 没删掉内容 | 它只移动选区 | 配 `text.delete` 再插入 |
| `review.trackChanges` 把修订关了 | 不给 `value` 就是切换 | 显式 `{"value":true}` |
| FilmCraft `exec` 改了东西但下次没了 | `exec` 每次是独立会话 | 加 `--project <p.fcproj> --save`/`--save-as`，或多步用 `run script.jsonl` |
| GridCraft 导入 .xls 后图表没了 | 只导入数据 | 转 `.xlsx` 另存；图表需重建 |
| GridCraft 数字变成日期 | `range.setValues` 默认按 en-US 类型推断 | `parse:false` |

## 输出质量

| 症状 | 原因 | 处理 |
|---|---|---|
| WordCraft `--strict` 退出 3 且没写文件 | 有字符画不出或图片缺失/无法解码 | 看 stderr 的 JSON 报告；换字体或补图 |
| PPT 导 PDF 后版式变 | `.deckcraft` → `.pptx` 往返受特性限制 | 直接从 `.deckcraft` 导 PDF；别绕 pptx |
| 视频导出有占位黑帧 | 素材离线 | 重新链接素材；或 `--allow-offline` 明确接受 |
| 导出音频有咔嗒声 | 边界未淡化/位深转换 | 用 `fade`/交叉淡化；bounce 时选 24bit + dither |
| PDF 涂黑后还能复制原文 | 只画了黑框 | `redact_apply` 真正涂黑；`audit` 检查 |
| 渲染图太大导致 MCP 报错 | DeckCraft 单帧 16 MiB 上限 | 降 `--scale` 或渲染到文件 |

## 性能

| 症状 | 处理 |
|---|---|
| PSD/PSB 打不开，提示内存 | 别用 `--approve-high-memory` 硬顶；改用分层导出、裁剪后处理 |
| 视频导出慢 | `export --scale 0.5` 预览；正式导出再全分辨率；`--gpu-rendering auto` |
| MCP 大图来回传输慢 | 用 `render_to_file` 落盘再看，或降 dpi/scale |
| 批量慢 | 用 CLI `batch`/`--script` 一次进程跑完，别反复起进程 |

## 诊断命令速查

```powershell
# 版本 + 签名
.\WordCraft\wordcraft-cli.exe --version
(Get-AuthenticodeSignature .\WordCraft\WordCraft.exe).Status

# MCP 握手 + 工具数
python _update\mcp_handshake.py ".\WordCraft\wordcraft-cli.exe" mcp

# 命令是否存在
.\GridCraft\gridcraft-cli.exe commands --search chart
.\FilmCraft\filmcraft-cli.exe describe file.newSequence

# 文件结构
.\PhotoCraft\photocraft-cli.exe info x.psd
.\PdfCraft\pdfcraft-cli.exe info x.pdf
.\GridCraft\gridcraft-cli.exe info x.xlsx
.\DeckCraft\deckcraft-cli.exe info x.pptx

# 完整性/保真
.\GridCraft\gridcraft-cli.exe check x.xlsx
.\PdfCraft\pdfcraft-cli.exe check .
.\PdfCraft\pdfcraft-cli.exe audit x.pdf

# 7 个服务的登记位置
foreach ($n in 'photocraft','pdfcraft','filmcraft','soundcraft','wordcraft','gridcraft','deckcraft') {
  '{0,-11} {1}' -f $n, (& D:\magpie\magpie.exe library mcp show $n | Out-String | ConvertFrom-Json).command
}
```

## 日志位置

| 来源 | 位置 |
|---|---|
| magpie | `%LOCALAPPDATA%\magpie\logs\app.log` |
| FilmCraft | `FilmCraft\data\Logs\filmcraft.log`（便携） |
| PdfCraft | `PdfCraft\PdfCraftData\`（设置、日志、自动保存） |
| PhotoCraft | `PhotoCraft\PhotoCraftData\` |
| SoundCraft | `SoundCraft\SoundCraftData\` |
| WordCraft/GridCraft/DeckCraft | `%APPDATA%\<ToolName>\` |

## 升级后出问题

```powershell
# 1) 确认是不是新版本的锅
.\<Tool>\<tool>-cli.exe --version

# 2) 回滚
Move-Item .\<Tool> ".\_update\old\<Tool>-broken"
Move-Item ".\_update\old\<Tool>-<旧版本>" .\<Tool>

# 3) 记录：版本、命令、报错全文
```

报 upstream issue 时需要：版本号、命令或 MCP 调用、完整报错、输入文件特征（大小/页数/编码）。
