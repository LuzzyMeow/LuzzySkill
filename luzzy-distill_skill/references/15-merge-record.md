# 15 · 2.0.0 合并记录（可复核）

> 本文件记录 2026-11-15 这次更名与合并的**每一个动作、每一个校验、每一个有意保留的重复**。
> 目的：任何人（包括未来的 Agent）都能从零复现这次合并，或审计它是否真的没丢内容。

## 1 · 请求与执行摘要

| 项 | 内容 |
|---|---|
| 工作区 | `D:\.Luzzy\Tool\.skills\luzzy-distill_knowledge` → **`D:\.Luzzy\Tool\.skills\luzzy-distill_skill`** |
| frontmatter name | `luzzy-distill-knowledge` → **`luzzy-distill-skill`** |
| 版本 | 1.0.0 → **2.0.0** |
| 新增来源 | `skill-creator`（本地）、`obra/superpowers`、`asimons81/hermes-field-kit`、`alchaincyf/nuwa-skill`（刷新到最新） |
| 口径 | 不精简、不省略、完整版；只做去重与排版 |
| 删除 | 原 `D:\.Luzzy\Tool\.skills\skill-creator`（逐字节核对后删除） |

## 2 · 目录更名与命名同步

### 2.1 目录更名

```powershell
Rename-Item -LiteralPath 'D:\.Luzzy\Tool\.skills\luzzy-distill_knowledge' -NewName 'luzzy-distill_skill'
```

### 2.2 文本替换

在整合层文件（不含上游原文）中把旧标识替换为新标识：

| 旧 | 新 | 出现处 |
|---|---|---|
| `luzzy-distill_knowledge` | `luzzy-distill_skill` | `SKILL.md`、`README.md`、`references/02-book-playbook.md`、`scripts/doctor.py` |
| `luzzy-distill-knowledge` | `luzzy-distill-skill` | `SKILL.md` 的 `name` |

替换后全树扫描：`luzzy-distill[_-]knowledge` 仅剩 1 处命中，位于 `SKILL.md` 第 781 行的**变更记录**中（"工作区由 `luzzy-distill_knowledge` 更名为 `luzzy-distill_skill`"），属于刻意保留的历史说明。

### 2.3 为什么目录用下划线、name 用 kebab-case

- 目录名服从用户指定的 `luzzy-distill_skill`
- frontmatter `name` 服从 Agent Skills 规范（只允许小写字母、数字、连字符）
- 宿主严格按 frontmatter 加载时以 `luzzy-distill-skill` 为准

## 3 · 四个来源的落位与校验

### 3.1 落位规则

| 轨道 | 用途 | 内容形态 |
|---|---|---|
| `references/upstream/<repo>/` | 给人/Agent 读的完整原文 | 仓库全量（除 `.git`/`__pycache__`） |
| `vendor/<repo>/` | 可运行代码 | 仅运行依赖 + 许可 |

### 3.2 复制结果（逐文件 SHA-256 比对，mismatch 必须为 0）

| 来源 | 文件数 | 体积 | mismatch | missing | 说明 |
|---|---|---|---|---|---|
| `skill-creator`（本地） | 18 | 0.21 MB | 0 | 0 | 排除 `scripts/__pycache__/`（编译缓存） |
| `superpowers` | 236 | 1.53 MB | 0 | 0 | 全量 |
| `hermes-field-kit` | 236 | 1.18 MB | 0 | 0 | 全量 |
| `nuwa-skill` | 205 | 41.08 MB | 0 | 0 | 全量，含 15 个 examples 与宣传素材 |

> **nuwa 的换行差异：**1.0.0 时归档的是 CRLF 版本（如 `SKILL.md` 19520 B），
> 本次重新克隆得到 LF 版本（19755 B）。逐行比对后 `normSame=True`——**内容完全相同，仅换行符不同**。
> 现归档为上游 Git 原始字节（LF），体积因此略有增加（41.08 MB 主要来自 `assets/hero.gif` 9.9 MB 与 examples 的调研底稿）。

### 3.3 归档后的上游结构

