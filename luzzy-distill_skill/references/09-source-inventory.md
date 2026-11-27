# 09 · 收录结构与文件映射

> 本文件用于导航：每个上游的完整文本在哪里、可运行代码在哪里、整合层自己新增了什么。
> 版本号、commit、许可证与版权归属统一登记在根目录 [`../notice-source.md`](../notice-source.md)，正文不再重复。

## 1 · 七套路线与目录的对应

| 路线 | 可读的完整方法论 | 可运行引擎 |
|---|---|---|
| Mode A · 文档蒸馏 | `references/upstream/book-to-skill/` | `vendor/book-to-skill/` |
| Mode B · 人物/主题蒸馏 | `references/upstream/nuwa-skill/` | `vendor/nuwa-skill/` |
| Mode C · 方法论蒸馏 | `references/upstream/cangjie-skill/` | `vendor/cangjie-skill/` |
| Mode D · 混合蒸馏 | 组合 A + B + C | 组合 A + B + C |
| Mode E · 技能创建 | `references/upstream/skill-creator/` + `references/upstream/superpowers/skills/writing-skills/` | `references/upstream/skill-creator/scripts/` |
| Mode F · 技能提取 | `references/upstream/nuwa-skill/references/extraction-framework.md` 等 + `examples/` 15 份成品 | `vendor/nuwa-skill/scripts/` |
| Mode G · 多技能合并 | `references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/` + `.../hermes-skill-audit/` | `.../hermes-skill-consolidate/scripts/` |
| 跨仓知识图谱（可选增强） | `vendor/graphify/docs/`、`vendor/graphify/ARCHITECTURE.md` | `vendor/graphify/graphify/` |

两套目录是**刻意并存**，不是冗余：

- `references/upstream/`：给人/Agent 读的完整方法论文本，执行时按需查阅。
- `vendor/`：可直接运行的代码，用于抽取、质检、编译、校验。
- 两者都保留各自的 LICENSE 与来源说明。

## 2 · Mode A · book-to-skill

可读文本：

- `SKILL.md` — 路线主体
- `README.md`、`README.zh-CN.md` — 安装与使用
- `CHANGELOG.md` — 版本变更
- `docs/how-it-works.md` — 工作原理
- `docs/architecture.md` — 架构
- `docs/usage.md` — 用法
- `docs/install.md` — 安装
- `docs/faq.md` — 常见问题
- `docs/performance.md` — 性能

可运行代码 `vendor/book-to-skill/`：

- `book_to_skill/` Python 包：`cli.py`、`config.py`、`dependencies.py`、`exceptions.py`、`sanitize.py`、`utils.py`、`pdf_inspector_integration.py`
- `book_to_skill/parsers/`：`pdf`、`epub`、`docx`、`html`、`rtf`、`text`、`calibre`
- `scripts/extract.py` — 抽取入口
- `tools/validate_skill.py` — 产物校验
- `tools/scan_generated_skill.py` — 生成物风险扫描

## 3 · Mode B · nuwa-skill

可读文本：

- `SKILL.md` — 路线主体（六步流程）
- `README.md`、`README_EN.md`、`README_ES.md`、`README_JA.md`、`README_KO.md` — 说明（多语言）
- `COMMUNITY.md`、`CONTRIBUTING.md`、`x-thread-en.md` — 社区与作者阐述
- `references/diagnose-playbook.md` — 模糊需求诊断分支
- `references/research-playbook.md` — 六路调研
- `references/extraction-framework.md` — 提炼框架
- `references/skill-template.md` — 人物 Skill 骨架
- `references/validation-playbook.md` — 三重验证与封存题
- `references/fidelity-scorecard.md` — 保真度评分表
- `references/special-cases.md` — 特殊情形
- `references/about-author.md` — 作者自述（方法论背景）

**成品范例 `examples/`（15 个，共 191 文件）**——Mode F 的实际产物，可直接当模板读：

| 目录 | 文件数 | 说明 |
|---|---|---|
| `munger-perspective/` | 25 | 最完整，含大量案例卡 |
| `steve-jobs-perspective/` | 26 | 含完整调研底稿 |
| `mrbeast-perspective/` | 11 | 内容型人物 |
| `x-mastery-mentor/` | 13 | **主题技能**（非人物），展示主题变体结构 |
| `trump-perspective/` | 8 | 争议型人物，含批评材料 |
| `elon-musk-perspective/` | 6 | 中文调研底稿 |
| `feynman-perspective/` | 8 | 表达风格侧重 |
| `paul-graham-perspective/` | 8 | 写作型人物 |
| `taleb-perspective/` | 8 | 反脆弱主题交叉 |
| `andrej-karpathy-perspective/` | 8 | 技术型人物 |
| `ilya-sutskever-perspective/` | 8 | 技术型人物 |
| `naval-perspective/` | 6 | 格言体 |
| `sun-yuchen-perspective/` | 9 | 中文人物 |
| `zhang-yiming-perspective/` | 8 | 中文人物 |
| `zhangxuefeng-perspective/` | 8 | 中文人物 |

每个成品都含：`SKILL.md`、`FIDELITY.md`、`references/`（调研底稿 / 案例库 / 原话库）。

