# 14 · 总索引与内容地图

> 一份文件回答三个问题：**我要做的事属于哪一类？该读哪几份？文件和上游在哪？**
> 当你不确定从哪进入时，先读本文件，不要直接翻 `SKILL.md` 之后的所有内容。

---

## 1 · 按意图进入（最快路径）

| 你想做的事 | 模式 | 首读 | 上游支撑 |
|---|---|---|---|
| 把一本书/文档/规范变成可查阅技能 | **A** | `02-book-playbook.md` | `references/upstream/book-to-skill/` |
| 把方法论拆成可编译、可验证的原子能力卡 | **C** | `04-cangjie-playbook.md` | `references/upstream/cangjie-skill/` |
| 模拟某个人的思考、判断与表达 | **B** | `03-nuwa-playbook.md` | `references/upstream/nuwa-skill/` |
| 从任意一手材料里提取「模型不知道的部分」 | **F** | `12-skill-extraction-playbook.md` | `references/upstream/nuwa-skill/references/extraction-framework.md` |
| 从零写一个新技能 | **E** | `11-skill-creation-playbook.md` | `references/upstream/skill-creator/`、`references/upstream/superpowers/skills/writing-skills/` |
| 把多个技能合并 / 拆分 / 废弃 / 抽公共参考 | **G** | `13-skill-merge-playbook.md` | `references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/` |
| 知识库 + 方法 + 人物都要 | **D** | `05-hybrid-playbook.md` | A/B/C 三套 |
| 判断该用哪种模式 | — | `00-routing-matrix.md` | — |
| 交付前逐项验收 | — | `06-quality-gates.md` | — |
| 检查/执行上游更新、确认能发给别人用 | 阶段 10 | `16-update-and-portability-playbook.md` | 上游仓库 + GitHub 搜索 |
| 出错排障 | — | `10-troubleshooting.md` | — |

---

## 2 · 七种模式总表

| 模式 | 名称 | 输入 | 输出 | 主上游 |
|---|---|---|---|---|
| **A** | 文档蒸馏 | PDF/EPUB/DOCX/MD/HTML/RTF/TXT | 章节化技能 + 术语/模式/速查 | book-to-skill |
| **B** | 人物/主题蒸馏 | 人名、主题、模糊需求、自备素材 | 人物技能 + 案例库 + 原话库 + 保真度报告 | nuwa-skill |
| **C** | 方法论蒸馏 | 书/长视频/播客/课程/访谈 | RIA++ 能力卡 + 可编译包 | cangjie-skill |
| **D** | 混合蒸馏 | 多源、多目的 | 路由入口 + 多层结构 + 统一评测 | A+B+C |
| **E** | 技能创建 | 经验、流程、判断（非文件） | 经评测验证的新技能 | skill-creator + superpowers |
| **F** | 技能提取 | 任意一手材料（人/团队/代码库/领域/自己） | 增量化的可复用技能 | nuwa 提炼机制 |
| **G** | 多技能合并 | 若干已有技能 | 更清晰的技能结构（可能更少，也可能拆分） | hermes-skill-consolidate |

### 模式之间的关系

```
                      ┌──────────── 输入是文件/资料 ────────────┐
                      │                                          │
              ┌───────┴───────┐                          ┌───────┴───────┐
          想查阅/学习      想执行                           │   想模拟人     │
              A               C                              B
              └───────┬───────┘                              │
                      │                                      │
                  都要 ──────────── D ────────────────────────┘
                      │
                      │
   输入是经验/流程/判断 → E（先写基线测试，再写技能）
                      │
   输入是材料但要「增量」 → F（六步 + 三重验证 + 封存）
                      │
   已有多个技能要收敛   → G（先证明重叠，再谈合并）
```

**硬依赖（不可跳）：**

- 没有干净文本，不做 A / C
- 没有先验快照，不做 B / F
- 没有原书关键任务清单，不做 C 的覆盖审计
- 没有独立证据，不做人物技能的验证
- 没有失败基线，不做 E 的技能写作
- 没有重叠证据，不做 G 的合并
- 没有压测，不安装、不发布

---

## 3 · 统一 10 阶段与各模式落点

| # | 阶段 | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| 0 | 定题 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| 1 | 合规 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| 2 | 采集 | ✔ | ✔ | ✔ | ✔ | 访谈 | ✔ | 证据台账 |
| 3 | 理解 | ✔ | ✔ | ✔ | ✔ | 先验快照 | ✔ | 关系判定 |
| 4 | 提炼 | ✔ | ✔ | ✔ | ✔ | 起草 | ✔ | 方案 |
| 5 | 验证 | ✔ | ✔ | ✔ | ✔ | 基线+双跑 | ✔ | 批准门 |
| 6 | 成形 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | 暂存 |
| 7 | 编译 | ✔ | ✔ | ✔ | ✔ | 打包 | ✔ | 切换 |
| 8 | 压测 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | 行为验证 |
| 9 | 交付 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | 验收/回滚 |
| 10 | 收尾 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |

---

## 4 · 文件地图

### 4.1 整合层（本工作区自己写的）