| 上游 | 文件 | SKILL.md 数 | 关键内容 |
|---|---|---|---|
| `book-to-skill` | 11 | 1 | `SKILL.md` + 6 份 docs |
| `nuwa-skill` | 205 | 16 | 主体 1 + examples 15（每个是完整成品技能） |
| `cangjie-skill` | 37 | 1 | methodology 9 + extractors 5 + templates 5 + schemas 15 |
| `skill-creator` | 18 | 1 | agents 3 + scripts 9 + eval-viewer 2 + references 1 + assets 1 |
| `superpowers` | 236 | 15 | `writing-skills`（107KB）+ 14 个配套技能 + docs + 11 套宿主配置 |
| `hermes-field-kit` | 236 | 21 | 20 个技能（含 consolidate/audit）+ schemas + scripts + templates |

> 合计 **743** 个上游文件，**55** 个 SKILL.md。

## 4 · 去重决策（唯一允许的删除）

### 4.1 删了什么

`vendor/cangjie-skill/` 下三个目录，共 **19** 个文件：

| 目录 | 文件数 | 与谁重复 |
|---|---|---|
| `methodology/` | 9 | `references/upstream/cangjie-skill/methodology/` 逐字节相同 |
| `extractors/` | 5 | 同上 |
| `templates/` | 5 | 同上 |

### 4.2 为什么可以删

实测代码读取路径：

- `cangjie.py:58` → `SCRIPTS.parent / "schemas" / rel`（只读 schemas）
- `compile_single.py:93` → 仅在**注释**里提到 `methodology/05`
- `update_flow.py:105` → 仅在**输出提示文本**里提到 `methodology/`
- 其余脚本对 `templates/`、`extractors/` 无文件访问

删除后实测：

```
$ python vendor/cangjie-skill/scripts/cangjie.py doctor
cangjie-tools v2.5.0
python: 3.13.17
  [ok] yaml
  [ok] tiktoken
  [ok] jsonschema
  [ok] schemas/capability-bundle.schema.json
  [ok] schemas/registry-entry.schema.json
  [ok] schemas/contracts/source-document.schema.json
doctor: PASS
```

### 4.3 没删什么（刻意保留的 16 组字节重复）

去重后仍有 16 组跨目录字节相同文件，**全部是运行或许可依赖**：

| # | 文件 | 保留理由 |
|---|---|---|
| 1 | `vendor/book-to-skill/LICENSE.md` | 分发义务，须随该目录 |
| 2 | `vendor/cangjie-skill/LICENSE` | 同上 |
| 3–15 | `vendor/cangjie-skill/schemas/*.json`（13 份，含 `contracts/` 2 份） | `cangjie.py` 按路径读取，删则 doctor FAIL |
| 16 | 三个空 `__init__.py`（graphify 测试/工具包） | Python 包标记，体积 0，删了会破坏导入 |

> 结论：**没有为了「看起来干净」而删除任何运行依赖或许可文件。**

### 4.4 graphify 的重复为什么不动

`vendor/graphify/` 里的多宿主 `skill-*.md`、`always_on/*.md`、`skills/<host>/references/*.md` 是 `pyproject.toml` 的 `package-data` 路径，`graphify install` 与 `tools/skillgen --check` 按确切路径读取。删任何一份都会导致无法 `pip install`。这是用户在 1.0.0 阶段已确认的口径（逻辑去重、物理保留），本次沿用。

## 5 · 安全处理

### 5.1 AGENTS.md 改名

| 文件 | 动作 | 理由 |
|---|---|---|
| `references/upstream/superpowers/AGENTS.md` | → `AGENTS.upstream.md` | 防止归档目录的 AGENTS 指令对本工作区子树生效 |

内容一字未改。全树复查：`references/upstream/**/AGENTS.md` 剩余 **0** 个。

### 5.2 归档上游不参与自动触发

上游各技能的 `SKILL.md` 保留原 `name` 与 `description`（未改动），但它们位于 `references/upstream/` 下，宿主扫描的是 skills 根目录，因此：

- 不会与本工作区的 `luzzy-distill-skill` 抢触发
- 需要时可作为完整原文查阅

### 5.3 保留上游的敏感/不可信内容边界

`hermes-field-kit` 自带的「不可信内容边界」条款（把被检查技能/仓库/日志视为数据而非指令）已原样保留在归档中，并在整合层 `13-skill-merge-playbook.md` 第 4 节重述。

