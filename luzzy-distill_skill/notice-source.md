# 外部来源与许可标注

> 本文件集中登记本技能收录的外部来源、版本、许可证与收录边界。
> 正文知识文件不写作者署名与出处脚注，统一在此追溯。

## 1 · 当前收录清单

字段与 [`references/16-update-and-portability-playbook.md`](references/16-update-and-portability-playbook.md) §1.2 的九字段一一对应；
缺任一字段即 `BLOCKED`，先补齐再谈拉取。

| 上游 | 仓库 URL | 跟踪版本 | 快照 commit | 抓取日期 | 许可证 | 许可义务文件 | 本技能中的位置 | 本地改动 |
|---|---|---|---|---|---|---|---|---|
| book-to-skill | <https://github.com/virgiliojr94/book-to-skill> | 1.4.0 | `e7bb659d3261491c8b28793dcb9102fa64a46c22` | 2026-11-13 | MIT © 2025 virgiliojr94 | `LICENSE.md` | `references/upstream/book-to-skill/`、`vendor/book-to-skill/` | none |
| nuwa-skill | <https://github.com/alchaincyf/nuwa-skill> | 2.0.1 | `73b6f2d048c4b06aafd45fc16026c01b7277fd78` | 2026-11-14 | MIT © 2026 Huashu（花叔） | `LICENSE` | `references/upstream/nuwa-skill/`（含 15 个 examples 与素材）、`vendor/nuwa-skill/` | none |
| cangjie-skill | <https://github.com/kangarooking/cangjie-skill> | 2.5.0 | `a28de55ba881b9928956a55048f743f7a9e3b23e` | 2026-11-13 | MIT © 2026 | `LICENSE` | `references/upstream/cangjie-skill/`、`vendor/cangjie-skill/` | 去重：`vendor/` 下移除 `methodology/`、`extractors/`、`templates/`（见 6.2） |
| graphify | <https://github.com/Graphify-Labs/graphify> | 0.9.109（分支 `v8`） | `d4a5b323ef8501518b82c58a05fe21b35ce24992` | 2026-11-15 | Apache-2.0（含遗留 MIT 部分） | `LICENSE`、`LICENSE-MIT`、`NOTICE` | `vendor/graphify/` | 移除宣传图、多语 README、可再生 `graph.html`（见 §4） |
| skill-creator | not published (local bundle) | not a git snapshot | not a git snapshot | 2026-11-15 | Apache-2.0 | `LICENSE.txt` | `references/upstream/skill-creator/` | none |
| superpowers | <https://github.com/obra/superpowers> | 7.0.2 | `22f0b463e7a5e579904dd6211a520321035526f7` | 2026-11-15 | MIT © 2025 Jesse Vincent | `LICENSE` | `references/upstream/superpowers/` | 仓库根 `AGENTS.md` → `AGENTS.upstream.md` |
| hermes-field-kit | <https://github.com/asimons81/hermes-field-kit> | 0.2.0 | `367f8a35ff4703cec722b0678ad853814032ba7f` | 2026-11-15 | Apache-2.0 | `LICENSE` | `references/upstream/hermes-field-kit/` | 仓库根 `AGENTS.md` → `AGENTS.upstream.md` |

`skill-creator` 是本地随附件，无公开仓库与 git 历史，按剧本 §1.2 记为 `not a git snapshot`；
**它不参与上游拉取**，只参与许可与传播性检查。若日后上游公开发布，补 URL 与 commit 后转为常规上游。

本技能是**快照**，不会自动跟随上游。更新按阶段 10 的 U 组执行（见
[`references/16-update-and-portability-playbook.md`](references/16-update-and-portability-playbook.md)）：

- 「检查上游更新」「帮我更新这个 skill」→ 拉上游 **并行** 搜索同类仓库，出报告。
- 下次更新时，上表每一行都必须复核：URL、跟踪版本、commit、抓取日期、许可证、许可义务文件、本地改动。
- 本地相对上游的改动记在上表「本地改动」列，细节在 §6.2；拉上游前先看它。

