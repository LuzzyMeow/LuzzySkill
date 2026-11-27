# luzzy-ai-write

一个技能，两大部分，共用一份只读归档：

- **Part I · 去 AI 味 / 人味写作**（中英双语）：四条上游合并，覆盖「两种语言 × 两条工作流」。
- **Part II · 学术写作与科研工作流**：九个上游仓库合并，405 个 `SKILL.md`，覆盖论文检索、文献综述、开题/基金、中英文期刊论文、学位论文、引用与 GB/T 7714、审稿回复、图表、PPT/海报、Word 排版、专利，另含 paper-qa 与 thesis-skills 两个可执行工具。

整合层（`SKILL.md`）只做路由、流程、索引与冲突裁决；13 个上游的正文一字未改，原样归档在 `references/upstream/`（**8723 个文件**，SHA-256 校验见 `references/00-manifest.md` 与 `references/02-manifest-academic.md`）。

## Part I · 去 AI 味

| | 直接改写（快） | 检测驱动（慢） |
|---|---|---|
| 英文 | `humanizer` 26 条模式 + `stop-slop` 8 条硬规矩 | 无脚本轨道（用 humanizer 的残留 tells 清单当报告） |
| 中文 | `Humanizer-zh` 31 条模式 | `lieflat-less-ai-tone` 四步：检测 → 改前报告 → 改写 → 复测 |

## Part II · 学术写作与科研工作流

| 仓库 | 定位 | SKILL.md | 许可 |
|---|---|---|---|
| academic-research-skills | 12-agent 论文流水线（研究→写→审→改→定稿） | 5 | CC BY-NC 4.0（禁商用） |
| scientific-agent-skills | 177 个科学技能/数据库封装（英文） | 177 | MIT |
| nature-skills | 24 个 Nature 系工作流（中英双语） | 24 | Apache-2.0 |
| research-paper-writing-skills | ML/CV/NLP 论文逐节写作 | 1 | MIT |
| qinyan-academic-skills | 187 个技能（17 个中文分类；其中 12 个中文原生、1 个支持中文输出、174 个英文） | 187 | MIT |
| cnki-skills | 知网 10 个操作技能 | 10 | MIT（README 声明） |
| scholar-kit | 全生命周期中文助手（检索/矩阵/GB/T 7714/选刊） | 1 | MIT |
| paper-qa | PaperQA2（本地 PDF 带引用问答） | 0（Python 包） | Apache-2.0 |
| thesis-skills | 学位论文检查/修复 CLI（46 模块 + 90 规则） | 0（CLI） | MIT |

学术侧先看 `SKILL.md` **§14 写作类型分类索引**（15 类产出物 + 按阶段/语言/学科三张副表），再看 §15 三条端到端主线。

## 前置条件

| 依赖 | 必需 | 说明 |
|---|---|---|
| Python 3.8+ | 是（Part I 轨道 B；Part II 的 thesis-skills / paper-qa / 校验脚本） | Part I 只用标准库；Windows 必须先设 UTF-8 环境变量 |
| 归档正文 `references/upstream/` | 是 | 已随技能提供，无需另外下载或安装 |
| lieflat 商业授权 | 商业用途必需 | license 为 NOASSERTION，需单独取得授权（见 SKILL.md §9、§20） |
| 作者样本（可选） | 否 | 用户提供自己写过的文本时，其权重高于任何规则清单 |
| 浏览器 MCP + 知网账号 | 仅 cnki-skills 需要 | Chrome DevTools MCP，下载时手动登录 |
| 沁言学术 OpenAPI 凭据 | 仅 qinyan 的 10 个中文原生技能（`沁言学术skills/`）需要 | 无凭据时只能读方法论，不能调用检索/格式化接口 |

## 怎么用

