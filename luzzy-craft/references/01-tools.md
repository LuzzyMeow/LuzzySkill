# 01 · 七款工具：能力与边界

> 官方定位 + 实测边界。版本以各工具 `*-cli.exe --version` 的输出为准；本文按
> PhotoCraft 0.23.1 / PdfCraft 0.21.1 / FilmCraft 0.20.1 / SoundCraft 0.20.1 /
> WordCraft 0.18.1 / GridCraft 0.19.1 / DeckCraft 0.18.1 编写。

所有 7 款共同点：Rust 原生、egui 界面、**完全离线**、无账号、无遥测、便携（不写注册表、无开始菜单项）、
MIT OR Apache-2.0、exe 有 Authenticode 签名。都提供 GUI + `*-cli.exe` + `mcp` 子命令 + 控制端口。

## PhotoCraft

**定位**：Photoshop 的开源净室重实现。

能干什么：
- 图层、图层组、图层蒙版、剪贴蒙版、智能对象（含替换内容）、调整图层、图层样式
- 选区（矩形/套索/魔棒/色彩范围）、羽化、扩展/收缩、内容感知移动与内容感知缩放
- 画笔与笔刷预设、渐变、橡皮、仿制图章、修复、液化、文字（含路径文字）、矢量形状
- 过滤器：模糊/锐化/杂色/风格化/Dehaze 等；Camera Raw 处理
- 文件：`.pcraft`、**原生读写 PSD/PSB**、PNG/JPG/TIFF/WebP/EXR/DPX/Cineon/DDS/GIF 等
- 数据组（Data Sets）导入导出、图层导出、动作（ATN）导入导出、Droplet 批处理