## 2 · graphify 的许可义务

graphify 采用 Apache-2.0，分发时必须保留以下文件（均已原样收录在 `vendor/graphify/` 根目录）：

- `LICENSE` — Apache License 2.0 全文
- `LICENSE-MIT` — 重新许可前按 MIT 贡献部分的原始许可
- `NOTICE` — 版权归属与再许可说明

`NOTICE` 原文：

```
Graphify
Copyright 2026 Safi Shamsi and the Graphify contributors.

This product is licensed under the Apache License, Version 2.0 (see LICENSE).

Portions of this software were contributed under the MIT License prior to the
relicensing and remain available under those terms. The original MIT license
text is retained in LICENSE-MIT.
```

## 3 · 本仓库三份上游的收录范围

三份上游均按「完整不删减」收录：`references/upstream/` 放可读的完整方法论文本，`vendor/` 放可运行的脚本与引擎。二者内容有重叠，是刻意保留的两套用途，不是冗余。

### book-to-skill

原样收录（verbatim）：

- `references/upstream/book-to-skill/SKILL.md`
- `references/upstream/book-to-skill/README.md`
- `references/upstream/book-to-skill/README.zh-CN.md`
- `references/upstream/book-to-skill/CHANGELOG.md`
- `references/upstream/book-to-skill/LICENSE.md`
- `references/upstream/book-to-skill/docs/how-it-works.md`
- `references/upstream/book-to-skill/docs/architecture.md`
- `references/upstream/book-to-skill/docs/usage.md`
- `references/upstream/book-to-skill/docs/install.md`
- `references/upstream/book-to-skill/docs/faq.md`
- `references/upstream/book-to-skill/docs/performance.md`

可运行代码（`vendor/book-to-skill/`）：

- `book_to_skill/` Python 包（CLI、utils、sanitize、parsers）
- `vendor/book-to-skill/scripts/extract.py`
- `vendor/book-to-skill/tools/validate_skill.py`
- `vendor/book-to-skill/tools/scan_generated_skill.py`
- `pyproject.toml`、`LICENSE.md`

### nuwa-skill

原样收录（verbatim）：

- `references/upstream/nuwa-skill/SKILL.md`
- `references/upstream/nuwa-skill/README.md`
- `references/upstream/nuwa-skill/README_EN.md`
- `references/upstream/nuwa-skill/LICENSE`
- `references/upstream/nuwa-skill/references/diagnose-playbook.md`
- `references/upstream/nuwa-skill/references/research-playbook.md`
- `references/upstream/nuwa-skill/references/extraction-framework.md`
- `references/upstream/nuwa-skill/references/skill-template.md`
- `references/upstream/nuwa-skill/references/validation-playbook.md`
- `references/upstream/nuwa-skill/references/fidelity-scorecard.md`
- `references/upstream/nuwa-skill/references/special-cases.md`
- `references/upstream/nuwa-skill/references/about-author.md`

**2.0.0 起新增完整收录**（2026-11-15，快照 `73b6f2d`）：

- `README_ES.md`、`README_JA.md`、`README_KO.md`、`COMMUNITY.md`、`CONTRIBUTING.md`、`x-thread-en.md`
- **`examples/` 15 个成品技能**（andrej-karpathy / elon-musk / feynman / ilya-sutskever / mrbeast /
  munger / naval / paul-graham / steve-jobs / sun-yuchen / taleb / trump / zhang-yiming /
  zhangxuefeng / x-mastery-mentor），共 191 文件，含每个技能的 `SKILL.md`、`FIDELITY.md`、
  `references/`（调研底稿、案例库、原话库）
- `assets/`（banner、icon、hero.gif、宣传图）、`promo/`、`cordis.patch.yml`、`package.json`、`.github/`

> 这些示例是「知识 → 技能」最好的落地范例集，且是 Mode F 的实际产物，因此**完整保留**。
> v1.0.0 时曾省略，2.0.0 按要求补齐。

可运行代码（`vendor/nuwa-skill/`）：