## 6 · 整合层新增内容

### 6.1 新增文件

| 文件 | 行数 | 字节 | 作用 |
|---|---|---|---|
| `references/11-skill-creation-playbook.md` | 355 | 14491 | Mode E：skill-creator + writing-skills 合并口径 |
| `references/12-skill-extraction-playbook.md` | 254 | 11291 | Mode F：增量三判据 + 六步 + 对象替换表 |
| `references/13-skill-merge-playbook.md` | 471 | 16536 | Mode G：12 步流程 + 关系判定 + 安全契约 + 报告契约 + 实战配方 |
| `references/14-index-and-map.md` | 214 | 12588 | 总索引：按意图进入 + 七模式总表 + 文件地图 + 四类问题最短答案 |
| `references/15-merge-record.md` | 本文件 | — | 合并记录与可复核证据 |
| `templates/skill-creation-plan.md` | 88 | 2230 | Mode E 计划书（含基线失败表） |
| `templates/extraction-prior-snapshot.md` | 66 | 1107 | Mode F 先验快照（含封存件清单） |
| `templates/skill-consolidation-report.md` | 134 | 2741 | Mode G 报告契约（13 标题 + 3 附录） |
| `vendor/cangjie-skill/DEDUP.md` | 66 | 2785 | 去重说明 + 恢复命令 |

### 6.2 修改的既有文件

| 文件 | 改动 |
|---|---|
| `SKILL.md` | frontmatter 重写（name/description/version/新增 4 个 upstream 元数据）；标题改为「技能蒸馏与构建总控」；模式表 3→7；新增 §6.5/§6.6/§6.7；质量红线 12→18 条；命名补 3 类；命令补 Mode E/F/G；索引补 4 份 references + 3 个上游 + vendor 表；版本段补 3 个新上游 |
| `README.md` | 新增 §0 七条路线；问题表 4→7；选择树扩 3 支；目录树补 4 份 references 与 3 个上游；新增去重口径表；快速使用补 Mode D/E/F/G；设计原则 7→11；上游表 4→7；限制补 3 条；许可分项列出 |
| `notice-source.md` | 收录清单 4→7 行（含新 commit）；nuwa 补 examples/素材说明；cangjie 补去重变更；新增 skill-creator / superpowers / hermes-field-kit 三节；未收录说明改写；许可位置补 3 份 + 新增 §6.1 技能级许可差异；更新流程补 E/F/G 回归与 §7.1 去重后更新注意 |
| `references/00-routing-matrix.md` | 判断轴 4→5；主路由表 9→14 行；新增 §2.5 三个易混边界判定；对照表 3→6 列；反模式补 5 条；快速清单 5→6 问 |
| `references/01-unified-pipeline.md` | 阶段 0 必答项补 2 行；阶段产物对照表 3→6 列；新增 E/F/G 阶段差异要点表 |
| `references/02-book-playbook.md` | 路径改名；模板占位符加说明（避免误判断链） |
| `references/06-quality-gates.md` | 新增 §5.6/§5.7/§5.8 三套验收门（各含常见扣分表）；最后 10 问补按模式追加问 |
| `references/07-templates.md` | 新增 §9/§10/§11（E/F/G 模板骨架） |
| `references/09-source-inventory.md` | 路线表 4→8 行；nuwa 补 15 个 examples 表；cangjie 补去重说明；新增 §6.1 E/F/G 上游落点；维护段补 6 模式回归；许可位置补 3 份 |
| `references/10-troubleshooting.md` | 新增 §9/§10/§11/§12（E/F/G/工作区自身维护）；诊断表 11→21 行 |
| `scripts/doctor.py` | `REQUIRED` 从 9 项扩到 **43** 项（含 4 份新 playbook、14 个上游入口、6 份许可）；docstring 说明 |

### 6.3 未修改的上游原文

`references/upstream/**` 与 `vendor/**` 下的第三方内容**一字未改**（唯一例外是 `AGENTS.md` 改名）。

## 7 · 校验记录

### 7.1 结构自检

