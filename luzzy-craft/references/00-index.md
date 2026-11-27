# 00 · 总索引

> 想知道「这事该怎么做 / 这个参数在哪」时，先在这里定位，再读具体文件。
> 上游权威细节永远优先：`vendor/upstream/<tool>/docs/*.md`。

## 一、按任务找

| 我想…… | 先读 | 关键命令/工具 |
|---|---|---|
| 生成一份 Word 文档并导出 PDF | [04-workflows](04-workflows.md#word-docx) | `wordcraft-cli run --script` / MCP `new_document`+`type_text`+`save_document` |
| 建一个带公式和图表的表 | [04-workflows](04-workflows.md#excel-xlsx) | `gridcraft-cli run --cmd` / MCP `execute` |
| 做一份演示并渲染预览 | [04-workflows](04-workflows.md#ppt-pptx) | `deckcraft-cli run` / `render` |
| 合并/拆分/OCR PDF | [04-workflows](04-workflows.md#pdf) | `pdfcraft-cli combine/split/text/batch` |
| 转图片格式、导出图层 | [04-workflows](04-workflows.md#image) | `photocraft-cli convert/run` |
| 剪一段视频、加字幕、导出 | [04-workflows](04-workflows.md#video) | `filmcraft-cli exec/export` |
| 混音、bounce 音频 | [04-workflows](04-workflows.md#audio) | `soundcraft-cli run --bounce` |
| 查某个命令的 id 和参数 | [02-cli](02-cli.md#发现命令) | `*-cli.exe commands` / `describe` |
| 让 Agent 直接操作这些软件 | [03-mcp](03-mcp.md) | `*-cli.exe mcp` |
| 配置/修复 MCP 客户端 | [03-mcp](03-mcp.md#八客户端配置) · [SKILL §5](../SKILL.md) | `magpie library mcp show/rm/add/sync` |
| 让 Agent 操作正在运行的窗口 | [03-mcp](03-mcp.md#桥接) | `--connect` / `--bridge` / `--control` |
| 升级工具到上游最新版 | [05-updating](05-updating.md) · [SKILL §6](../SKILL.md) | 下载 release → 校验 → 备份 → 替换 |
| 更新上游源码仓 | [05-updating](05-updating.md#四更新上游源码仓) | `git fetch --depth 1` + `reset --hard origin/HEAD` |
| 回滚到旧版本 | [05-updating](05-updating.md#回滚) | `_update\old\` |
| 报错 / 打不开 / 路径被拒 | [06-troubleshooting](06-troubleshooting.md) | — |
| 打包给别人 / 换电脑 | [07-distribution](07-distribution.md) | `.gitignore` + 重新登记 MCP |

## 二、按工具找

| 工具 | 能力与边界 | 上游文档入口 |
|---|---|---|
| PhotoCraft | [01-tools](01-tools.md#photocraft) | `vendor/upstream/photocraft/docs/control-protocol.md`、`docs/atn.md` |
| PdfCraft | [01-tools](01-tools.md#pdfcraft) | `vendor/upstream/pdfcraft/docs/cli-batch.md`、`docs/editing-existing-text.md` |
| FilmCraft | [01-tools](01-tools.md#filmcraft) | `vendor/upstream/filmcraft/docs/agents.md`、`docs/captions.md`、`docs/graphics.md` |
| SoundCraft | [01-tools](01-tools.md#soundcraft) | `vendor/upstream/soundcraft/docs/cli.md`、`docs/plugin-parity.md` |
| WordCraft | [01-tools](01-tools.md#wordcraft) | `vendor/upstream/wordcraft/docs/mcp.md` |
| GridCraft | [01-tools](01-tools.md#gridcraft) | `vendor/upstream/gridcraft/docs/cli.md`、`docs/macros.md` |
| DeckCraft | [01-tools](01-tools.md#deckcraft) | `vendor/upstream/deckcraft/docs/mcp.md` |

## 三、按文件找

| 文件 | 内容 |
|---|---|
| `SKILL.md` | Agent 入口：路由、三通道、铁律、十条命令、MCP 速查 |
| `README.md` | 给人看的：这是什么、目录结构、快速开始 |
| `PATHS.md` | 路径占位符与迁移检查（原 `Tool\PATHS.md`） |
| `UPSTREAM-README.md` | 原 `Tool\README.md`：安装来源、SHA-256、历次升级记录、MCP 验证记录 |
| `references/01-tools.md` | 7 款工具能力矩阵与已知边界 |
| `references/02-cli.md` | CLI 设计哲学、子命令表、参数约定、脚本写法 |
| `references/03-mcp.md` | MCP 启动、约束、工具分层、桥接、客户端配置、142 工具分布 |
| `references/04-workflows.md` | 端到端配方（含可直接跑的脚本） |
| `references/05-updating.md` | 二进制升级 + 源码更新 + 回滚 |
| `references/06-troubleshooting.md` | 症状 → 原因 → 处理 |
| `references/07-distribution.md` | 传播与换机 |
| `_update/mcp_handshake.py` | 不依赖客户端的 MCP 握手验证（`initialize` + `tools/list`） |
| `_update/mcp_call.py` | 按 JSON 规格发一串 `tools/call` |
| `_update/mcp_schema.py` | 查某个服务的工具参数 schema |
| `_update/magpie-backup/` | magpie 配置备份（重登记前先复制一份到这里） |

## 四、快速判断该用哪款

```
要处理的文件是什么？
├─ .docx / 文字排版 / 修订批注 → WordCraft
├─ .xlsx / 公式 / 表格 / 图表 → GridCraft
├─ .pptx / 幻灯片 / 演示 → DeckCraft
├─ .pdf / 扫描件 / 表单 / 合并拆分 → PdfCraft
├─ 图片 / PSD / 图层 / 蒙版 → PhotoCraft
├─ 视频 / 时间线 / 字幕 / 剪辑 → FilmCraft
├─ 音频 / 录音 / 混音 / 插件 → SoundCraft
└─ 跨多款（如"做份带图表的报告再导 PDF"）→ 先用 WordCraft 写、GridCraft 出数据、PdfCraft 收尾
```

## 五、最小知识

- 每款都有 `*-cli.exe`（无窗口）和 `<Tool>.exe`（GUI），功能同源，共享同一个引擎。
- 所有功能都是「命令 id + JSON 参数」；CLI 的 `run --cmd`、MCP 的 `execute`、控制协议都是同一个命令表。
- 只有 PhotoCraft 强制沙箱（`ArtCraft-Workspace/`，正斜杠）。
- 只有 PdfCraft 建议加 `--compact`（否则 208 个工具淹掉上下文）。
- 二进制与源码是两套独立的更新源，互不影响。