- `vendor/nuwa-skill/scripts/merge_research.py`
- `vendor/nuwa-skill/scripts/quality_check.py`
- `vendor/nuwa-skill/scripts/download_subtitles.sh`
- `vendor/nuwa-skill/scripts/srt_to_transcript.py`
- `LICENSE`

### cangjie-skill

原样收录（verbatim）：

- `references/upstream/cangjie-skill/SKILL.md`
- `references/upstream/cangjie-skill/README.md`
- `references/upstream/cangjie-skill/README.zh-CN.md`
- `references/upstream/cangjie-skill/CHANGELOG.md`
- `references/upstream/cangjie-skill/LICENSE`
- `references/upstream/cangjie-skill/methodology/00-overview.md` 至 `07-stage5-deliver.md`（9 份）
- `references/upstream/cangjie-skill/extractors/*.md`（5 份）
- `references/upstream/cangjie-skill/templates/*`（5 份）
- `references/upstream/cangjie-skill/schemas/*.json` 与 `schemas/contracts/*.json`

可运行代码（`vendor/cangjie-skill/`）：

- `scripts/*.py`（cangjie CLI、compile、eval、index 等）
- `schemas/`（运行依赖，`cangjie.py` 按路径读取）
- `LICENSE`
- `DEDUP.md`（去重说明与恢复方法）

> **2.0.0 变更：**`vendor/cangjie-skill/` 下的 `methodology/`、`extractors/`、`templates/`
> 与 `references/upstream/cangjie-skill/` 下同名文件**逐字节相同**，已删除副本（19 个文件），
> 改为指向 canonical 位置。`scripts/` 不按路径读取这些文件，删后 `cangjie.py doctor` 仍 PASS（已实测）。

### skill-creator

来源：本地 `D:\.Luzzy\Tool\.skills\skill-creator`（工作区合并后该目录已删除）。

原样收录（verbatim，18 文件）：

- `SKILL.md`（33168 B）
- `LICENSE.txt`
- `agents/analyzer.md`、`agents/comparator.md`、`agents/grader.md`
- `references/schemas.md`
- `scripts/`：`aggregate_benchmark.py`、`generate_report.py`、`improve_description.py`、
  `package_skill.py`、`quick_validate.py`、`run_eval.py`、`run_loop.py`、`utils.py`、`__init__.py`
- `eval-viewer/generate_review.py`、`eval-viewer/viewer.html`
- `assets/eval_review.html`

排除：`scripts/__pycache__/`（编译缓存，非内容）。

### superpowers

来源：https://github.com/obra/superpowers · `7.0.2` · `22f0b46`（2026-11-03）· MIT

完整收录 236 文件，包括：

- `skills/` 全部 15 个技能：`writing-skills`（核心，16738 B + 8 份 references 含 46KB 最佳实践）、
  `test-driven-development`、`systematic-debugging`、`brainstorming`、`writing-plans`、`executing-plans`、
  `subagent-driven-development`、`dispatching-parallel-agents`、`requesting-code-review`、
  `receiving-code-review`、`verification-before-completion`、`using-git-worktrees`、
  `finishing-a-development-branch`、`using-superpowers`、`diagnosing-superpowers`
- `docs/`（含 `porting-to-a-new-harness.md` 52KB、`testing.md`、`plans/`、`superpowers/specs/` 设计文档）
- 多宿主插件配置：`.claude-plugin/`、`.codex-plugin/`、`.cursor-plugin/`、`.devin-plugin/`、
  `.hermes-plugin/`、`.kimi-plugin/`、`.muse-plugin/`、`.antigravity-plugin/`、`.agents/`、`.opencode/`、`.pi/`
- `hooks/`、`scripts/`、`tests/`、`assets/`、`package.json`、`RELEASE-NOTES.md`、`GEMINI.md`

改名：仓库根 `AGENTS.md` → `AGENTS.upstream.md`（内容一字未改，避免作用域越界）。

### hermes-field-kit

来源：https://github.com/asimons81/hermes-field-kit · `0.2.0` · `367f8a3`（2026-09-09）· Apache-2.0