| 文件 | 内容 | 什么时候读 |
|---|---|---|
| `SKILL.md` | 入口：路由、7 模式、硬规则、命令、索引 | 每次开工 |
| `README.md` | 给人看的说明：这是什么、目录结构、安装、快速上手 | 第一次接触 |
| `notice-source.md` | 来源登记：版本、commit、许可证、收录与去重边界 | 追溯来源/分发前 |
| `references/00-routing-matrix.md` | 四轴判断 + 主路由表 + 细粒度决策树 | 不确定路线 |
| `references/01-unified-pipeline.md` | 10 阶段完整输入/输出/验收 | 需要总控图 |
| `references/02-book-playbook.md` | Mode A 执行手册 | 做文档蒸馏 |
| `references/03-nuwa-playbook.md` | Mode B 执行手册 | 做人物蒸馏 |
| `references/04-cangjie-playbook.md` | Mode C 执行手册 | 做方法论蒸馏 |
| `references/05-hybrid-playbook.md` | Mode D 组合与冲突处理 | 做混合 |
| `references/06-quality-gates.md` | 所有模式的验收清单 | 交付前 |
| `references/07-templates.md` | 计划书/来源清单/覆盖审计/保真度/复合入口模板 | 需要模板 |
| `references/08-legal-ethics.md` | 版权、隐私、人物蒸馏、发布范围 | 涉及第三方内容 |
| `references/09-source-inventory.md` | 上游目录与文件的逐项映射 | 找某个上游文件 |
| `references/10-troubleshooting.md` | 环境/依赖/扫描件/大书/触发失败 | 出错 |
| **`references/11-skill-creation-playbook.md`** | **Mode E：技能创建（TDD + 评测流水线）** | **写新技能** |
| **`references/12-skill-extraction-playbook.md`** | **Mode F：技能提取（增量三判据 + 六步 + 封存验证）** | **从材料提取** |
| **`references/13-skill-merge-playbook.md`** | **Mode G：多技能合并（只读规划 → 批准 → 快照 → 切换 → 验证）** | **合并/拆分/废弃** |
| **`references/14-index-and-map.md`** | **本文件：总索引与内容地图** | **不知道读哪个** |
| `references/15-merge-record.md` | 2.0.0 合并记录与可复核证据（逐动作、逐校验、未验证项） | 审计/复现本次合并 |
| **`references/16-update-and-portability-playbook.md`** | **阶段 10：更新机制 / 可传播性 / 命名与排版** | **交付前收尾、查上游更新** |
| `scripts/doctor.py` | 环境自检（含新增上游的必需文件） | 装好先跑 |
| `scripts/validate_output.py` | 生成产物统一校验 | 产出后 |
| `scripts/check_portability.py` | 阶段 10 机检：绝对路径 / 断链 / 命名 / 排版 / 密钥 / 前置条件表一致性 | 交付前 |
| `scripts/selftest_check_portability.py` | 检查器的反向测试，8 个用例证明每条规则真的会触发 | 改检查器规则后 |
| `templates/` | 可直接复制的模板 | 起草时 |
| `templates/upstream-update-report.md` | 阶段 10 的 U 组报告模板（上游增量 / 本地改动 / 同类仓库对比） | 检查或执行上游更新 |
| `templates/portability-report.md` | 阶段 10 的 P/N 组报告模板（可传播性 / 命名 / 排版） | 交付前 |

### 4.2 上游原文（可读，完整保留）

| 上游 | 路径 | 规模 | 关键入口 |
|---|---|---|---|
| book-to-skill | `references/upstream/book-to-skill/` | 11 文件 | `SKILL.md`、`docs/`（6 份） |
| nuwa-skill | `references/upstream/nuwa-skill/` | 205 文件 | `SKILL.md`、`references/`、`examples/`（16 个 SKILL.md / 15 个成品） |
| cangjie-skill | `references/upstream/cangjie-skill/` | 37 文件 | `SKILL.md`、`methodology/`、`extractors/`、`templates/`、`schemas/` |
| **skill-creator** | **`references/upstream/skill-creator/`** | **18 文件** | **`SKILL.md`、`scripts/`、`eval-viewer/`、`agents/`** |
| **superpowers** | **`references/upstream/superpowers/`** | **236 文件** | **`skills/writing-skills/`（核心）、`skills/`（15 个技能）、`docs/`** |
| **hermes-field-kit** | **`references/upstream/hermes-field-kit/`** | **236 文件** | **`skills/hermes-skill-consolidate/`（核心）、`skills/hermes-skill-audit/`、`schemas/`、`scripts/`** |

### 4.3 可运行代码（vendor）

| 上游 | 路径 | 能跑什么 | 入口 |
|---|---|---|---|
| book-to-skill | `vendor/book-to-skill/` | 多格式文本抽取 | `vendor/book-to-skill/scripts/extract.py` |
| nuwa-skill | `vendor/nuwa-skill/` | 调研汇总、结构质检、字幕处理 | `vendor/nuwa-skill/scripts/quality_check.py`、`merge_research.py` |
| cangjie-skill | `vendor/cangjie-skill/` | 能力卡编译、校验、评测 | `vendor/cangjie-skill/scripts/cangjie.py`、`validate_skill_pack.py` |
| graphify | `vendor/graphify/` | 跨仓知识图谱 | `graphify/`（可 pip install） |