| 你想做的事 | 入口 |
|---|---|
| 给我一段文字，改得像人写的 / 去 AI 味 | `SKILL.md` §3 轨道 A（英文 A3，中文 A4） |
| 检测一下这篇的 AI 味，先给报告别乱改 | `SKILL.md` §4 轨道 B（中文，含脚本命令与停等确认） |
| 看看哪里像 AI 写的，不要改写 | `SKILL.md` §3 A5 审阅档 |
| 四个来源说法打架了怎么办 | `SKILL.md` §6 冲突裁决表（10 项） |
| 写论文 / 找文献 / 查引用 / 学位论文 / 审稿回复 | `SKILL.md` §14 写作类型分类索引 |
| 中文学位论文定稿体检 | `SKILL.md` §15.2 + `references/04-adapters.md` §2 |
| 本地 PDF 库带引用问答 | `SKILL.md` §18.1 + `references/04-adapters.md` §1 |
| 想知道某个上游技能是什么 | `references/03-skill-inventory.md`（405 条全量清单） |
| 想知道某条规则原文长什么样 | `SKILL.md` §5 索引表 → 按行号去 `references/upstream/` 读原文 |

## 目录

```
luzzy-ai-write/
├─ SKILL.md                      整合层：Part I §0–§11 + Part II §12–§22
├─ README.md                     本文件
├─ notice-source.md              13 源署名、许可、改动声明
└─ references/
   ├─ 00-manifest.md             第一批 4 源 56 文件校验清单
   ├─ 01-merge-record.md         合并记录：关系判定、执行动作、验证结果、NOT_RUN
   ├─ 02-manifest-academic.md    第二批 9 源 8667 文件校验清单
   ├─ 03-skill-inventory.md      405 个 SKILL.md 全量清单
   ├─ 04-adapters.md             无 SKILL.md / 需外部环境的仓库怎么跑
   └─ upstream/                  8723 个文件，逐字节原样
```

## 许可

整合层新增文字（`SKILL.md`、`README.md`、`notice-source.md`、`references/01-merge-record.md`、`02-manifest-academic.md`、`03-skill-inventory.md`、`04-adapters.md`）为 MIT。
归档正文版权归各原作者：humanizer / stop-slop / Humanizer-zh / scientific-agent-skills / research-paper-writing-skills / qinyan-academic-skills / scholar-kit / thesis-skills 为 MIT；nature-skills 为 Apache-2.0；paper-qa 为 Apache-2.0；**academic-research-skills 为 CC BY-NC 4.0（禁止商用）**；cnki-skills 的 MIT 仅见 README、仓库无 LICENSE 文件；**lieflat-less-ai-tone 为 NOASSERTION，商业用途需单独取得授权**。详见 `notice-source.md` 与 `SKILL.md` §9（Part I）、§20（Part II）。

## 来源

- blader/humanizer@a32f244（v4.0.0，MIT）
- hardikpandya/stop-slop@8da1f03（MIT）
- op7418/Humanizer-zh@f4518a8（v2，MIT）
- larashero3-dotcom/lieflat-less-ai-tone@fe77df0（v2，NOASSERTION）
- Imbad0202/academic-research-skills@93d472e5（CC BY-NC 4.0）
- K-Dense-AI/scientific-agent-skills@ec59a29a（MIT）
- Yuan1z0825/nature-skills@c6701dbe（Apache-2.0）
- Master-cai/Research-Paper-Writing-Skills@77e7c2c1（MIT）
- LeonChaoX/qinyan-academic-skills@df5a498a（MIT）
- cookjohn/cnki-skills@20d65f66（MIT，README 声明）
- lottshin/scholar-kit@8d866ed1（MIT）
- Future-House/paper-qa@c692d0df（Apache-2.0）
- quzhiii/thesis-skills@e15ccc5b（MIT）

## 未验证（NOT_RUN）

Part I：未做真实稿件盲测与 A/B 对比；未验证任何 AI 检测器通过率；脚本只在 Windows 上跑过；未取得 lieflat 商用授权；未在 Claude Code / Copilot / Codex 等宿主实测加载。
Part II：paper-qa 未安装；cnki-skills 未实测（需 Chrome + 知网账号）；ARS 脚本层依赖未装；未做端到端真实论文；未做查重或 AIGC 检测（无此能力）。详见 `SKILL.md` §11、§22 与 `references/01-merge-record.md`。