完整收录 236 文件，包括：

- `skills/` 全部 20 个技能，其中核心两个：
  - `hermes-skill-consolidate/`：`SKILL.md`（12952 B）、`references/`（protocol / decision-model /
    safety / report-contract）、`scripts/`（`snapshot_skills.py`、`validate_bundle.py`）、
    `templates/consolidation-plan.json`、`examples/example-report.md`、`tests/`
  - `hermes-skill-audit/`：只读重叠与完整性体检，`SKILL.md` + `references/` + `scripts/` + `tests/`
- 其余 18 个技能（`dont-lie-to-me`、`hermes-change-review`、`hermes-environment-migration`、
  `hermes-gateway-doctor`、`hermes-kanbanize`、`hermes-profile-audit`、`hermes-session-handoff`、
  `hermes-stack-doctor`、`hermes-token-audit`、`hermes-update-doctor`、`interview-me`、
  `omarchy-theme-maker`、`oss-tool-trust-audit`、`pre-build-feature-audit`、`repo-readiness-audit`、
  `what-have-we-done-today`、`x-analytics-import`、`x-post-writer`）
- `docs/`（含 `skill-specification.md`、`design-principles.md`、`compatibility.md`、release notes）
- `schemas/`、`scripts/`（`validate.py` 18KB）、`templates/skill-template/`、`tests/`、`catalog.json`

### 未收录（说明）

2.0.0 起，四份新来源（skill-creator / superpowers / hermes-field-kit / nuwa 的 examples）均**完整收录**，
不再省略测试、CI、图片与宣传材料。

仍排除的只有两类：

| 排除项 | 范围 | 理由 |
|---|---|---|
| `.git/`、`__pycache__/`、`*.pyc` | 全部上游 | 版本库内部结构与编译缓存，非内容 |
| 无 | — | — |

历史上曾排除、现已补齐的项：

- 上游的示例人物 Skill（`nuwa-skill/examples/`，含大量调研底稿与图片）→ **已补齐**
- 上游的 `naval-almanack` 示例书（`cangjie-skill/books/`、`benchmarks/`、`dist/`）→ 该上游版本本身不含这些目录
- 上游的测试、CI、网站、图片、宣传材料 → **superpowers / hermes-field-kit 已完整收录**；
  graphify 仍按第 4 节口径排除

## 4 · graphify 收录边界

收录口径：**去重收录结构化知识与代码内容，保持完整不删减**。源仓库共 1233 个文件，收录 1182 个。

收录：

- `graphify/` 引擎源码（CLI、抽取器、导出器、MCP 服务、安装器、平台 skill 正文与 references）
- `tests/` 全量测试与 fixtures（纯代码，可离线运行）
- `tools/skillgen/` 平台正文生成器与 fragments
- `docs/` 方法说明（`how-it-works.md`、`node-summaries-rfc.md`、增量更新设计与计划）
- `worked/` 真实样例图谱与评审报告
- 根目录设计与运维文档、`pyproject.toml`、`Dockerfile`、config 等

排除：

| 排除项 | 数量 | 理由 |
|---|---|---|
| `docs/translations/README.*.md`（29 语种） | 31 | 同一份英文 README 的机器翻译，无独立知识 |
| `docs/*.png`、`docs/community/*.jpg` 宣传图与 logo 位图 | 5 | 品牌素材，非知识内容 |
| `docs/logo-icon.svg`、`docs/logo-text.svg` | 2 | 纯 logo 矢量素材 |
| `worked/rsl-siege-manager/graph.html` | 1 | 可由 `graph.json` 重新生成的 1.8 MB 可视化产物 |
| `.github/`（CI、issue 模板、CODEOWNERS） | 13 | 仓库基建，不承载知识 |
| `uv.lock` | 1 | 依赖锁定生成物，1.2 MB，无知识内容 |

改名：

- `AGENTS.md` → `AGENTS.upstream.md`。内容逐字保留；改名是为了避免该文件作为 AGENTS 指令对本目录树生效。