> `vendor/cangjie-skill/` 下只剩 `scripts/` 与 `schemas/`：`methodology/`、`extractors/`、`templates/` 与 `references/upstream/cangjie-skill/` 逐字节相同，已去重。见 `vendor/cangjie-skill/DEDUP.md`。

### 4.4 跨目录重复清单（已保留，属运行/许可依赖）

去重后仍有 16 组字节相同的文件，**全部是刻意保留**：

| 组 | 文件 | 为什么不能删 |
|---|---|---|
| 许可 | `vendor/book-to-skill/LICENSE.md`、`vendor/cangjie-skill/LICENSE` | 分发义务，需随各自目录一起走 |
| schema | `vendor/cangjie-skill/schemas/*.json`（13 份 + `contracts/` 2 份） | `cangjie.py` 运行时按路径读取，删了 doctor 直接 FAIL |

`references/upstream/` 里的同一份内容是「给人读的完整原文」，`vendor/` 里的是「给程序用的运行件」。
两者用途不同，不是冗余；只有纯 Markdown 方法论（不被代码读取）才被去重。

---

## 5 · 五个核心问题的最短答案

### 5.1 「我有一堆资料，怎么变成能用的知识库？」

→ Mode A（`02`）+ 可选 Mode C 的能力层（`04`），组合方式见 `05`。

关键：抽取 → 章节化 → 主题索引 + 决策速查。**没有干净文本就停下要文件。**

### 5.2 「我想造一个新技能出来。」

→ Mode E（`11`）。

关键：先跑基线看 Agent 失败，再写技能，再验证它能让 Agent 合规；用 skill-creator 的双跑评测与 description 优化收尾。

### 5.3 「我想从材料里提取可复用的东西。」

→ Mode F（`12`）。

关键：先验快照 → 六路采集 → 只保留「推翻/加深/新增」三类增量 → 封存件独立验证。

### 5.4 「我有好几个技能，想合并/理顺。」

→ Mode G（`13`）。

关键：先只读规划并证明重叠；安全边界不同默认不合并；批准 → 快照 → 暂存 → 可逆切换 → 行为验证。

### 5.5 「这个技能上游更新了吗？能不能给别人用？」

→ 阶段 10（`16`）。

关键：拉上游与同类仓库搜索**并行**做；本地改动先列清单再决定合不合；前置条件写进 `SKILL.md` 开篇；
`python scripts/check_portability.py <技能目录>` 机检命名与路径。

---

## 6 · 交叉引用速查

| 我在读 | 可能还需要 |
|---|---|
| `02-book-playbook.md` | `06`（验收）、`07`（模板）、`vendor/book-to-skill/scripts/extract.py` |
| `03-nuwa-playbook.md` | `12`（提炼机制详解）、`06`（封存/评分）、`08`（人物隐私） |
| `04-cangjie-playbook.md` | `06`（三条验证）、`vendor/cangjie-skill/` |
| `05-hybrid-playbook.md` | `02` + `03` + `04` 全部 |
| `11-skill-creation-playbook.md` | `06`（验收）、`references/upstream/skill-creator/scripts/`、`references/upstream/superpowers/skills/writing-skills/references/` |
| `12-skill-extraction-playbook.md` | `03`（人物特化）、`references/upstream/nuwa-skill/references/` |
| `13-skill-merge-playbook.md` | `references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/references/`、`skills/hermes-skill-audit/` |
| `16-update-and-portability-playbook.md` | `notice-source.md`、`scripts/check_portability.py`、`templates/upstream-update-report.md`、`templates/portability-report.md` |
| `06-quality-gates.md` | 对应模式的 playbook |
| `08-legal-ethics.md` | `notice-source.md` |

---

## 7 · 命名与落位规则

| 对象 | 规则 | 例子 |
|---|---|---|
| 本技能目录 | `luzzy-distill_skill`（用户指定的下划线） | — |
| 本技能 frontmatter name | kebab-case（宿主规范） | `luzzy-distill-skill` |
| 文档技能 | `{作者姓}-{核心概念}` 或书名 kebab | `cialdini-influence` |
| 人物技能 | `[person]-perspective` | `munger-perspective` |
| 主题技能 | `[topic]-framework` | `value-investing-framework` |
| 组织/代码库 | `[org]-operating-system` / `[repo]-conventions` | — |
| 能力卡 slug | kebab-case | `three-pass-reading` |
| 上游归档目录 | 用上游仓库名，不改名 | `references/upstream/superpowers/` |

---

## 8 · 三条贯穿所有模式的底线

1. **先证据，后表达** —— 每个框架、案例、引语都要能追溯；查不到就不加引号。
2. **先验证，后交付** —— 没跑过就说 `NOT_RUN`；写入成功不等于行为成功。
3. **先结构，后压缩** —— 产物是可调用的框架/步骤/边界，不是摘要。