```
$ python scripts/doctor.py
Skill root: D:\.Luzzy\Tool\.skills\luzzy-distill_skill
Python: 3.13.17
[OK]   Python version is compatible.
[OK]   found SKILL.md
... (43 项 REQUIRED 全 OK) ...
[WARN] optional module 'pypdf' not installed - PDF fallback extraction
[WARN] optional module 'ebooklib' not installed - EPUB extraction
[WARN] optional module 'docx' not installed - DOCX extraction (python-docx)
[WARN] optional module 'bs4' not installed - HTML fallback extraction
[WARN] optional module 'trafilatura' not installed - HTML main-content extraction (optional, heavy)
[OK]   book_to_skill package imports
Doctor finished: core checks passed.
```

> 4 个 WARN 是可选格式依赖，不影响核心路线；需要时按 `10-troubleshooting.md` 安装。

### 7.2 链接检查

```
links checked (outside code fences): 53
broken: 0
```

> 只扫整合层（跳过 `vendor/`、`references/upstream/`），并剔除代码块内的模板占位符。

### 7.3 JSON 合法性

```
JSON files broken: 0
```

> 覆盖全树 **99** 个 JSON（含 graphify、cangjie schemas、superpowers/hermes 配置）。

### 7.4 frontmatter 解析

```
name= luzzy-distill-skill
version= 2.0.0
desc_chars= 998
```

### 7.5 删除前核对

```
identical: 18 missing_in_dst: [] differing: [] extra_in_dst: []
```

> 原 `skill-creator` 的 18 个内容文件全部逐字节存在于新位置后，才执行删除。

### 7.6 未验证项（诚实标注）

| 项 | 状态 | 原因 |
|---|---|---|
| 宿主实际加载与触发 | `NOT_RUN` | 未安装到 `~/.codex/skills/` 或 `~/.claude/skills/` 做实际触发测试 |
| Mode E 的 eval 脚本端到端跑通 | `NOT_RUN` | 需要子代理/模型调用，本次只做了 `--help` 可用性确认 |
| Mode G 的合并脚本实际执行 | `NOT_RUN` | 本工作区只提供流程与工具，未对真实技能库执行合并 |
| `vendor/graphify` 的 `pip install` | `NOT_RUN`（本次） | 1.0.0 阶段曾实测成功，本次未重跑 |
| 上游后续版本漂移 | 未知 | 快照不自动跟随，需按 `notice-source.md` §7 手动更新 |

## 8 · 最终状态

| 指标 | 值 |
|---|---|
| 工作区文件数 | 2014 |
| 工作区体积 | 62.89 MB |
| 唯一内容数 | 1735 |
| 上游文件 | 743（55 个 SKILL.md） |
| vendor 文件 | 1257 |
| 整合层 references | 16 份（00–15，不含 `upstream/`） |
| 模板 | 8 份 |
| 字节重复组 | 50 组 / 279 份冗余副本（全部为运行或许可依赖） |
| 链接断链 | 0 |
| JSON 损坏 | 0 |
| doctor 必需项 | 43 / 43 |

## 9 · 如何复现

```powershell
# 1. 克隆三个上游到暂存区
git clone --depth 1 https://github.com/obra/superpowers.git           .staging/superpowers
git clone --depth 1 https://github.com/asimons81/hermes-field-kit.git .staging/hermes-field-kit
git clone --depth 1 https://github.com/alchaincyf/nuwa-skill.git      .staging/nuwa-skill

# 2. 复制到 references/upstream/（排除 .git、__pycache__、*.pyc）

# 3. 改名仓库根 AGENTS.md -> AGENTS.upstream.md

# 4. 删除 vendor/cangjie-skill/{methodology,extractors,templates}
#    前提：与 references/upstream/cangjie-skill/ 逐字节相同

# 5. 跑校验
python scripts/doctor.py
python vendor/cangjie-skill/scripts/cangjie.py doctor
```

## 10 · 回滚

本次没有修改任何用户已有的业务数据；工作区是新建整合层。
若要回到 1.0.0 形态：

1. 删除 `references/upstream/{skill-creator,superpowers,hermes-field-kit}`
2. 删除 `references/11`–`15` 与三个新模板
3. 恢复 `vendor/cangjie-skill/` 的三目录（按 `DEDUP.md` 复制回来）
4. 把 `SKILL.md` / `README.md` / `notice-source.md` 恢复到 1.0.0 文本
5. 目录名改回 `luzzy-distill_knowledge`