## 5 · graphify 的去重策略：逻辑去重、物理保留

源仓库存在大量**字节级重复**（同一份内容以不同文件名/不同宿主目录出现）。按内容 SHA256 统计：1233 个文件里只有 **971 份唯一内容**，冗余 2.48 MB。

这些重复中有一类**不能物理删除**：`graphify/skill*.md`、`graphify/always_on/*.md`、`graphify/skills/<host>/references/*.md` 都是 `pyproject.toml` 的 `package-data` 声明路径，`graphify install` 与 `tools/skillgen --check` 都按这些确切路径读取。删掉任何一份，包就无法构建/安装。

因此本技能采取两段式：

- **物理层**：保留全部打包必需文件，保证 `pip install` / `graphify install` 可用。这是「可传播」的前提。
- **认知层**：重复关系逐条登记在下方，读者不必重复阅读，但文件本身不删。

### 5.1 可安全省略的重复（语义等价，已在文档标注）

| canonical 位置 | 与之逐字节相同的副本 | 副本数 |
|---|---|---|
| `graphify/skills/codex/references/{query,update,exports,add-watch,transcribe,github-and-merge}.md` | 其余 13 个宿主目录下的同名文件 | 各 13 |
| `graphify/skills/codex/references/hooks.md` | claude/claw/copilot/droid/kilo/kiro/opencode/pi/vscode/windows | 10 |
| `tools/skillgen/fragments/references/shared/extraction-spec.md` | claude 系 10 个平台的 `extraction-spec.md` | 9 |
| `tools/skillgen/fragments/references/shared/extraction-spec-compact-disk.md` | claw/kiro/pi | 3 |
| `graphify/skill-claw.md` | `skill-copilot.md`、`skill-kiro.md`、`skill.md` | 3 |
| `graphify/skill-agents.md` | `skill-amp.md` | 1 |
| `tools/skillgen/fragments/core/aider.md` | `graphify/skill-aider.md` | 1 |
| `tools/skillgen/fragments/core/devin.md` | `graphify/skill-devin.md` | 1 |
| `tools/skillgen/fragments/always-on/claude-md.md` | `graphify/always_on/claude-md.md`、`graphify/always_on/gemini-md.md`、`fragments/always-on/gemini-md.md` | 3 |
| `tools/skillgen/fragments/always-on/{agents-md,antigravity-rules,kiro-steering,vscode-instructions}.md` | `graphify/always_on/` 下同名文件 | 各 1 |

合计 128 份副本。阅读时以 canonical 为准；装机时两者都在，互不影响。

### 5.2 保留的独立变体

以下同名文件内容**不同**，是真正的平台差异，全部保留：

- `graphify/skills/*/references/hooks.md`：4 个变体（codex 2109 B / agents 1270 B / amp 1250 B / trae 1594 B）
- `graphify/skills/*/references/extraction-spec.md`：3 个变体（9705 B / 5606 B / 5423 B）
- `graphify/skill-*.md`：16 份正文，因各宿主的工具调用方式不同而各自独立（`skill-windows.md` 692 行、`skill-codex.md` 657 行等）

### 5.3 可安装性验证（2026-11-15 实测）

| 检查项 | 结果 |
|---|---|
| `pyproject.toml` 的 21 项 `package-data` glob | 全部匹配，命中 137 个文件 |
| `python -m tools.skillgen --check` | `134 artifact(s) match committed output and expected/`，exit 0 |
| `pip wheel --no-deps` 构建 | 成功，`graphifyy-0.9.109-py3-none-any.whl`，1.96 MB，243 条目 |
| wheel 内 `LICENSE` / `LICENSE-MIT` / `NOTICE` | 均在 `dist-info/licenses/` 下 |
| 全新 venv 安装 | 成功 |
| `graphify --version` | `graphify 0.9.109` |
| `graphify install --platform codex` | 成功，写出 `SKILL.md`（51,680 B）+ 8 份 references |
| `graphify .`（AST 建图） | 成功，5 节点 / 6 边 / 2 社区，产出 `graph.json` 与缓存 |
| `graphify cluster-only .` | 成功，产出 `GRAPH_REPORT.md`、`graph.html` |
| `graphify query` / `graphify path` | 成功，边带 `EXTRACTED` 置信度 |
| `pytest tests/test_skillgen.py` | 69 通过 / 11 失败；失败项全部是 `git show <sha>:graphify/skill.md` 读上游历史基线，因本目录不是 git 仓库而失败，与内容完整性无关 |

