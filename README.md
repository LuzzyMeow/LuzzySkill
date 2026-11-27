<div align="center">

# LuzzySkill

**把日常真正会用到的 Agent Skills，收进一个可以直接克隆的仓库。**

[![Skills](https://img.shields.io/badge/Skills-12-8B5CF6?style=for-the-badge)](#技能详解)
[![Platform](https://img.shields.io/badge/Platform-Windows-0EA5E9?style=for-the-badge&logo=windows11&logoColor=white)](#运行环境)
[![Interface](https://img.shields.io/badge/Interface-CLI%20%C2%B7%20MCP%20%C2%B7%20Knowledge-10B981?style=for-the-badge)](#按任务找技能)
[![Docs](https://img.shields.io/badge/Docs-SKILL.md%20first-F59E0B?style=for-the-badge)](#快速开始)
[![License](https://img.shields.io/badge/License-per--skill-64748B?style=for-the-badge)](#许可与来源)

<sub>个人自用 · 本地优先 · 可直接搬运 · 保留真实依赖与离线资产</sub>

</div>

---

## 这是什么

`LuzzySkill` 不是一个追求“风格统一”的技能商店，而是我在 Windows 上长期使用、整理、验证和维护的一组 Agent Skills。

这里既有可以直接执行的工具型技能，也有强调来源、证据和边界的工作流型技能；既包含 `SKILL.md`、脚本与参考资料，也保留了会让仓库变大的模型权重、便携程序与上游源码快照。

> [!IMPORTANT]
> 仓库根目录就是技能根目录。每个顶层文件夹都是一个独立 Skill，**没有**再嵌套一层 `.skills/`。使用时复制你需要的技能目录即可。

| 你会在这里得到 | 具体体现 |
| --- | --- |
| **真实工作流** | 不只写“怎么想”，还给出命令、脚本、前置条件、失败症状与验证方法 |
| **多来源知识库** | 对经典文档、官方手册、社区实践和实测结果做分层整理，并保留来源记录 |
| **可执行入口** | Python / PowerShell / Node.js / Unity / MCP / CLI 等入口与技能文档配套 |
| **完整离线资产** | 大模型、便携软件、脚本和参考资料不压缩、不裁剪，直接随仓库保留 |
| **明确安全边界** | 本地凭据、Cookie、MCP 密钥备份、私钥库和含实值的示例文档不进入公开仓库 |

> [!NOTE]
> 内部上游和更新方式集中记录在 [`UPSTREAMS.md`](UPSTREAMS.md)。公开仓库不使用 submodule，也不上传任何内层 `.git` 目录。

---

## 技能全景

| 分类 | Skill | 一句话定位 | 关键词 |
| :--- | :--- | :--- | :--- |
| 🧩 Unity / VRChat | [`luzzy-vrchat`](luzzy-vrchat/) | VRChat 模型改模从导入到构建上传的完整知识库 | `Unity` `Modular Avatar` `VRCFury` `PhysBone` `Bake` |
| 🧩 Unity / VRChat | [`luzzy-unity-mcp`](luzzy-unity-mcp/) | 通过 MCP 操作真实 Unity Editor 的 Agent 手册 | `Unity Editor` `MCP for Unity` `C#` `Prefab` `Build` |
| 🎨 创作与办公 | [`luzzy-craft`](luzzy-craft/) | 七款离线创作软件的便携工作区、CLI 与 MCP 接入指南 | `PhotoCraft` `PdfCraft` `FilmCraft` `WordCraft` `MCP` |
| 🎧 音频处理 | [`luzzy-audio_tool`](luzzy-audio_tool/) | 人声修复、分轨、音频 CLI 与混音知识库一体化 | `Vocal Restore` `Demucs` `Roformer` `LUFS` `Mixing` |
| 🖼️ 本地生图 | [`luzzy-comfyui-amd-moss`](luzzy-comfyui-amd-moss/) | AMD Radeon 上部署 ComfyUI 与 MOSS-Image 的实战知识库 | `ComfyUI` `ROCm` `gfx1030` `MOSS-Image` `T2I` |
| ✍️ 写作与研究 | [`luzzy-ai-write`](luzzy-ai-write/) | 去 AI 味写作 + 学术写作与科研工作流的大型整合技能 | `Humanizer` `Academic Writing` `GB/T 7714` `Paper QA` |
| 🔎 搜索与采集 | [`luzzy-anysearch`](luzzy-anysearch/) | 联网搜索、网页正文提取、B站视频与浏览器自动化合集 | `AnySearch` `Bilibili` `Tabbit` `Playwright` `MCP` |
| 🧠 技能工程 | [`luzzy-distill_skill`](luzzy-distill_skill/) | 把资料、方法和已有技能编译成可复用 Agent Skill 的元技能 | `Skill Creator` `Distill` `Eval` `Merge` `Portability` |
| 🌐 远程与网络 | [`luzzy-sakura-frp`](luzzy-sakura-frp/) | SakuraFrp 内网穿透与本地 API 安全公网化 | `frpc` `NAT Traversal` `HTTPS` `OpenAPI` `Magpie` |
| 🖥️ 远程控制 | [`luzzy-uu-remote`](luzzy-uu-remote/) | 用 UU远程 CLI 在另一台 Windows 上执行命令和管理终端 | `UU Remote` `PowerShell` `Terminal` `pywinpty` |
| 🪟 桌面自动化 | [`luzzy-windows-mcp`](luzzy-windows-mcp/) | 让 Agent 通过 UIA 与截图操作 Windows 桌面应用 | `Windows-MCP` `UIA` `Screenshot` `GUI Automation` |
| ☯️ 传统术数 | [`luzzy-suan_gua`](luzzy-suan_gua/) | 梅花易数、大衍筮法与六爻纳甲的可复算占筮工具 | `梅花易数` `六爻` `大衍筮法` `周易` `排盘` |

---

## 按任务找技能

| 我想完成的事 | 建议先看 |
| --- | --- |
| 给 VRChat 模型装衣服、配菜单、调 PhysBone、排查穿模或上传失败 | [`luzzy-vrchat`](luzzy-vrchat/) |
| 让 Agent 直接读取和修改 Unity 场景、脚本、Prefab、包与构建 | [`luzzy-unity-mcp`](luzzy-unity-mcp/) |
| 做 Word / Excel / PPT / PDF / 图片 / 音频 / 视频，并尽量走本地与原生格式 | [`luzzy-craft`](luzzy-craft/) |
| 修复人声干声、去底噪混响、补带宽、分轨或查询混音知识 | [`luzzy-audio_tool`](luzzy-audio_tool/) |
| 在 RX 6800 XT 等 AMD 显卡上运行 ComfyUI、MOSS-Image 或排查 ROCm | [`luzzy-comfyui-amd-moss`](luzzy-comfyui-amd-moss/) |
| 去 AI 味、润色论文、查文献、做综述、处理引用格式或准备投稿 | [`luzzy-ai-write`](luzzy-ai-write/) |
| 查网页、抽取正文、研究 B站视频、下载字幕/评论/封面，或驱动真实浏览器 | [`luzzy-anysearch`](luzzy-anysearch/) |
| 把一本书、一套方法、一个人或几个旧 Skill 变成新的可调用技能 | [`luzzy-distill_skill`](luzzy-distill_skill/) |
| 把本地服务安全暴露到公网，配置 frpc、域名、HTTPS 或 systemd | [`luzzy-sakura-frp`](luzzy-sakura-frp/) |
| 从一台 Windows 机器远程执行另一台 Windows 机器上的命令 | [`luzzy-uu-remote`](luzzy-uu-remote/) |
| 操作只有 GUI 的 Windows 程序，读取控件、点击、输入或截图验证 | [`luzzy-windows-mcp`](luzzy-windows-mcp/) |
| 起卦、排盘、查卦辞爻辞，或按梅花易数、大衍、六爻体系解卦 | [`luzzy-suan_gua`](luzzy-suan_gua/) |

---

## 技能详解

### 01 · [`luzzy-vrchat`](luzzy-vrchat/)

> **VRChat 模型改模知识库。** 面向 Unity、VRChat SDK 和 Agent 自动化，目标是让“改完”变成“可验证地改对”。

覆盖从零导入 unitypackage 与服装、Modular Avatar 菜单/参数、VRCFury、PhysBone 与头发碰撞、VRCFaceTracking、BlendShape 遮罩、穿模修复、Blender 网格切割、MemoryOptimizer / Avatar Optimizer 压缩、`_Baked` 克隆、无头 Editor 自动化，以及 SDK 构建上传排障。知识库按主题分册组织，包含黑脸、穿模、胸口黑洞、三白眼、菜单丢失、上传失败等根因检查表。

- **工作特点**：强调多角度独立验证；工具调用成功不等于运行时画面正确。
- **适合**：VRChat 项目导入、改模、修复、优化、烘焙、上传前检查与失败复盘。
- **不替代**：通用 Unity 教学、Blender 建模教学或与 VRChat 无关的 C# 问题。
- **入口**：[`SKILL.md`](luzzy-vrchat/SKILL.md) · [`README.md`](luzzy-vrchat/README.md)

### 02 · [`luzzy-unity-mcp`](luzzy-unity-mcp/)

> **通过 MCP 操作真实 Unity Editor。** 资源优先、执行其次、Console 与截图收尾，而不是凭工具返回猜测成功。

面向已经安装 MCP for Unity 的项目，覆盖场景与 GameObject、组件、C# 脚本、资源、Prefab、UI、测试、构建、包管理与编辑器自动化。文档包含 `mcpforunity://` 资源读取、工具组激活、多 Unity 实例、连接排错和自定义 C# MCP 工具补充。

- **工作特点**：先读 Editor 状态与目标对象，再执行变更；重要操作后用 Console、编译状态或截图验证。
- **适合**：让 Agent 进入 Unity 工程做真实编辑与自动化验证。
- **安全边界**：`execute_code` 可在 Editor 内执行 C#；`batch_execute` 不具备事务回滚能力。
- **入口**：[`SKILL.md`](luzzy-unity-mcp/SKILL.md) · [`README.md`](luzzy-unity-mcp/README.md)

### 03 · [`luzzy-craft`](luzzy-craft/)

> **一个可搬走的 Craft 创作工作区。** GUI 给人用，CLI 给脚本用，MCP 给 Agent 用。

包含 PhotoCraft、PdfCraft、FilmCraft、SoundCraft、WordCraft、GridCraft、DeckCraft 七款离线创作软件，覆盖 PSD、PDF、视频、音频、DOCX、XLSX、PPTX 等原生格式的读写与编辑。每款工具都配套 GUI、`*-cli.exe` 和 MCP 入口，并保留官方便携二进制、上游源码快照与升级记录。

- **适合**：本地文档/图片/音视频处理，或让 Agent 通过 MCP 驱动原生创作软件。
- **主要能力**：图层与蒙版、PDF 合并拆分加密签名 OCR、多轨剪辑、混音、Word 样式与批注、Excel 公式与图表、PPT 母版与版式。
- **仓库特点**：体积很大，包含便携程序、模型与上游源码；技能本身完全离线。
- **入口**：[`SKILL.md`](luzzy-craft/SKILL.md) · [`README.md`](luzzy-craft/README.md) · [`PATHS.md`](luzzy-craft/PATHS.md)

### 04 · [`luzzy-audio_tool`](luzzy-audio_tool/)

> **离线音频工作台。** 从“这段干声还能不能救”，到分轨、响度、剪辑和混音知识，一套技能覆盖三种工作深度。

执行面包括 AI 人声修复、离线媒体 CLI 和自动分轨。人声侧覆盖去底噪、去混响、补高频/补带宽、修闷堵与削波；CLI 覆盖 probe/analyze/loudness/transcribe/tts/cut/concat/extract-audio/denoise；分轨侧可按人声、伴奏、卡拉 OK、和声、四轨或六轨任务自动选模型。知识层收录混音/母带、Waves/FabFilter/iZotope 手册、乐理、编曲和电子乐流派资料。

- **适合**：翻唱修复、录音救急、音频分析、批量剪辑、分轨、母带与插件参数查询。
- **自带依赖**：Smule Renaissance Small 权重、ffmpeg、分离模型与参考文档。
- **运行条件**：不同执行面分别需要 Python、PyTorch、torchaudio、scipy 等，详见技能内环境说明。
- **入口**：[`SKILL.md`](luzzy-audio_tool/SKILL.md) · [`README.md`](luzzy-audio_tool/README.md)

### 05 · [`luzzy-comfyui-amd-moss`](luzzy-comfyui-amd-moss/)

> **AMD Radeon 上的 ComfyUI 与 MOSS-Image 实战手册。** 重点不是“能装”，而是把版本、后端、模型和节点对齐到能出图。

围绕 Windows、ROCm、Python venv、`torch[device-gfx1030]`、ComfyUI 便携包与自定义节点建立部署路径，并整理 MOSS-Image 5B 的文生图、布局引导、图像编辑、Color & Depth、Prompt Enhancer、分辨率与显存策略。RX 6800 XT / gfx1030 是文档中的本机实测基线。

- **适合**：AMD 本机 ComfyUI 部署、MOSS-Image 工作流、ROCm 故障排查与版本核对。
- **内容形态**：知识库与操作手册，不包含 ComfyUI 主程序和模型权重本体。
- **重要原则**：升级前对照本地 CLI 参数与官方版本，不直接照抄旧教程。
- **入口**：[`SKILL.md`](luzzy-comfyui-amd-moss/SKILL.md) · [`README.md`](luzzy-comfyui-amd-moss/README.md)

### 06 · [`luzzy-ai-write`](luzzy-ai-write/)

> **一个技能，两条写作主线。** Part I 清理 AI 腔，Part II 把论文和科研工作流拆成可路由的能力库。

Part I 整合中英文“去 AI 味 / 人味写作”方法，包含直接改写与检测驱动两套路线，覆盖长文润色、模板化表达、翻译腔和改写前后对比。Part II 汇总 13 个上游、8723 个归档文件、405 个 `SKILL.md`，覆盖文献检索、综述、开题/基金、中英论文、学位论文、GB/T 7714、审稿回复、图表、PPT/海报、Word 排版和专利等任务。

- **适合**：中英文改稿、论文写作、学术检索、文献管理、引用规范与投稿准备。
- **重要边界**：不承诺通过 AI 检测器，不代替事实核查，也不承诺查重/降重。
- **许可注意**：整合层与上游分别授权；其中部分学术上游为 CC BY-NC 4.0，禁止商用。
- **入口**：[`SKILL.md`](luzzy-ai-write/SKILL.md) · [`README.md`](luzzy-ai-write/README.md) · [`notice-source.md`](luzzy-ai-write/notice-source.md)

### 07 · [`luzzy-anysearch`](luzzy-anysearch/)

> **搜索、抓取、视频和真实浏览器，一个入口解决。** 适合从“查一下”一路走到“把内容取回来并核对”。

第一部分提供 AnySearch 通用搜索、垂直领域检索、批量并行搜索与 URL 正文提取；第二部分提供 B站视频元数据、AI 字幕、评论、排行、下载和 UP 主投稿列表；第三部分通过 Tabbit 的本地 CLI 驱动真实浏览器，支持导航、点击、填写、读取已登录页面与截图。

- **适合**：联网调研、事实核验、网页正文提取、B站内容采集和浏览器交互验证。
- **凭据策略**：仓库不包含本地 `.env`、B站 Cookie 或运行时 Bearer 凭据；按 `.env.example` 自行配置。
- **入口**：[`SKILL.md`](luzzy-anysearch/SKILL.md) · [`README.md`](luzzy-anysearch/README.md) · [`.env.example`](luzzy-anysearch/.env.example)

### 08 · [`luzzy-distill_skill`](luzzy-distill_skill/)

> **把资料编译成能力，而不是压缩成摘要。** 这是一个创建、评测、合并和迁移 Agent Skill 的元技能。

提供七条路线：文档蒸馏、人物/主题蒸馏、方法论蒸馏、混合蒸馏、从零创建技能、从一手材料提取增量，以及多技能合并/拆分/废弃。内置技能创建基线、双跑评测、description 优化、去重、可移植性与上游更新检查流程，并归档多个上游实现供追溯。

- **适合**：读书成 Skill、提取方法论、构建人物视角、整理技能库、合并重叠技能和修触发词。
- **工作产物**：章节库、能力卡、路由入口、案例库、评测用例、来源记录和可移植技能包。
- **入口**：[`SKILL.md`](luzzy-distill_skill/SKILL.md) · [`README.md`](luzzy-distill_skill/README.md)

### 09 · [`luzzy-sakura-frp`](luzzy-sakura-frp/)

> **把本地服务安全地送到公网。** 覆盖 SakuraFrp 的 frpc CLI、Windows 启动器、OpenAPI v4、域名、HTTPS、访问认证与 systemd。

文档从接口选择开始，先判断应使用 CLI、启动器还是 API，再根据 HTTP/HTTPS、TCP 或非 HTTP 流量选择隧道模式。包含 `nyat.app` 免费域名、自动 HTTPS、访问认证、IP 白名单、多隧道、多节点和 Magpie 公网 API 的端到端样例。

- **适合**：内网穿透、端口映射、本地 API 公网化、远程访问与常见 401/403/502 排障。
- **公开版差异**：两份包含实际 Magpie gateway 值的本地示例文档不会进入公开仓库；其余技能文档正常保留。
- **入口**：[`SKILL.md`](luzzy-sakura-frp/SKILL.md) · [`README.md`](luzzy-sakura-frp/README.md)

### 10 · [`luzzy-uu-remote`](luzzy-uu-remote/)

> **从本机控制另一台 Windows。** 把 UU远程的 CLI 与终端能力包装成可脚本化的远程 PowerShell 执行流程。

覆盖设备查询、发起远控、远程执行命令、创建/接管/列出/重命名/结束终端会话，以及云电脑和远程协助。驱动脚本处理了 `term/lterm` 需要交互式 TTY、被控端中文 GBK 乱码、结束标记与退出码回收等实际问题。

- **适合**：远程跑命令、查日志、部署脚本、维护另一台 Windows 设备。
- **运行条件**：Windows 主控端、UU远程在线设备、Python 3.10+ 与 `pywinpty`。
- **安全边界**：只应在已授权设备上执行；远程命令具有与当前登录会话相同的权限。
- **入口**：[`SKILL.md`](luzzy-uu-remote/SKILL.md) · [`README.md`](luzzy-uu-remote/README.md)

### 11 · [`luzzy-windows-mcp`](luzzy-windows-mcp/)

> **让 Agent 看见并操作 Windows 桌面。** 首选 UI Automation，读不到时再走截图视觉闭环。

基于 Windows-MCP，覆盖窗口切换、点击、输入、快捷键、UIA 控件读取、截图查看、文件与注册表操作、PowerShell 执行，以及 ALCOM、VCC、Unity Hub、安装向导等只有 GUI 的任务。文档区分 Windows-MCP 包版本与 FastMCP 框架版本，避免把 `serverInfo.version` 误当成工具版本。

- **适合**：没有 CLI 的桌面软件操作、安装向导、界面状态核对和视觉验证。
- **不处理**：UAC 安全桌面、锁屏、登录界面，以及需要绕过 Windows 完整性级别的提权操作。
- **入口**：[`SKILL.md`](luzzy-windows-mcp/SKILL.md) · [`README.md`](luzzy-windows-mcp/README.md)

### 12 · [`luzzy-suan_gua`](luzzy-suan_gua/)

> **可复算、可回溯的传统术数工具。** 梅花易数、大衍筮法与六爻纳甲分立，共用六十四卦数据，但不混用断法。

包含十二种起卦法、体用互变断卦、八卦类象、三要十应、应期算法、十八类分占和八宫世应纳甲六亲。技能内保留 172 份经校对原文语料、13 个原书占例回归自测，以及起卦、排盘、占问闸门等脚本。所有脚本仅使用 Python 标准库。

- **适合**：起卦、排盘、查卦辞爻辞、学习三套体系的方法差异与回归验证。
- **使用方式**：先过“占问闸门”，再进行起卦与解读；结论可回到原文和脚本结果。
- **入口**：[`SKILL.md`](luzzy-suan_gua/SKILL.md) · [`README.md`](luzzy-suan_gua/README.md) · [`INDEX.md`](luzzy-suan_gua/INDEX.md)

---

## 快速开始

### 1. 安装 Git LFS

仓库保留了模型权重、便携程序和较大的原生工程文件，因此使用 Git LFS。先安装 Git LFS，再克隆：

```powershell
git lfs install
git clone https://github.com/LuzzyMeow/LuzzySkill.git
Set-Location .\LuzzySkill
```

只想要知识文档、不想立即下载大资产时，可以延迟拉取 LFS：

```powershell
$env:GIT_LFS_SKIP_SMUDGE = "1"
git clone https://github.com/LuzzyMeow/LuzzySkill.git
```

### 2. 选择并复制一个技能

每个顶层目录都是完整技能。以 Codex 为例：

```powershell
Copy-Item .\luzzy-vrchat "$HOME\.codex\skills\luzzy-vrchat" -Recurse
```

Claude Code 或其他 Agent 只需把目标目录换成各自的 skills 根目录：

```powershell
Copy-Item .\luzzy-anysearch "$HOME\.claude\skills\luzzy-anysearch" -Recurse
```

### 3. 先读 `SKILL.md`

`SKILL.md` 是 Agent 的主入口，通常包含：

1. 何时使用这个技能；
2. 运行前必须满足的依赖；
3. 任务路由与执行顺序；
4. 失败症状和排错入口；
5. 不应跨越的安全、许可或验证边界。

`README.md` 是给人看的说明，`SKILL.md` 才是 Agent 的执行入口。

需要更新某个技能的上游时，先看 [`UPSTREAMS.md`](UPSTREAMS.md) 和各技能自己的 `notice-source.md`。

---

## 运行环境

这些技能以 **Windows 10/11** 为主要环境，但不是统一技术栈：

| 类型 | 可能需要的环境 |
| --- | --- |
| 文档与知识型 | 无需运行依赖，直接读 `SKILL.md` 与 `references/` |
| Python 工具 | Python 3.8–3.14，按技能声明安装对应包 |
| Node.js / 浏览器自动化 | Node.js 18+、Playwright 或 Tabbit 本地 CLI |
| Unity / VRChat | Unity Editor、VRChat SDK、Modular Avatar、VRCFury 等 |
| MCP | 支持 MCP 的客户端，以及对应本地或远程 MCP Server |
| 音频 / 生图 | PyTorch、ROCm/CUDA/CPU、ffmpeg、模型权重与足够磁盘空间 |
| 远程与网络 | UU远程 / SakuraFrp 账户、frpc、终端或 systemd |

> [!TIP]
> 不要一次复制整个仓库到所有 Agent 的自动加载目录。先按任务选择技能，再阅读该技能的 `SKILL.md`，通常更清晰，也更省上下文。

---

## 目录结构

```text
LuzzySkill/
├── README.md
├── UPSTREAMS.md                    # 上游仓库、快照版本与更新入口
├── .gitattributes                 # Git LFS 规则
├── .gitignore                     # 凭据与本地敏感文件排除规则
├── luzzy-ai-write/
│   ├── SKILL.md
│   ├── README.md
│   ├── notice-source.md
│   └── references/
├── luzzy-anysearch/
├── luzzy-audio_tool/
├── luzzy-comfyui-amd-moss/
├── luzzy-craft/
├── luzzy-distill_skill/
├── luzzy-sakura-frp/
├── luzzy-suan_gua/
├── luzzy-unity-mcp/
├── luzzy-uu-remote/
├── luzzy-vrchat/
└── luzzy-windows-mcp/
```

仓库根目录直接对应技能根目录，不存在额外的 `.skills/` 嵌套层。

---

## 安全与隐私

公开仓库按以下原则处理敏感内容：

- 不提交本地 `.env`；仅保留 `.env.example` 一类模板。
- 不提交 B站 Cookie、会话数据或其他站点登录凭据。
- 不提交含 MCP Token、Authorization 或 clientSecret 的配置备份。
- 不提交私钥库、机器身份或本地密钥文件。
- 不提交包含实际 Magpie gateway 值的示例文档。
- 扫描结果不包含密钥明文；发现项只按文件、规则和行号处理。

> [!WARNING]
> 克隆后请使用你自己的密钥与账号运行。不要把真实 `.env`、Cookie、API Key、设备凭据或签名私钥重新提交到仓库。

---

## 许可与来源

本仓库是个人整合与维护的 Skill 集合，**没有用一个根许可证覆盖所有内容**。每个技能内部的 `LICENSE`、`NOTICE`、`notice-source.md` 和上游说明优先。

| Skill | 许可口径 |
| --- | --- |
| `luzzy-vrchat` | MIT，版权与上游传承见技能内 `LICENSE`、`ACKNOWLEDGEMENTS.md` |
| `luzzy-unity-mcp` | MIT，另有 `notice-source.md` |
| `luzzy-anysearch` | Apache-2.0；合并内容与 vendor 部分另见 `NOTICE` 与目录内说明 |
| `luzzy-craft` | Craft 应用为 MIT OR Apache-2.0；整合说明与各应用 NOTICE 为准 |
| `luzzy-audio_tool` | 整合层 MIT；上游代码、模型与文档为 MIT / Apache-2.0 / BSD-3 / AGPL-3.0 / CC BY-SA 4.0 等混合许可 |
| `luzzy-ai-write` | 整合层 MIT；13 个上游各自授权，含 CC BY-NC 4.0 与 NOASSERTION |
| `luzzy-distill_skill` | 整合层 MIT；上游组件为 MIT / Apache-2.0，详见 `notice-source.md` |
| `luzzy-suan_gua` | CC BY-SA 4.0；原文另有公版与来源说明 |
| `luzzy-uu-remote` | 原创内容 MIT；网易官方资料版权归原作者，仅作离线引用 |
| `luzzy-comfyui-amd-moss` | 以 `notice-source.md` 为准；知识库引用多种上游许可证 |
| `luzzy-sakura-frp` | 以 `notice-source.md` 为准；官方文档与 OpenAPI schema 保留各自版权/许可 |
| `luzzy-windows-mcp` | 以技能内来源记录为准；Windows-MCP 上游为 MIT |

> [!CAUTION]
> 如果要把某个技能用于商业产品、二次分发或打包再发布，请先阅读该技能自己的许可与来源文件。不要默认“整个仓库都是同一种开源许可证”。

---

## 仓库状态

- 这是**个人自用**技能集合，优先服务于我自己的 Windows 工作流，不承诺跨平台一致性。
- 仓库迁移与目录整理不等于每个技能都已在当前机器重新执行过全部验证。
- 各技能文档中的版本、实测结果、未运行项和限制，以该技能自己的记录为准。
- 大型二进制与模型保留原始文件，因此首次克隆可能较慢；Git LFS 只改变传输方式，不改变文件内容。

---

<div align="center">

**LuzzySkill**

<sub>Built for practical agent workflows · Maintained by <a href="https://github.com/LuzzyMeow">LuzzyMeow</a></sub>

</div>