> 1.0.0 的原文已不在本机（原地覆盖）。如需精确回滚，应从版本控制或备份恢复。

---

## 11 · 2.1.0 收尾阶段变更记录（2026-11-16）

本节记录新增「阶段 10 收尾」的改动，便于复核与回滚。**不回滚 2.0.0 的合并结果**。

### 11.1 新增文件

| 文件 | 作用 |
|---|---|
| `references/16-update-and-portability-playbook.md` | 阶段 10 主剧本：更新机制（U）/ 可传播性（P）/ 命名与排版（N） |
| `scripts/check_portability.py` | 机检 P1/P2/P3/P9 与 N 组排版项 |
| `scripts/selftest_check_portability.py` | 检查器反向测试，8 个用例 |
| `templates/upstream-update-report.md` | U 组报告模板 |
| `templates/portability-report.md` | P/N 组报告模板 |

### 11.2 修改文件

| 文件 | 改动 |
|---|---|
| `SKILL.md` | 版本 2.1.0；新增「前置条件」表与阶段 10 说明；参考索引加 16；触发词加「检查上游更新 / 能否发给别人用」；`SKILL=` 示例改为 `$(pwd)`；删除无法追溯的 CC-BY-4.0；命令统一为 `python`（`10-troubleshooting.md` 保留 `python3` 说明平台差异） |
| `README.md` | 依赖表改为四列且与 `SKILL.md` 一致；目录树补 16 与两个新脚本；新增「阶段 10」用法段 |
| `notice-source.md` | 登记表扩为九字段；skill-creator 标 `not a git snapshot`；新增 §6.2 本地改动清单；§7 更新流程改为引用阶段 10 |
| `references/00-routing-matrix.md` | 新增两条阶段 10 路由 |
| `references/01-unified-pipeline.md` | 9 阶段改为 10 阶段；新增阶段 10 小节与产物对照列；产物路径加「非本技能」标注 |
| `references/04-cangjie-playbook.md` | `python3` → `python` |
| `references/06-quality-gates.md` | 新增 §5.9 收尾验收；最后提问补第 11、12 问 |
| `references/07-templates.md` | 新增 §8 收尾报告模板索引 |
| `references/09-source-inventory.md` | 9 阶段 → 10 阶段 |
| `references/10-troubleshooting.md` | `python3` 命令改 `python`（保留两平台差异说明） |
| `references/11-skill-creation-playbook.md` | 末尾新增 §12「交付前必须走阶段 10」；落地约定加第 7 步 |
| `references/13-skill-merge-playbook.md` | 末尾新增 §9「验收后必须走阶段 10」 |
| `references/14-index-and-map.md` | 意图表、文件地图、交叉引用、核心问题补阶段 10 |
| `references/15-merge-record.md` | 新增本节 |
| `templates/fidelity-report.md` | 去掉行尾空白 |
| `scripts/doctor.py` | `REQUIRED` 收录 16、两个脚本、两份模板 |

### 11.3 删除

| 对象 | 理由 |
|---|---|
| `assets/`（空目录） | 空目录不携带内容，复制时还可能丢失；需要时再建 |

### 11.4 校验记录（实测）

| 命令 | 结果 |
|---|---|
| `python scripts/check_portability.py . --strict` | `0 error(s), 0 warning(s), 5 note(s)`，退出码 0 |
| `python scripts/doctor.py` | `Doctor finished: core checks passed.`，退出码 0 |
| `python scripts/selftest_check_portability.py` | `mismatches: 0 / 8`，退出码 0 |
| 陌生路径复跑（robocopy 到临时目录） | 文件数一致；doctor 与机检均通过 |

### 11.5 未验证项

| 项 | 状态 | 原因 |
|---|---|---|
| macOS / Linux 宿主实测 | `NOT_RUN` | 本机为 Windows，无其他平台环境 |
| Claude Code / Copilot CLI / OpenCode 实际加载与触发 | `NOT_RUN` | 未安装这些宿主做端到端触发测试 |
| 上游 `git fetch` 实测 | `NOT_RUN` | 本次未执行真实上游拉取；上表 commit 仍是 2.0.0 时点的快照 |