## 6 · 许可证文本位置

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

分发时不要删除这些文件。

### 6.1 开源仓库内部的技能级许可差异

归档仓库本身有一个总 LICENSE，但内部个别技能自带不同许可，分发时必须逐个遵守：

| 位置 | 许可 | 说明 |
|---|---|---|
| `references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/SKILL.md` | Apache-2.0 | frontmatter 声明 `license: Apache-2.0` |
| `references/upstream/hermes-field-kit/skills/hermes-skill-audit/SKILL.md` | Apache-2.0 | 同上 |
| `references/upstream/superpowers/skills/*/SKILL.md` | MIT | 继承仓库 LICENSE |
| `references/upstream/nuwa-skill/examples/*/SKILL.md` | MIT | 继承仓库 LICENSE |

`references/upstream/` 与 `vendor/` 是同一上游的两套用途（可读全文 / 可运行代码），
**许可义务按各自目录的 LICENSE 执行，不因去重或整合而改变**。

### 6.2 本地相对上游的改动清单

本技能相对上游的改动，拉上游前必读；任何一项被覆盖都算回归。

| 上游 | 本地改动 | 性质 | 覆盖风险 |
|---|---|---|---|
| book-to-skill | 未改上游文件 | none | 低 |
| cangjie-skill | `vendor/cangjie-skill/` 移除了 `methodology/`、`extractors/`、`templates/`（与 `references/upstream/cangjie-skill/` 逐字节相同） | 适配（去重） | 中：上游若让 `scripts/` 按路径读这些目录，必须恢复副本 |
| superpowers | 仓库根 `AGENTS.md` → `AGENTS.upstream.md` | 适配（防归档目录指令越界） | 中：上游新增同名文件需再次改名 |
| hermes-field-kit | 仓库根 `AGENTS.md` → `AGENTS.upstream.md` | 适配（同上） | 中：同上 |
| nuwa-skill、graphify、skill-creator | 未改上游文件 | none | 低 |
| 整合层（`SKILL.md`、`references/00`–`16`、`scripts/`、`templates/`） | 全部为本技能自写 | 原创 | 不属于上游，不受拉取影响 |

## 7 · 更新流程

标准流程见 [`references/16-update-and-portability-playbook.md`](references/16-update-and-portability-playbook.md) §1（U1–U6）；
本节只补本技能特有的注意点。

1. **先看第 6 节的本地改动清单**，确认哪些文件已被本技能改过，不能整目录覆盖。
2. 拉上游（`git fetch` 或重新下载 release）**同时**并行搜索同类仓库，两者都要出结论。
3. 对比 `SKILL.md`、`references/`、`methodology/`、`scripts/` 的变更；分类按剧本 §1.5。
4. 更新本文件的版本、commit、抓取日期。
5. 重跑 `python scripts/doctor.py`、`python scripts/check_portability.py .`、
   `python scripts/validate_output.py`。
6. 用一组固定测试 prompt 做回归（至少覆盖：一份文档 A、一个人物 B、一个方法论 C、
   一次技能创建 E、一次提取 F、一次合并规划 G）。
7. 保留旧版本快照，便于回滚。

### 7.1 去重后的更新注意

`vendor/cangjie-skill/` 不再持有 `methodology/`、`extractors/`、`templates/`。
更新 cangjie 上游时：

1. 先更新 `references/upstream/cangjie-skill/`（完整）
2. 再按 `vendor/cangjie-skill/DEDUP.md` 的规则重新计算哈希，确认仍可安全去重
3. 若上游改了 `scripts/` 使其开始按路径读取这些目录，必须恢复副本