边界与坑：
- **headless MCP 必须显式给 automation root**，否则报 `write authority is absent`。
- **路径分隔符只接受 `/`**，`\` 直接拒。
- PSD/PSB 超大有内存预算，超过要 `--approve-high-memory`；超预算应当改流程而不是硬顶。
- 命令数 ~1000（`photocraft-cli commands | wc -l` ≈ 1009）。
- `--version` 打印后立即退出。

## PdfCraft

**定位**：现代 PDF 阅读器 + 编辑器 + 批处理工具。

能干什么：
- 阅读、批注（含会话式评论）、高亮、涂黑（redaction）
- 页面组织：旋转/删除/重排/插入空白页、合并、拆分、提取
- 加密解密、数字签名、表单（AcroForm）填写与导出、XFA
- 文本提取、页面渲染成图片、OCR（内置离线模型 `models/`，含中英等语言）
- PDF/A、PDF/UA 级别识别；书签树导入导出；3D（U3D/PRC）内容
- 批处理：`batch` 转换/OCR/优化；`check` 健康检查；`audit` 查伪涂黑

边界与坑：
- 命令表 208 个工具 → **MCP 一律加 `--compact`**，否则一次全注册会吃掉大量上下文。
- `--compact` 下先 `tool_search` 找工具名，再 `tool_call` 执行。
- OCR 语言默认 `en`，中文要显式 `--language chi_sim`（以 `--help` 为准）。
- `check` 的 `--dpi 36` 默认是快速粗检，要精检就调高。

## FilmCraft

**定位**：专业级非线性视频编辑器。

能干什么：
- 素材箱、多轨时间线、剪辑/波纹/滚动/滑移编辑、关键帧
- 调色：色轮、曲线、LUT、示波器；代理与预览
- 字幕与标题（含 TTML/SCC/MCC 导出）、图形（形状/文字生成器）
- 音频波形、响度表、声道处理；多机位
- 导出：H.264/HEVC/ProRes/DNxHR/APV/MJPEG/MXF（OP1a/OP-Atom）/PNG/TIFF/BMP/GIF/WAV/AIFF/AAC/MP3
- 交换格式：AAF、EDL、OTIO、FCP7 XML、OMF、ALE

边界与坑：
- `--version` 只打印版本（0.14.0 之后修正了会进界面的行为），脚本里仍建议加超时。
- `export` 默认**等文件写完才返回**；`file.exportMedia` 的 `wait:false` 可异步。
- 素材离线（丢失/不可读）会渲成占位帧并在 `offlineMedia` 里列出，退出码 1；`--allow-offline` 接受。
- MCP 额外有 8 个 **UI 自动化**工具（`ui_screenshot`/`ui_click`/`ui_type`/`ui_drag`/`ui_key`/`ui_inspect`/`ui_elements`/`ui_control`），需要 `--bridge`。
- 命令数 ~718。

## SoundCraft

**定位**：面向录音棚流程的数字音频工作站（DAW）。

能干什么：
- 多轨录音与编辑、剪辑组、fade、交叉淡化
- 混音台：推子、声像、发送、编组、aux、文件夹轨道
- 内置插件 30 个（`soundcraft-cli plugins`）：EQ（1 段/7 段）、压缩/限幅、扩展/门、De-Esser、Maximizer、通道条、
  房间混响、板式混响、Mod Delay、Auto Pan、Chorus、Flanger、Phaser、Ring Mod、
  Saturator、Bit Crusher、Rectifier、Subharmonic、Pitch Shifter、Time Shift、Gain、Trim、Invert、DC Offset Removal
- MIDI 编辑、自动化、离线 bounce（mix / stems / 片段）
- bounce 导出：WAV（含 BWF `bext` 时间码）/AIFF/FLAC，可指定位深与 `normalize`；另有 AAC/MP3、
  分轨 stems、MusicXML

边界与坑：
- 引擎命令用**下划线 id**（`session.new`、`file.import_audio`、`file.bounce_mix`），与其他工具的点分风格不同。
- `plugins` 子命令列全部内置插件 id。
- `bounce` 不给 `--start/--end` 就是整段。
- 命令数 ~483。

## WordCraft

**定位**：现代文字处理器，原生 `.docx`。

能干什么：
- 功能区 + 样式库、页面布局、分节、页眉页脚、脚注尾注、目录、交叉引用
- 表格（含样式与合并）、图片、文本框、SmartArt、图表
- **修订（Track Changes）与批注**、比较文档、文档保护
- 邮件合并（数据源 csv/tsv/txt/xlsx/xlsm/ods）
- 语言包（拼写/断字，75 种语言）、东亚排版（禁则、标点压缩）
- 读写：`.docx`、`.doc`（只读）、`.odt`、`.rtf`、`.html`、`.md`、`.tex`、`.txt`、`.json`、Flat OPC/WordML
- 导出：PDF、PNG（支持 `--markup` 打印批注与修订）

边界与坑：
- **多文档**：`list_documents` 拿 id，工具加 `doc: n` 指定；`view.switchWindows` 切活动文档。
- Agent 改文档时用 `--author "Agent (copyedit)"`，否则修订署名为默认用户。
- `--strict`（PDF/PNG）遇到画不出的字符会**什么都不写**并退出 3，适合当质量闸门。
- 命令数 ~671（`list_commands` 说 270+ 菜单命令，CLI 列的是全量引擎命令）。

## GridCraft

**定位**：高性能电子表格，原生 `.xlsx`。

能干什么：
- 完整公式引擎与函数库（`functions` 子命令可搜）、名称、结构化引用
- 单元格格式、条件格式、数据验证、排序筛选、数据透视、分级显示
- 图表（column/bar/line/pie/doughnut/area/scatter/bubble/radar/combo/histogram/waterfall/funnel/treemap/sunburst/boxWhisker/stock）、迷你图
- 冻结窗格、工作表保护、超链接、批注、复选框
- 读写：`.xlsx`/`.xlsm`；导入 `.xls`（BIFF8）、`.xlsb`、`.ods`、csv/tsv/txt/json
- 导出：`.xlsx`、csv、tsv、json、html、PDF（活动表）
- `eval` 直接算公式、`check` 做计算 oracle 与 XLSX 往返保真度校验

边界与坑：
- **每个工作簿独立窗口**；MCP 用 `list_windows` + `window`/`doc`。
- 导入 `.xls/.xlsb/.ods` 只拿**数据**（值、公式、部分格式），图表与对象不导入；要保住就转 `.xlsx`。
- `.xls`/`.xlsb`/`.ods` **不能写回**，只能另存 `.xlsx`。
- `--sample budget|sales|grades` 可开内置样例，做演示/测试最省事。
- 命令数 ~771。

## DeckCraft

**定位**：演示文稿设计工具，原生 `.pptx`。

能干什么：
- 主题与母版、版式、占位符、节、隐藏幻灯片、自定义放映
- 文本框、形状（含 freeform/合并/连接线）、图片、音视频、表格、图表
- 转场、动画（morph、按父时间节点延迟）、放映（含演讲者视图）
- 导入导出：`.pptx`、`.deckcraft`、PDF（幻灯片/备注页/讲义）、PNG/JPEG、outline、RTF、动画 GIF
- `render` / `render-transition` 把幻灯片或转场帧渲成 PNG

边界与坑：
- `.deckcraft` 是原生格式，`.pptx` 往返会受 PowerPoint 特性限制（见 `docs/file-format-parity.md`）。
- 图像导出是逐页的，页多时注意写根目录与文件名。
- stdio 单帧上限 16 MiB，大图回复要降低 `scale` 或落盘。
- 命令数 ~331。

## 横向对比

| | 命令数 | 原生格式 | headless 需根目录 | 建议 `--compact` | 桥接参数 |
|---|---|---|---|---|---|
| PhotoCraft | ~1009 | `.pcraft`/PSD | **是** | — | `--bridge host:port` |
| PdfCraft | 208 | PDF | 否 | **是** | `--root`/控制端口 |
| FilmCraft | ~718 | `.fcproj` | 否 | — | `--bridge host:port` |
| SoundCraft | ~483 | `.scraft` | 否 | — | `--connect PORT` |
| WordCraft | ~671 | `.docx` | 否 | — | `--connect host:port` |
| GridCraft | ~771 | `.xlsx` | 否 | — | `--connect PORT` |
| DeckCraft | ~331 | `.pptx`/`.deckcraft` | 否 | — | `--connect PORT` |

（"命令数"来自 `*-cli.exe commands` 的行数，随版本变化，仅用于估规模。）