可运行代码 `vendor/nuwa-skill/scripts/`：

- `merge_research.py` — 合并六路底稿
- `quality_check.py` — 质量闸门
- `download_subtitles.sh`、`srt_to_transcript.py` — 视频转写链路

## 4 · Mode C · cangjie-skill

可读文本：

- `SKILL.md` — 路线主体
- `README.md`、`README.zh-CN.md`、`CHANGELOG.md`
- `methodology/00-overview.md` — 总览
- `methodology/01-stage0-adler.md` — Adler 四步
- `methodology/02-stage1-parallel-extract.md` — 并行提取
- `methodology/03-stage1.5-triple-verify.md` — 三重验证
- `methodology/03b-stage1.6-promotion-gate.md` — 晋级门
- `methodology/04-stage2-ria-plus.md` — RIA++ 六段卡
- `methodology/05-stage3-zettelkasten.md` — Zettelkasten 链接
- `methodology/06-stage4-pressure-test.md` — 压测
- `methodology/07-stage5-deliver.md` — 交付
- `extractors/` — `framework`、`principle`、`case`、`counter-example`、`glossary` 五个提取器
- `templates/` — `BOOK_OVERVIEW`、`DIGEST`、`INDEX`、`SKILL`、`test-prompts`
- `schemas/` — 能力包、能力、变更集、依赖图、评测集、失败案例、输出决策、注册表、来源清单
- `schemas/contracts/` — `chunk`、`source-document`

可运行代码 `vendor/cangjie-skill/scripts/`：

- `cangjie.py` — CLI 入口
- `compile_pack.py`、`compile_single.py`、`select_output_strategy.py` — 编译
- `build_chunks.py`、`build_index.py` — 分块与索引
- `run_trigger_evals.py`、`run_output_evals.py`、`benchmark.py` — 评测
- `apply_skill_patch.py`、`repair_flow.py`、`update_flow.py`、`impact_analysis.py`、`diff_sources.py` — 维护
- `validate_skill_pack.py` — 产物校验
- `count_tokens.py`、`generate_star_history.py`、`cangjie_common.py` — 辅助

> **去重说明：**`vendor/cangjie-skill/` 只保留 `scripts/`、`schemas/`、`LICENSE` 与 `DEDUP.md`。
> 与之对应的 `methodology/`（9）、`extractors/`（5）、`templates/`（5）共 19 个文件与
> `references/upstream/cangjie-skill/` 下同名文件逐字节相同，已删除副本。
> `cangjie.py` 只按路径读取 `schemas/`，因此删除不影响运行（`doctor: PASS` 已实测）。
> 恢复方法见 `vendor/cangjie-skill/DEDUP.md`。

## 5 · graphify（跨仓知识图谱引擎）

整体位于 `vendor/graphify/`，按「去重收录结构化知识与代码」的口径整理，完整说明见根目录 `notice-source.md` 第 4–5 节。

| 目录 | 内容 | 何时读 |
|---|---|---|
| `graphify/skill.md`、`graphify/skill-codex.md` | 平台无关与 Codex 专用两份完整操作正文 | 想知道 `/graphify` 每一步怎么做 |
| `graphify/skills/codex/references/` | query / update / exports / add-watch / transcribe / github-and-merge / hooks / extraction-spec | 需要某个子命令的细节 |
| `graphify/*.py` | 引擎：`cli`、`extract`、`build`、`detect`、`dedup`、`cluster`、`analyze`、`export`、`serve`、`watch`、`install`、`cache`、`llm` | 想改行为或排查失败 |
| `graphify/extractors/` | 各语言 AST 抽取与符号解析 | 想加语言或修解析 |
| `graphify/exporters/` | HTML / JSON / GraphML / Cypher 等导出 | 想换可视化或入库 |
| `graphify/always_on/` | 6 份常驻注入块（CLAUDE / AGENTS / GEMINI / VS Code / Kiro / Antigravity） | 想让图谱规则常驻 |
| `docs/how-it-works.md` | 三遍处理流水线、社区检测、置信标签 | 先建立整体模型 |
| `docs/node-summaries-rfc.md` | 节点摘要的设计提案 | 关心可读性设计 |
| `docs/superpowers/` | 增量更新与去重的设计与计划 | 关心增量语义 |
| `ARCHITECTURE.md` | 模块边界与数据流 | 读代码前 |
| `BENCHMARKS.md` | 基准数据 | 评估成本 |
| `worked/` | 5 组真实样例（example / httpx / karpathy-repos / mixed-corpus / rsl-siege-manager）的输入、`graph.json`、`GRAPH_REPORT.md`、`review.md` | 想看真实产物长什么样 |
| `tests/` | 全量测试与多语言 fixtures | 想验证改动 |
| `tools/skillgen/` | 平台正文生成器、fragments、平台清单 | 想改 skill 正文 |

### 与三条蒸馏路线的关系

graphify 不是第四条蒸馏路线，而是**跨文档/跨仓的结构化层**，可挂在 Mode A 或 Mode D 之后：

