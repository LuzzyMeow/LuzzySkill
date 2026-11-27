# luzzy-craft

> **Craft 七件套的便携工作区 + Agent 技能。**
> 一个仓库装下：7 款开源创作软件的官方便携版、7 个上游源码仓（带 `.git`）、
> 以及一份告诉 Agent「怎么用、怎么接、怎么升」的 `SKILL.md`。整个文件夹可复制、可分享、可换机。

## 这是什么

[storytold](https://github.com/storytold)（ArtCraft 团队）用 Rust 写了一套离线、本地、开源的创作软件，
每款都自带 GUI + `*-cli.exe` + `mcp` 子命令（可被 AI Agent 直接驱动）：

| 工具 | 版本 | 干什么 | 对应传统软件 |
|---|---|---|---|
| **PhotoCraft** | 0.23.1 | 图片编辑：图层、蒙版、调整图层、图层样式、文字、矢量、画笔，原生读写 PSD | Photoshop |
| **PdfCraft** | 0.21.1 | PDF 工作台：阅读、批注、页面组织、合并拆分、加密签名、表单、OCR | Acrobat |
| **FilmCraft** | 0.20.1 | 非线性视频剪辑：多轨时间线、调色、特效、字幕、音频、渲染导出 | Premiere |
| **SoundCraft** | 0.20.1 | 数字音频工作站：多轨录音、混音台、插件、MIDI、自动化、bounce | Pro Tools |
| **WordCraft** | 0.18.1 | 文字处理：样式、修订、批注、邮件合并，原生读写 `.docx` | Word |
| **GridCraft** | 0.19.1 | 电子表格：公式引擎、条件格式、图表、数据透视，原生读写 `.xlsx` | Excel |
| **DeckCraft** | 0.18.1 | 演示文稿：母版、版式、图表、转场动画，原生读写 `.pptx` | PowerPoint |

全部 MIT OR Apache-2.0，exe 带 Authenticode 签名（Learning Machines Inc），离线、无账号、无遥测。

## 目录结构

```
luzzy-craft/
├── SKILL.md                  ← Agent 入口：路由 + 调用方式 + 登记/升级流程 + 硬规则
├── README.md                 ← 本文件（给人看）
├── PATHS.md                  ← 路径变量与迁移说明（原 Tool\PATHS.md）
├── UPSTREAM-README.md        ← 原 Tool\README.md：安装来源 / SHA-256 / MCP 验证 / 历次升级记录
├── .gitignore                ← 忽略大二进制、个人数据与构建产物
├── references/               ← 按需查阅的详细文档
│   ├── 00-index.md           ← 总索引：想干什么 → 读哪个文件
│   ├── 01-tools.md           ← 7 款工具能力与边界
│   ├── 02-cli.md             ← 命令行：设计哲学、子命令、参数约定
│   ├── 03-mcp.md             ← MCP：启动命令、目录约束、工具清单、桥接、客户端配置
│   ├── 04-workflows.md       ← 端到端配方（文档/表格/演示/图像/音视频），均已实跑
│   ├── 05-updating.md        ← 二进制升级 + 源码更新 + 回滚
│   ├── 06-troubleshooting.md ← 排障
│   └── 07-distribution.md    ← 传播：打包、换机、新机器上手
├── PhotoCraft/  PdfCraft/  FilmCraft/  SoundCraft/  WordCraft/  GridCraft/  DeckCraft/
│                             ← 官方便携版二进制（原样，未改动）
├── ArtCraft-Workspace/       ← PhotoCraft 授权给 Agent 的读写沙箱
├── _update/                  ← 旧版备份、MCP 握手脚本、magpie 配置备份
└── vendor/upstream/          ← 7 个上游源码仓的浅克隆（各带 .git）
    ├── photocraft/ pdfcraft/ filmcraft/ soundcraft/
    └── wordcraft/ gridcraft/ deckcraft/
```

## 二进制与源码的关系（重要）

| | 用什么 | 会被源码更新影响吗 |
|---|---|---|
| **实际运行的程序** | `WordCraft\wordcraft-cli.exe` 等**官方 release 二进制** | 不会 |
| **参考与查文档** | `vendor/upstream/<tool>/` 源码仓 | — |

**看到源码仓出现，不等于换成了源码编译版。** 跑的还是同一批 exe，字节未改；
源码只用来查 `docs/`、查命令定义、将来真要自己改时用。本机没有 Rust 工具链也不需要。

## 快速开始

```powershell
cd D:\.Luzzy\Tool\.skills\luzzy-craft

# 开 GUI
.\WordCraft\WordCraft.exe

# 命令行干活
.\GridCraft\gridcraft-cli.exe eval "=SUM(1,2,3)"
.\WordCraft\wordcraft-cli.exe convert 报告.docx 报告.pdf

# 启动 MCP 服务器（给任意 MCP 客户端用）
.\DeckCraft\deckcraft-cli.exe mcp

# 看某工具的全部命令
.\GridCraft\gridcraft-cli.exe commands --search chart
```

## MCP 与升级

这两件事**不提供一键脚本**——它们是 `SKILL.md` 里的流程，由 Agent（或你自己）读文档后逐步执行并核对：

- **登记 / 换机 / 修路径** → `SKILL.md` §5（magpie 的 `rm` + `add` + `sync`，含备份与验证）
- **升级二进制 / 跟上游源码** → `SKILL.md` §6（下载 → 双源 SHA-256 校验 → 备份 → 替换 → 冒烟）

> PhotoCraft 是唯一必须显式授权根目录的：读写都限定在 `ArtCraft-Workspace/`，且路径要用正斜杠 `/`。

142 个 MCP 工具清单见 `references/03-mcp.md`。

## 贡献与许可

- 二进制与源码的上游许可各自保留：各工具目录内 `LICENSE-APACHE` / `LICENSE-MIT` / `NOTICE` / `OFL-*.txt`，
  源码仓内另有完整许可证与 `ATTRIBUTION.md`。**分发时不要删任何 LICENSE / NOTICE。**
- 本工作区的胶水层（`SKILL.md`、`README.md`、`references/`）用 MIT。
- 上游仓库的 `AGENTS.md` 是给「改源码的人」的贡献规则，已改名为 `AGENTS.upstream.md`，
  内容一字未改，避免它们的指令越界影响本工作区。