- 蒸馏前：用它对来源仓库建图，先看结构与社区，再决定拆哪几章。
- 蒸馏后：用它把生成的 skill 与原始资料连成图，便于后续增量更新时定位影响面。
- 代价：代码走本地 AST（免费）；文档、图片、音视频的语义抽取要跑模型，按文件量计时计费。

### 使用前提

- Python 3.10–3.14；`graphify` 未内置于本技能，需另行安装（包名 `graphifyy`）。
- 代码图谱零依赖成本；语义抽取需要模型通道（宿主 subagent 或自配 API key）。
- 本目录是**可直接安装的完整源码**：`pip install ./vendor/graphify` 或 `pip wheel ./vendor/graphify` 均可构建出 `graphifyy-0.9.109`；装好后 `graphify install --platform codex` 会把 skill 写到宿主目录。
- 不想本地装，也可直接 `pip install graphifyy` 取 PyPI 同名同版本包。
- 字节重复的文件（多宿主 replicates、生成器快照）为保证打包可用而**物理保留**，阅读时按 `notice-source.md` 第 5 节列出的 canonical 路径走即可。

## 6 · 整合层新增

以下文件是本技能自己写的，不是上游原文：

| 文件 | 作用 |
|---|---|
| `SKILL.md` | 统一路由 + 7 模式 + 10 阶段 + 质量红线 |
| `README.md` | 对外说明与目录导览 |
| `notice-source.md` | 上游版本、commit、许可证、收录与去重边界 |
| `references/00-routing-matrix.md` | 路线选择 |
| `references/01-unified-pipeline.md` | 统一流水线 |
| `references/02-book-playbook.md` | Mode A 执行手册 |
| `references/03-nuwa-playbook.md` | Mode B 执行手册 |
| `references/04-cangjie-playbook.md` | Mode C 执行手册 |
| `references/05-hybrid-playbook.md` | Mode D 组合 |
| `references/06-quality-gates.md` | 验收与测试 |
| `references/07-templates.md` | 模板库 |
| `references/08-legal-ethics.md` | 版权/隐私/伦理 |
| `references/09-source-inventory.md` | 本文件：收录结构与文件映射 |
| `references/10-troubleshooting.md` | 排障 |
| `references/11-skill-creation-playbook.md` | **Mode E 执行手册：技能创建与评测** |
| `references/12-skill-extraction-playbook.md` | **Mode F 执行手册：增量提取与封存验证** |
| `references/13-skill-merge-playbook.md` | **Mode G 执行手册：合并流程与安全契约** |
| `references/14-index-and-map.md` | **总索引：按意图找文件、文件地图、最短答案** |
| `references/15-merge-record.md` | **2.0.0 合并记录：逐动作、逐校验、未验证项** |
| `scripts/doctor.py` | 环境自检（含 7 个上游的必需文件） |
| `scripts/validate_output.py` | 统一产物校验 |
| `templates/*.md` | 计划书/来源清单/覆盖审计/保真度/复合入口 |
| `vendor/cangjie-skill/DEDUP.md` | 去重说明与恢复方法 |

### 6.1 Mode E / F / G 的上游落点

| 模式 | 整合层文件 | 上游原文 | 可运行代码 |
|---|---|---|---|
| E | `references/11-skill-creation-playbook.md` | `references/upstream/skill-creator/`（18 文件）、`references/upstream/superpowers/skills/writing-skills/`（10 文件） | `references/upstream/skill-creator/scripts/`、`eval-viewer/` |
| F | `references/12-skill-extraction-playbook.md` | `references/upstream/nuwa-skill/references/extraction-framework.md`、`validation-playbook.md`、`examples/`（15 成品） | `vendor/nuwa-skill/scripts/` |
| G | `references/13-skill-merge-playbook.md` | `references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/`（13 文件）、`hermes-skill-audit/`（10 文件） | `.../hermes-skill-consolidate/scripts/` |

## 7 · 更新本技能

1. 重新下载七个上游的最新 release / tarball。
2. 对比正文与方法论的变更。
3. 更新根目录 `notice-source.md` 的版本与 commit。
4. 重跑 `scripts/doctor.py` 与 `scripts/validate_output.py`。
5. 用一组固定测试 prompt 做回归（至少覆盖 A / B / C / E / F / G 各一项）。
6. 保留旧版本快照，便于回滚。

## 8 · 许可证文本位置

- `references/upstream/book-to-skill/LICENSE.md`
- `references/upstream/nuwa-skill/LICENSE`（MIT © 2026 Huashu）
- `references/upstream/cangjie-skill/LICENSE`
- `references/upstream/skill-creator/LICENSE.txt`
- `references/upstream/superpowers/LICENSE`（MIT）
- `references/upstream/hermes-field-kit/LICENSE`（Apache-2.0）
- `vendor/book-to-skill/LICENSE.md`
- `vendor/nuwa-skill/LICENSE`
- `vendor/cangjie-skill/LICENSE`
- `vendor/graphify/LICENSE`、`vendor/graphify/LICENSE-MIT`、`vendor/graphify/NOTICE`

分发时不要删除这些文件。归属与许可摘要见根目录 [`../notice-source.md`](../notice-source.md)。
