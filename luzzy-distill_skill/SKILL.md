---
name: luzzy-distill-skill
description: |
  把资料、经验、流程或已有技能，编译成可运行 Agent Skill 的统一元技能。
  七条完整路线：book-to-skill（文档→章节化知识库）、nuwa-skill（人物/主题→思维操作系统）、
  cangjie-skill（长内容→RIA-TV++ 原子能力卡）、hybrid（知识+方法+人物复合）、
  skill-creator + superpowers（从零写新技能、基线测试、评测迭代、description 优化）、
  nuwa 提炼机制（从任意一手材料提取增量并固化）、
  hermes-skill-consolidate（多技能合并/拆分/废弃/抽公共参考，带安全流程）。
  当用户说「蒸馏这本书/这个视频/这期播客」「把资料做成 skill」「拆书」「把 XX 书做成 skill」
  「做一个 XX 的视角/思维顾问」「提取方法论/决策框架/操作流程」「建立可调用知识库」
  「帮我造一个 skill」「创建技能」「写个 SKILL.md」「给技能加评测」「优化技能触发」
  「把这个流程固化成技能」「从这些材料里提取可复用技能」
  「合并这两个 skill」「这几个技能重叠了」「整理我的技能库」「拆开这个大技能」
  「更新/升级已有蒸馏 skill」「检查上游更新」「帮我更新这个 skill」「有没有更好的替代方案」
  「这个 skill 能发给别人用吗」「为什么他那跑不起来」
  「把混音/乐理/插件文档变成 skill」时必须使用。
  即使用户只说「帮我整理这些资料，让 AI 以后能直接用」「我不想每次都重读这本书」
  「每次都重新教 AI 太麻烦」，也应主动触发本技能，而不是只做摘要。
  English triggers: distill book/video/podcast/course/person into agent skills, book-to-skill,
  nuwa, cangjie, RIA-TV++, knowledge distillation, build a reusable knowledge skill,
  create a skill, write a SKILL.md, skill evals, benchmark a skill, optimize skill description,
  merge skills, consolidate skills, deduplicate skills, split a skill, extract reusable skill,
  check upstream updates, update an existing skill, compare alternative open-source repos,
  make a skill portable / shareable with others.
license: MIT (integration); upstream components are MIT / Apache-2.0, see notice-source.md
metadata:
  version: "2.1.0"
  integration_date: "2026-11-15"
  handoff_update: "2026-11-16 (stage 10: update / portability / naming)"
  previous_version: "1.0.0 (2026-11-13, 三条蒸馏路线)"
  upstream_book_to_skill: "https://github.com/virgiliojr94/book-to-skill"
  upstream_nuwa_skill: "https://github.com/alchaincyf/nuwa-skill"
  upstream_cangjie_skill: "https://github.com/kangarooking/cangjie-skill"
  upstream_graphify: "https://github.com/Graphify-Labs/graphify"
  upstream_skill_creator: "skill-creator (bundled, previously local skill-creator)"
  upstream_superpowers: "https://github.com/obra/superpowers"
  upstream_hermes_field_kit: "https://github.com/asimons81/hermes-field-kit"
---

# LUZZY · 技能蒸馏与构建总控

> 一个技能，七条路线：把「资料」变成知识库，把「材料」变成判断力，
> 把「经验」变成新技能，把「多个技能」收敛成更清晰的结构。
> 目标从来不是「总结」，而是把东西变成 **Agent 下次遇到真实问题时能直接调用** 的结构。

## 前置条件

| 依赖 | 必需 | 缺失后果（可观察症状） | 安装 |
|---|---|---|---|
| Python 3.10+ | 是 | 报 `SyntaxError` 或 `python: command not found` | 系统包管理器或 [python.org](https://www.python.org/downloads/) |
| PyYAML | 是 | 报 `ModuleNotFoundError: No module named 'yaml'` | `python -m pip install pyyaml` |
| pdftotext（poppler） | 否 | PDF 走 pypdf 降级；扫描件抽出空文本 | `apt install poppler-utils` / `choco install poppler` |
| docling | 否 | DOCX/复杂版面降级为纯文本，表格结构丢失 | `python -m pip install docling` |
| ebooklib / python-docx / trafilatura | 否 | 对应格式降级到内置解析器 | `python -m pip install ebooklib python-docx trafilatura` |
| Calibre | 否 | MOBI/AZW3 报「格式不支持」 | <https://calibre-ebook.com> |
| `gh` CLI | 否 | 同类仓库搜索改用 REST API 或网页 | `winget install GitHub.cli` / `brew install gh` |

- 解释器：Windows 上通常只有 `python`，macOS/Linux 上是 `python3`。下文命令统一写 `python`，按需替换。
- 只装「必需」两项即可跑通核心流程；缺可选依赖时功能降级，不报错。
- 自检：`python scripts/doctor.py`

## 0 · 先读这一段

本技能把七个来源**完整整合**在一起；原文一字未删（只做去重与排版）：

| 上游 | 它擅长什么 | 在本技能中的角色 |
|---|---|---|
| `book-to-skill` | 把技术书/文档编译成「核心框架 + 按需加载章节 + 术语/模式/速查表」 | **文档路线（Mode A）** |
| `nuwa-skill` | 把一个人的思维、招式、判断、表达蒸馏成可运行的人物 Skill | **人物路线（Mode B）** + **提取机制（Mode F）** |
| `cangjie-skill` | 用 RIA-TV++ 把长内容拆成原子化、可验证、可编译的能力卡 | **方法论路线（Mode C）** |
| `graphify` | 跨文档/跨仓的结构化知识图谱 | **结构化增强层（挂在 A/D 之后）** |
| `skill-creator` | 工程化创建技能：意图采集、双跑评测、评分、迭代、描述优化、打包 | **创建路线（Mode E）** |
| `superpowers:writing-skills` | 把写技能当 TDD：先跑基线失败，再写技能，再验证合规 | **创建纪律（Mode E 的方法论底座）** |
| `hermes-skill-consolidate` | 只读规划 → 批准 → 快照 → 暂存 → 可逆切换 → 行为验证 | **合并路线（Mode G）** |

完整的可读原文、方法论、提取器、模板、Schema 与脚本都在：

```
references/upstream/book-to-skill/     # 完整 SKILL.md + docs + LICENSE
references/upstream/nuwa-skill/        # 完整 SKILL.md + references + 15 个成品 examples + LICENSE
references/upstream/cangjie-skill/     # 完整 SKILL.md + methodology + extractors + templates + schemas
references/upstream/skill-creator/     # 完整 SKILL.md + agents + scripts + eval-viewer + references
references/upstream/superpowers/       # 完整 15 个技能（writing-skills 为核心）+ docs + hooks
references/upstream/hermes-field-kit/  # 完整 20 个技能（hermes-skill-consolidate/audit 为核心）+ schemas
vendor/                                # 可运行的上游脚本与引擎（含 vendor/graphify/）
```

**这些不是摘要。** 需要执行某条路线时，先读对应 playbook，再按需读上游原文。
`SKILL.md` 只负责路由、统一流程和硬规则；细节全部在 `references/` 与 `vendor/`。

> 找不到该读哪份？直接看 [`references/14-index-and-map.md`](references/14-index-and-map.md)。

---

## 1 · 七种模式

| 模式 | 输入 | 用户真正想要的东西 | 输出 |
|---|---|---|---|
| **A · 文档蒸馏** | PDF / EPUB / DOCX / Markdown / HTML / RTF / TXT / reST / AsciiDoc / MOBI | 「这本书/这份文档以后能随取随用」 | `SKILL.md` + `chapters/` + `glossary.md` + `patterns.md` + `cheatsheet.md` |
| **B · 人物/主题蒸馏** | 人名、主题、模糊需求、用户自己的素材 | 「用某人的方式看问题/做判断」 | 人物 `SKILL.md` + `casebook.md` + `voice.md` + 调研底稿 + `FIDELITY.md` |
| **C · 方法论蒸馏** | 书、长视频转写、播客、课程、访谈、长文 | 「把里面的方法拆成能调用、能验证的能力」 | `BOOK_OVERVIEW.md` + `verified.md` + Capability Bundle + single/pack 编译产物 + `DIGEST.md` |
| **D · 混合蒸馏** | 同一批资料既要「懂」又要「用」，或要「知识 + 方法 + 语气」 | 一个既有知识层、又有执行层、还能按人物口吻表达的复合 Skill | 路由入口 + 章节知识层 + 能力卡层 + 可选人物层 + 统一评测 |
| **E · 技能创建** | 经验、流程、判断、一次成功的做法（不是文件） | 「以后别再重新教一遍」 | 经基线测试与双跑评测验证的新技能 |
| **F · 技能提取** | 任意一手材料：人、团队、代码库、领域、自己的记录 | 「把模型不知道的那部分抽出来固化」 | 带增量判据与独立验证的可复用技能 |
| **G · 多技能合并** | 若干已有技能 | 「太乱/重叠/该拆/该废」 | 更清晰的行为结构（技能数可能变少，也可能被拆开） |

### 七种模式怎么分派

```
输入是什么？
├─ 文件/文档/转写稿
│   ├─ 想查阅、学习、引用框架 → A
│   ├─ 想把方法拆成可执行能力 → C
│   ├─ 想模拟作者/某人的思考 → B
│   └─ 多者都要 → D
├─ 人名 / 主题 / 模糊需求
│   ├─ 明确人名或主题 → B
│   ├─ 只有困惑 → B 的诊断分支
│   └─ 想要某领域方法论 → B 主题变体 或 C
├─ 一段我自己会做、但每次都要重讲的事 → E
├─ 一堆材料，目标是「提取模型不知道的部分」 → F
└─ 我已经有几个技能，要合并/拆分/废弃 → G
```

**默认策略**：

- 只有一份文档、目标偏「读懂 + 查阅」→ 先推荐 **A**。
- 只有一份文档、目标偏「提取可执行方法」→ 先推荐 **C**。
- 目标偏「这个人怎么想」→ **B**。
- 用户说「全都要」「既要知识库又要能执行」→ **D**。
- 用户说「帮我做个技能」但给的是文件 → 先确认是 A/C（把材料编译成技能）还是 E（新建一个与材料无关的技能）。
- 用户说「提取」「固化」「沉淀」→ **F**。
- 用户说「合并」「重叠」「整理我的技能库」→ **G**。
- 不确定时，不要一次性问十个问题：先给推荐，再让用户改。

### 什么时候用哪一种

```
用户给的是文件/文件夹/URL 转写稿？
├─ 主要目的：学习、查阅、引用作者框架
│   └─ Mode A（book-to-skill）
├─ 主要目的：把方法论变成可调用能力、要原子化/可测试
│   └─ Mode C（cangjie-skill）
├─ 主要目的：模拟作者/某个人的思考与表达
│   └─ Mode B（nuwa-skill）
└─ 三者都要，或资料横跨多本书/多个人
    └─ Mode D（混合）

用户给的是人名/主题/模糊需求？
├─ 明确人名或主题 → Mode B
├─ 只有困惑（「我想提升决策质量」）→ 先走 B 的诊断分支
└─ 想要的是某个领域的方法论 → Mode B 的主题变体，或 Mode C
```

**默认策略**：

- 只有一份文档、目标偏「读懂 + 查阅」→ 先推荐 **A**。
- 只有一份文档、目标偏「提取可执行方法」→ 先推荐 **C**。
- 目标偏「这个人怎么想」→ **B**。
- 用户说「全都要」「既要知识库又要能执行」→ **D**。
- 不确定时，不要一次性问十个问题：先给推荐，再让用户改。

---

## 2 · 统一流水线（LUZZY-DISTILL 10 阶段）

七条路线共用同一套阶段名；每个阶段在具体模式下有不同做法，详见对应 playbook。
阶段 10「收尾」是交付的硬前置：任何产物没走完它，只能叫草稿。

| # | 阶段 | 目的 | Mode A | Mode B | Mode C |
|---|---|---|---|---|---|
| 0 | **Intake / 定题** | 确认对象、范围、用途、预算、输出位置 | 文件类型、技术/文本、深度、目标 skill 名 | 是谁/主题边界、用途、档位、本地素材 | 文本来源、元信息、single/pack、是否试点 |
| 1 | **Rights / 合规** | 版权、隐私、许可、发布范围 | 版权书默认私有；扫描件先 OCR | 非公众人物只用用户素材并提醒同意；引语必须可查 | 引用 ≤150 字/段；不复制原文；标注来源 |
| 2 | **Acquire / 采集** | 拿到干净、可追溯的文本 | 多格式抽取 + 元数据 + 成本估算 | 六路调研 + 本地素材 + 封存件 | 分块 + 索引 + 5 路提取 |
| 3 | **Comprehend / 理解** | 先读懂，再动手 | 结构、章节、主题、目录 | 先验快照 + 六路底稿 | Adler 四步 + 原书关键任务清单 |
| 4 | **Extract / 提炼** | 抽出结构，不是摘要 | 章节摘要 + 框架/原则/反模式 | 招式、心智模型、启发式、案例卡、声音 | 5 个 extractor 并行/串行 |
| 5 | **Verify / 验证** | 证明有依据、可执行、有增益 | 章节覆盖 + 质量规则 + 扫描 | 三重验证 + 封存题 + 边界 + 任务测试 | V1 来源 / V2 可执行 / V3 任务增益 + 晋级门 |
| 6 | **Structure / 成形** | 变成可加载的结构 | 章节文件 + 索引 + cheatsheet | 三文件骨架 + 案例库 + 原话库 | RIA++ 六段卡 + Zettelkasten 链接 |
| 7 | **Compile / 编译** | 生成最终 Skill | 写 `SKILL.md` + 支撑文件 | 写 `SKILL.md` + references | `cangjie.py compile` → single/pack |
| 8 | **Pressure test / 压测** | 证明会被正确调用、能正确完成 | 主题索引命中 + 章节加载 | 盲测两臂 + 边界 + 任务 | 触发/诱饵/边界/跨 skill + 实际输出评测 |
| 9 | **Deliver / 交付** | 安装、说明、可维护 | 安装 + 报告 + 更新/折叠 | 安装 + `FIDELITY.md` + 更新 | 安装 + `DIGEST.md` + darwin 兼容用例 |
| 10 | **Handoff / 收尾** | 让产物能被持续更新、被任何人直接用 | 上游登记 + 同类仓库搜索 + 前置条件 + 命名排版 | 同左 | 同左 |

### 阶段 10 做什么

三组，缺一不可，详见 [`references/16-update-and-portability-playbook.md`](references/16-update-and-portability-playbook.md)：

| 组 | 内容 | 机检 |
|---|---|---|
| **U · 更新机制** | 上游登记表、本地改动清单、拉上游与同类仓库搜索**并行**、冲突三选一 | — |
| **P · 可传播性** | 零绝对路径、相对路径可解析、前置条件表、陌生路径实测 | `scripts/check_portability.py` |
| **N · 命名与排版** | 文件名规范、标题层级、显式指代、精度红线 | 同上 |

触发词：「检查上游更新」「帮我更新这个 skill」「有没有更好的替代」「这个 skill 能不能发别人用」。

### 阶段之间的硬依赖

- **没有干净文本，不做 Mode A/C**。宁可停下来要文件，不凭记忆拆书。
- **没有先验快照，不做 Mode B/F**。否则无法判断什么是增量。
- **没有原书关键任务清单，不做 Mode C 的覆盖审计**。否则「零遗漏」是自证。
- **没有独立证据，不做人物 Skill 的验证**。评分不能拿 Skill 自己的内容当标准。
- **没有失败基线，不做 Mode E**。没看到 Agent 在没有技能时出错，就不知道技能该教什么。
- **没有重叠证据，不做 Mode G 的合并**。名字像不等于行为等价。
- **没有压测，不安装、不发布**。只写文件不验证，等于没交付。
- **没有收尾报告，不宣称完成**。上游没查同类仓库、别人机器上跑不起来、文件名乱，都算未交付。

---

## 3 · Mode A：文档蒸馏（book-to-skill 路线）

完整操作手册：[`references/02-book-playbook.md`](references/02-book-playbook.md)
上游原文：[`references/upstream/book-to-skill/SKILL.md`](references/upstream/book-to-skill/SKILL.md)

### 适用

- 技术书、学术论文、内部文档、规范、手册、课程讲义、资料集。
- 目标：以后问某个主题时，只加载相关章节，而不是每次把整本书塞进上下文。

### 四种子模式

| 子模式 | 触发 | 行为 |
|---|---|---|
| **Full Conversion** | 默认 | 执行完整 0–10 步，生成章节化 Skill |
| **Analyze Only** | 「先分析」「我只想看看」 | 只做提取与结构报告，不生成 Skill |
| **Generate from Prior Analysis** | 用户已有分析稿 | 跳过提取，直接从分析生成 |
| **Update / Fold-in** | 给新资料 + 已有 Skill | 把新内容折叠进现有章节/术语/索引 |

### 关键执行点

1. **判定技术型还是文本型**：技术型走 Docling（保留表格/代码），文本型走快速抽取。
2. **抽取并核对**：运行 `vendor/book-to-skill/scripts/extract.py`，检查 `metadata.json` 里的文件名/来源是否就是目标文档。
3. **大书用 REPL 式访问**：超过约 5 万 token 时，用 `grep`/`sed`/带 offset 的 Read 取章节，不要反复整本读。
4. **先估算成本再生成**：输入 token ≈ 提取 token × 1.3；输出按章节预算 + 4K（SKILL.md）+ 4.5K（支撑文件）。
5. **章节预算**：文本型 reference 800–1,200 / study 1,000–1,800；技术型 reference 1,200–1,800 / study 2,000–3,000。**不要为凑字数注水。**
6. **cheatsheet 是决策层**：决策规则、决策树、权衡矩阵、阈值/默认值、识别信号；不是术语表。
7. **生成后扫描**：`tools/scan_generated_skill.py` 检查提示注入、隐藏 Unicode、权限扩大等风险。

### 输出骨架

```
<skill-name>/
├── SKILL.md                 # 核心框架 + 章节索引 + 主题索引 + 支撑文件索引
├── chapters/
│   ├── ch01-<slug>.md
│   └── ...
├── glossary.md              # 术语 → 定义（Ch N）
├── patterns.md              # 技术/模式：何时用、怎么做、权衡
└── cheatsheet.md            # 决策规则/树/矩阵/阈值/信号
```

### 质量规则（不可违反）

- 抽取结构，不写书摘；保留作者对框架的**原始命名**。
- 密度优先于完整；1000 token 的精确摘要优于 10000 token 的原文摘抄。
- 绝不复制大段原文；引用只用于定位与校准。
- `SKILL.md` 前置最重要的内容；章节按需加载。
- 主题索引是导航核心：没有它，Agent 找不到该读哪章。

---

## 4 · Mode B：人物/主题蒸馏（nuwa-skill 路线）

完整操作手册：[`references/03-nuwa-playbook.md`](references/03-nuwa-playbook.md)
上游原文：[`references/upstream/nuwa-skill/SKILL.md`](references/upstream/nuwa-skill/SKILL.md)

### 适用

- 「蒸馏 XX」「做一个 XX 的视角」「XX 会怎么想」「我需要一个思维顾问」。
- 也可以蒸馏一个**主题**（价值投资、产品克制、反脆弱决策），此时不模拟某个人，而是整理流派共识与分歧。
- 也可以蒸馏**用户自己**或非公众人物（只用用户提供的素材）。

### 六步流程

| 步 | 名称 | 过关条件 | 产物 |
|---|---|---|---|
| 0 | 定题 | 是谁/主题、聚焦什么、用途、素材、档位 | 目录 + 范围 |
| 1 | 先验快照 | 不查资料，写下已有认识与不确定项 | `references/research/00-prior.md` |
| 2 | 采集与封存 | 六路无空白；一手来源过半；批评有专门材料；「和先验不一样」≥8 条 | `01`–`06` 底稿 + `holdout.md` |
| 3 | 提炼 | 招式 5–8、模型 3–7、启发式 5–10、案例卡达标、误读≥2、张力≥2 | 提炼稿 |
| 4 | 成形 | `SKILL.md` ≤350 行；三文件齐全；`quality_check.py` 无 ✗ | `SKILL.md` + `casebook.md` + `voice.md` |
| 5 | 验证 | 封存题不低于裸答；边界测试合格；任务测试有增量 | `FIDELITY.md` |

### 六路调研

1. 著作与长文
2. 长对话与访谈
3. 碎片表达（社交媒体、短文）
4. 他人的评价与批评
5. 重大决策与行动（最值钱）
6. 时间线与近况

**第 4 路是防粉丝滤镜的**：负面评价不足，调研不合格。
**第 5 路要过去时叙事**：哪年、什么处境、有哪些选项、他做了什么、结果、他事后怎么解释。不要写成「他重视实证」。

### 三条最容易被忽略的规则

- **封存件不进最终 Skill**：挑 3–5 件一手材料留作考题，验证前不写进招式/案例/原话。
- **写作与评分必须独立**：写的人不审自己；评分依据必须独立于 Skill（封存件或独立检索到的一手资料）。
- **信息不足不硬造**：宁可交一个标清局限的 60 分，也不交一个看似完美、实际在编的 90 分。

### 输出骨架

```
[person]-perspective/
├── SKILL.md                 # 怎么用我 / 我是谁 / 招式 / 模型 / 启发式 / 误读 / 声音 / 案例索引 / 张力 / 边界
├── FIDELITY.md              # 验证记录
└── references/
    ├── casebook.md
    ├── voice.md
    ├── research/
    │   ├── 00-prior.md
    │   ├── 01-writings.md
    │   ├── 02-conversations.md
    │   ├── 03-expression-dna.md
    │   ├── 04-external-views.md
    │   ├── 05-decisions.md
    │   ├── 06-timeline.md
    │   └── holdout.md
    └── sources/
```

---

## 5 · Mode C：方法论蒸馏（cangjie-skill 路线）

完整操作手册：[`references/04-cangjie-playbook.md`](references/04-cangjie-playbook.md)
上游原文：[`references/upstream/cangjie-skill/SKILL.md`](references/upstream/cangjie-skill/SKILL.md)

### 适用

- 一本书/长视频/播客/课程/访谈里，有大量**可迁移、可执行、可验证**的方法论。
- 目标：拆成原子能力卡，编译成一个入口（single）或「来源路由 + 少量晋级 Skill」（pack）。

### RIA-TV++ 流水线

```
阶段 0   Adler 整书理解              → BOOK_OVERVIEW.md
阶段 1   5 个 extractor 并行/串行     → candidates/
阶段 1.5 三重验证（V1/V2/V3）        → verified / reference / needs_review / rejected
阶段 1.6 独立 Skill 晋级门           → promoted / router
阶段 2   RIA++ 六段能力卡            → Capability Bundle
阶段 3   Zettelkasten 链接           → also_read + GLOSSARY
阶段 4   压力测试（触发/路由/输出）   → test-prompts.json + 回炉
阶段 5   编译与交付                  → single/pack + DIGEST.md + 安装
```

### 三重验证

| 验证 | 问题 | 不通过怎么办 |
|---|---|---|
| **V1 来源充分性** | 可定位的原文，是否足以支持这个候选在限定范围内的内容？ | 标 `needs_review`，补读或标缺口 |
| **V2 可执行性** | 换一组合法输入，能否按方法完成明确任务并核验？ | 纸面演练；信息不足转 `needs_review` |
| **V3 任务增益** | 固化后能减少遗漏、统一口径、稳定交付吗？ | 降为 `reference`，不包装成能力 |

**一处完整说明可以通过**；不要求跨领域出现、不要求作者独创、不要求反常识。

### 晋级门（知识验证 ≠ 独立 Skill）

五条判据：独立意图、独立契约、独立运行（前三条必须通过）；独立复用、独立评测（至少一条通过）。
未晋级的能力**不删除**，保留为来源路由入口内的能力卡，保证「能力不失联」。

### RIA++ 六段

- **R — Reading**：原文引用 ≤150 字（英文 ≤100 词），标章节/页码/时间戳/分 P/集数。
- **I — Interpretation**：用自己的话重写，5–15 行；没读过原书的人能看懂。
- **A1 — Application Example**：原书案例/例题，或**明确标记**的合成演练；不冒充作者经历。
- **A2 — Future Trigger**：用户会在什么情境下需要？语言信号是什么？和相邻能力怎么区分？
- **E — Execution**：输入契约、步骤、判停点、输出契约、完成标准。
- **B — Boundary**：什么时候不要用；作者警告的失败模式；作者盲点；易混淆方法。

### 质量红线

1. 每个 active 能力必须通过全部三重验证。
2. 每张能力卡必须有完整 R/I/A1/A2/E/B 六段。
3. 原文引用 ≤150 字/段（英文 ≤100 词/段）。
4. 每个 active 能力在 `destinations.json` 中恰好一个去向。
5. 晋级 Skill 与路由入口必须互有近邻负例。
6. 编译产物必须通过 `validate_skill_pack.py`。
7. 生成目录只读；检测到本地手改不得静默覆盖。
8. 关键任务覆盖必须有可追溯去向；有重要缺口只能交「明确标注范围的草稿」。

### 输出骨架

```
books/<slug>/
├── PIPELINE_STATE.md
├── BOOK_OVERVIEW.md
├── verified.md
├── coverage-audit.md
├── references.md
├── needs-review.md
├── GLOSSARY.md
├── DIGEST.md
├── candidates/
├── rejected/
└── .cangjie/capabilities/
    ├── verified.yaml
    ├── cards/<slug>.md
    ├── resources/
    ├── destinations.json
    └── book/{overview.md,glossary.md}
```

---

## 6 · Mode D：混合蒸馏

完整操作手册：[`references/05-hybrid-playbook.md`](references/05-hybrid-playbook.md)

### 什么时候用

- 一份资料既想「查」，又想「照着做」，还想「用作者的口吻解释」。
- 多本书/多个人要合成一个领域知识库。
- 已有 Mode A 的章节库，想再补一层 Mode C 的能力卡；或已有 Mode B 的人物 Skill，想接入具体方法论。

### 推荐组合

| 组合 | 结构 | 适合 |
|---|---|---|
| **A + C** | 章节知识层（A）+ 能力卡层（C）+ 路由入口 | 技术书既要查阅又要执行 |
| **B + C** | 人物层（B）+ 能力卡层（C）+ 共用案例库 | 人物既要有判断方式，又要有可执行步骤 |
| **A + B + C** | 路由入口 + 章节层 + 能力层 + 人物层 | 完整「领域操作系统」 |

### 混合的三条硬规则

1. **单一事实源**：能力卡与章节不得各写一份互相矛盾的定义；术语以 `GLOSSARY.md` 为准。
2. **触发不打架**：每个子 Skill 的 `description` 必须写「何时用 + 何时不用 + 与相邻 Skill 的区分」，并做跨 Skill 混淆测试。
3. **不重复蒸馏**：先用 Mode C 的能力卡作为方法层，再把 Mode A 的章节作为证据层；不要同一段内容写两遍。

---

## 6.5 · Mode E：技能创建（skill-creator + superpowers 路线）

完整操作手册：[`references/11-skill-creation-playbook.md`](references/11-skill-creation-playbook.md)
上游原文：[`references/upstream/skill-creator/SKILL.md`](references/upstream/skill-creator/SKILL.md)、
[`references/upstream/superpowers/skills/writing-skills/SKILL.md`](references/upstream/superpowers/skills/writing-skills/SKILL.md)

### 适用

- 「把这个流程做成技能」「帮我造一个 skill」「写个 SKILL.md」
- 有件事你每次都要重新教 Agent，想固化成可复用能力
- 已有技能要加评测、要优化触发率、要做版本对比

### 铁律

```
NO SKILL WITHOUT A FAILING TEST FIRST
```

先跑基线场景，看 Agent 在没有技能时怎么出错、用什么理由自我合理化；
再写技能；再验证它能让 Agent 合规。新建与修改同样适用。

### 主流程

| 步 | 动作 | 过关条件 |
|---|---|---|
| 0 | 判断该不该做成技能 | 不是一次性、不是别处已有、不是项目专有约定、不能用正则强制 |
| 1 | 采集意图（对话里已有的先抽，缺口再问） | 做什么、何时触发、输出格式、是否要测试 |
| 2 | 访谈与调研 | 边界、IO 格式、示例、成功标准、依赖都说清 |
| 3 | 跑基线场景并记录失败原话 | 有具体失败证据 |
| 4 | 起草 `SKILL.md` | description 写触发条件不写工作流摘要；正文 <500 行 |
| 5 | 造测试 prompt（该触发/模糊/不该触发/近邻） | 四类齐全 |
| 6 | with-skill 与 baseline 同轮双跑 | 每 prompt 两臂 |
| 7 | 评分、聚合、打开 viewer | 量化 + 定性都有 |
| 8 | 按反馈重写并全量重跑 | 修好且无回归 |
| 9 | 堵漏洞 | 每条合理化说辞都有显式反制 |
| 10 | 优化 description | 命中率升、误触发不升 |
| 11 | 打包与安装 | `quick_validate.py` 通过 |

### 关键执行点

1. **description 是唯一触发机制**：宿主只常驻 name + description；正文写得再好，description 不对就等于没写。
2. **description 只写何时用**，不写步骤摘要——否则 Agent 会照着摘要做而不读正文。
3. **技能粒度**：一个技能一个意图；跨意图用编排者，不合并成巨无霸。
4. **脚本要用解释器调用**（`bash scripts/x.sh`），不要裸路径，防止打包时丢可执行位。
5. **一个优秀示例胜过多个平庸示例**，不要用 5 种语言各写一遍。
6. **改一处只改一处**，否则无法归因。

### 输出骨架

```
<skill-name>/
├── SKILL.md            # 触发 + 正文（<500 行）
├── references/         # 重文档，按需加载
├── scripts/            # 确定性/重复任务
└── assets/             # 仅在真的要产出文件时才建；空目录不要提交
```

### 质量红线

- 没跑基线就写技能 → 违反铁律
- 没有失败证据就宣称技能有效 → 不允许
- 只测正向场景 → 部署后必然乱触发
- 改了技能没做回归 → 破坏其他场景
- 文件写成功就宣称完成 → 必须行为验证

---

## 6.6 · Mode F：技能提取（增量三判据 + 六步）

完整操作手册：[`references/12-skill-extraction-playbook.md`](references/12-skill-extraction-playbook.md)
上游原文：[`references/upstream/nuwa-skill/references/extraction-framework.md`](references/upstream/nuwa-skill/references/extraction-framework.md)

### 适用

- 「从这些材料里提取可复用的东西」「把这套方法沉淀下来」
- 对象不只是人：团队、代码库、领域、自己的经验都可以
- 已有大量材料，但不想只做摘要

### 唯一判据：增量

> 这个技能值钱的地方，是模型不看它就答不出来、答不准、答得浅的那部分。

| 增量类型 | 定义 |
|---|---|
| **推翻** | 大众印象与模型先验是错的，一手材料说的是另一回事 |
| **加深** | 先验方向对但是空的，现在有具体案例、条件、原话、出处 |
| **新增** | 先验里根本没有的招式、决策、转折 |

**模型本来就知道的（芒格讲逆向、乔布斯讲专注）写三百行也没有增量。**

### 六步

| 步 | 名称 | 过关条件 |
|---|---|---|
| 1 | 先验快照 | 不查资料写下已有认识与不确定项 |
| 2 | 六路采集 + 封存 | 六路无空白；一手过半；批评有专门材料；「和先验不一样」≥8 条 |
| 3 | 提炼 | 招式 5–8、模型 3–7、启发式 5–10、案例卡达标、误读 ≥2、张力 ≥2 |
| 4 | 成形 | `SKILL.md` ≤350 行；三文件齐全；机检无 ✗ |
| 5 | 验证 | 封存题不低于裸答；边界合格；任务有增量 |
| 6 | 交付 | 安装 + `FIDELITY.md` + 更新分支 |

### 对象替换表

| 对象 | 第 5 路（重大决策）替换成 | 产物命名 |
|---|---|---|
| 人物 | 重大决策与行动 | `[person]-perspective` |
| 团队/公司 | 复盘、决策记录、离职访谈 | `[org]-operating-system` |
| 代码库 | 重构/事故修复/依赖替换的 PR 讨论 | `[repo]-conventions` |
| 领域 | 流派争论、失败案例 | `[topic]-framework` |
| 自己 | 错误日志、纠正过的判断 | `[your]-playbook` |

### 三条最容易被忽略的规则

1. **封存件不进最终技能**：验证前不写进招式/案例/原话
2. **写作与评分独立**：写的人不审自己
3. **信息不足不硬造**：宁可交标清局限的 60 分

---

## 6.7 · Mode G：多技能合并（hermes-skill-consolidate 路线）

完整操作手册：[`references/13-skill-merge-playbook.md`](references/13-skill-merge-playbook.md)
上游原文：[`references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/SKILL.md`](references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/SKILL.md)

### 适用

- 「这两个技能重叠了」「合并一下」「整理我的技能库」
- 「这个大技能该拆开」「这个技能该废弃」
- 「几个技能共用一段说明，想抽出来」

### 不适用

- 只想盘点、找重复 → 用 `hermes-skill-audit`（只读）
- 想新建一个无关技能 → Mode E
- 没解决引用/回滚/替代行为就想删 → 不允许
- 任务是安装/更新/发布，而不是重构 → 不是本模式

### 五个阶段

```
Phase A 只读规划 → 显式批准 → Phase B 快照+暂存+校验
→ Phase C 可逆切换 → Phase D 验证 → Phase E 验收 或 回滚
```

### 最不具破坏性的设计优先级

1. 保持分开，澄清触发
2. 抽共享参考
3. 建公共基座或显式编排者
4. 废弃明显被取代的技能（保留回滚）
5. 真重复才合并为一个 canonical
6. 伞形技能过大才拆分

**目标是更清晰的行为，不是更少的技能数。**

### 安全契约（不可让步）

- Phase A 零变更
- 合并前必须有具体重叠证据（触发/反向触发/工具/工作流/输出/引用/观察到的职责），**名字像不算**
- **安全边界不同默认不合并**（只读 vs 会改状态、常规 vs 破坏性恢复、不同凭据范围、不同批准门）
- 安全单调：不得为方便而扩大工具/凭据/文件系统/网络/破坏能力
- 写入前需第二次针对精确方案的批准；方案实质变化则批准失效
- 写入前建快照并校验，快照放在在线技能树之外
- 替代内容暂存在在线树之外，校验通过才切换
- 首次切换不永久删除原件
- 校验失败/引用不全/快照缺失/路径歧义 → 停止
- 未安装、未验证、未完成行为检查 → 不得宣称合并成功

### 关系判定（只能选一个）

`CONFIRMED DUPLICATE` / `LIKELY REDUNDANT` / `PARTIAL OVERLAP` / `COMPLEMENTARY` /
`PARENT OR ORCHESTRATOR` / `SHARED REFERENCE CANDIDATE` / `INTENTIONALLY SEPARATE` /
`INSUFFICIENT EVIDENCE`

只有 material trigger / workflow / output / safety 全部功能等价，才可判 `CONFIRMED DUPLICATE`。

### 阶段结论

`NO CHANGE RECOMMENDED` / `PLAN READY FOR APPROVAL` / `BLOCKED` /
`APPLIED AND VERIFIED` / `ROLLED BACK`

**规划阶段禁止**使用 `APPLIED AND VERIFIED`。

---

## 7 · 质量红线（所有模式）

1. **不凭记忆蒸馏**：没有源文本就停下来要，不用模型记忆替代原文。
2. **不把摘要当结构**：框架名、条件、步骤、边界、反模式，一个都不能少。
3. **不编造引语**：引语必须查得到原文；查不到就不加引号。
4. **不掩盖矛盾**：材料冲突就并列保留，不替作者/人物调和。
5. **不虚报覆盖**：没有对照原书任务清单，不说「零遗漏」。
6. **不把纸面演练当实测**：`walkthrough` 不等于宿主执行；未跑就标 `NOT_RUN`。
7. **不把 Skill 自评当验证**：评分依据必须独立于被测 Skill。
8. **不跳过诱饵测试**：只测正向，Skill 一定「看起来很好」，部署后会乱触发。
9. **不泄露隐私与路径**：产物不出现本机绝对路径；非公众人物先提醒征得同意。
10. **不公开版权书派生 Skill**：第三方版权书默认私有；除非用户确认有权公开。
11. **不静默覆盖生成目录**：检测到本地手改，必须让用户三选一。
12. **不交付未验证的版本**：没有压测结果，只能交「草稿」，不能宣称完成。
13. **不跳过失败基线**（Mode E）：没看到 Agent 在没有技能时失败，就不知道技能该教什么。
14. **不把常识当增量**（Mode F）：模型本来就知道的内容写再多也没有价值。
15. **不为合并而合并**（Mode G）：安全边界不同默认保持分开；证明重叠是合并的前提。
16. **不在无快照时改在线技能**（Mode G）：任何写入前必须有已验证的回滚点。
17. **不因文件写成就宣布成功**（所有模式）：写入成功 ≠ 行为成功。
18. **不精简上游原文**：整合层可以重写、可以加索引，但归档的上游正文一字不删（只允许去重与排版）。

---

## 8 · 输出命名与安装

### 命名

- 文档 Skill：`{author-lastname}-{core-concept}` 或书名 kebab-case，例如 `cialdini-influence`、`designing-data-intensive-apps`。
- 人物 Skill：`[person]-perspective`，例如 `munger-perspective`。
- 主题 Skill：`[topic]-framework`，例如 `value-investing-framework`。
- 方法论 Skill：能力卡 slug 用 kebab-case；编译入口用书名/主题 slug。
- 组织/代码库/个人 Skill：`[org]-operating-system`、`[repo]-conventions`、`[your]-playbook`。
- 本技能自身目录：`luzzy-distill_skill`（按用户指定保留下划线）；frontmatter 的 `name` 使用规范 kebab-case：`luzzy-distill-skill`。

> 目录名与 frontmatter name 不一致是刻意的：目录名服从用户指定的命名规范（下划线），
> frontmatter 服从 Agent Skills 规范（kebab-case）。宿主严格按 frontmatter 加载时以 `luzzy-distill-skill` 为准。

### 安装位置

| 宿主 | 用户级 | 项目级 |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| 跨 Agent | `~/.agents/skills/` | `.agents/skills/` |
| Copilot CLI | `~/.copilot/skills/` 或 `~/.agents/skills/` | `.github/skills/` |
| Hermes Agent | `$HERMES_HOME/skills/<category>/` | `.hermes/skills/<category>/`（需 trust） |
| OpenClaw | `${OPENCLAW_STATE_DIR:-~/.openclaw}/skills/` | `.agents/skills/` 或 `skills/` |
| OpenCode | `~/.config/opencode/skills/` 或 `~/.agents/skills/` | `.opencode/skills/` |

安装后：Claude Code 重启会话；Copilot CLI 运行 `/skills reload`；其他宿主开新会话或用其 `skills list` 验证。

---

## 9 · 常用命令

以下命令里的 `$SKILL` 指本技能根目录。先按实际位置设置（Windows PowerShell 用 `$env:SKILL`，
并注意路径分隔符用 `/` 或 `\\`）：

```bash
# 在技能根目录下执行时，POSIX shell 用：
SKILL="$(pwd)"

# 在技能根目录下执行时，PowerShell 用：
$SKILL = (Get-Location).Path

# 或者直接写你自己的技能根目录，例如：
# SKILL="/path/to/luzzy-distill_skill"
```

### 环境自检

```bash
python "$SKILL/scripts/doctor.py"
```

### 阶段 10：收尾机检

```bash
# 可传播性 / 命名 / 排版 / 前置条件表一致性
python "$SKILL/scripts/check_portability.py" <技能目录>
python "$SKILL/scripts/check_portability.py" <技能目录> --strict   # warning 也算失败

# 检查器自测：改过规则后必跑，证明每条规则真的会触发
python "$SKILL/scripts/selftest_check_portability.py"
```

### Mode A：文档抽取

```bash
python "$SKILL/vendor/book-to-skill/scripts/extract.py" <文件/目录/glob> --mode text --install-missing ask
python "$SKILL/vendor/book-to-skill/scripts/extract.py" <文件/目录/glob> --mode technical --install-missing ask
python "$SKILL/vendor/book-to-skill/scripts/extract.py" --check
```

### Mode A：生成后扫描与宿主校验

```bash
python "$SKILL/vendor/book-to-skill/tools/scan_generated_skill.py" <生成的skill目录>
python "$SKILL/vendor/book-to-skill/tools/validate_skill.py" <生成的skill目录> --lens claude
```

### Mode B：调研汇总与结构质检

```bash
python "$SKILL/vendor/nuwa-skill/scripts/merge_research.py" <人物skill目录>
python "$SKILL/vendor/nuwa-skill/scripts/quality_check.py" <人物skill目录>
```

### Mode C：自检、编译、校验

```bash
python "$SKILL/vendor/cangjie-skill/scripts/cangjie.py" doctor
python "$SKILL/vendor/cangjie-skill/scripts/cangjie.py" compile \
  --bundle <book>/.cangjie/capabilities --out dist/<slug> --output auto
python "$SKILL/vendor/cangjie-skill/scripts/validate_skill_pack.py" <编译产物目录>
```

### 统一校验

```bash
python "$SKILL/scripts/validate_output.py" <产物目录> --mode document|persona|method|hybrid
```

### Mode E：技能创建与评测

```bash
# 校验一个新技能的结构
python "$SKILL/references/upstream/skill-creator/scripts/quick_validate.py" <技能目录>

# 跑评测（with-skill vs baseline）
python "$SKILL/references/upstream/skill-creator/scripts/run_eval.py" --help
python "$SKILL/references/upstream/skill-creator/scripts/run_loop.py" --help

# 聚合基准、生成报告、优化 description、打包
python "$SKILL/references/upstream/skill-creator/scripts/aggregate_benchmark.py" --help
python "$SKILL/references/upstream/skill-creator/scripts/generate_report.py" --help
python "$SKILL/references/upstream/skill-creator/scripts/improve_description.py" --help
python "$SKILL/references/upstream/skill-creator/scripts/package_skill.py" <技能目录> <输出目录>

# 可视化评审页
python "$SKILL/references/upstream/skill-creator/eval-viewer/generate_review.py" --help
```

### Mode F：提取阶段的机检

```bash
python "$SKILL/vendor/nuwa-skill/scripts/merge_research.py" <产物目录>
python "$SKILL/vendor/nuwa-skill/scripts/quality_check.py" <产物目录>
```

### Mode G：合并前的只读体检与快照

```bash
# 只读审计（找重叠、陈旧、断链、死重）
# 按 references/upstream/hermes-field-kit/skills/hermes-skill-audit/SKILL.md 执行

# 回滚快照（只写备份，不改在线技能）
python "$SKILL/references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/scripts/snapshot_skills.py" --help

# 校验暂存结果
python "$SKILL/references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/scripts/validate_bundle.py" --help
```

> 合并是**写操作**。本工作区只提供上游工具与流程，不代替你做批准决定；
> 具体执行必须按 `references/13-skill-merge-playbook.md` 的批准门走。

---

## 10 · 参考文件索引

| 文件 | 什么时候读 |
|---|---|
| [`references/00-routing-matrix.md`](references/00-routing-matrix.md) | 不确定该用哪种模式、或要在多模式间做取舍 |
| [`references/01-unified-pipeline.md`](references/01-unified-pipeline.md) | 需要看 10 阶段的完整输入/输出/验收标准 |
| [`references/02-book-playbook.md`](references/02-book-playbook.md) | 执行 Mode A 的完整步骤 |
| [`references/03-nuwa-playbook.md`](references/03-nuwa-playbook.md) | 执行 Mode B 的完整步骤 |
| [`references/04-cangjie-playbook.md`](references/04-cangjie-playbook.md) | 执行 Mode C 的完整步骤 |
| [`references/05-hybrid-playbook.md`](references/05-hybrid-playbook.md) | 执行 Mode D、组合多个产物 |
| [`references/06-quality-gates.md`](references/06-quality-gates.md) | 交付前逐项验收、压测、评分 |
| [`references/07-templates.md`](references/07-templates.md) | 需要计划书、来源清单、覆盖审计、保真度报告模板 |
| [`references/08-legal-ethics.md`](references/08-legal-ethics.md) | 版权、隐私、人物蒸馏、发布范围 |
| [`references/09-source-inventory.md`](references/09-source-inventory.md) | 查收录结构、文件映射、graphify 各目录用途 |
| [`references/10-troubleshooting.md`](references/10-troubleshooting.md) | 环境、依赖、扫描件、大书、中文、触发失败 |
| [`references/11-skill-creation-playbook.md`](references/11-skill-creation-playbook.md) | 执行 Mode E：造新技能、跑评测、优化触发 |
| [`references/12-skill-extraction-playbook.md`](references/12-skill-extraction-playbook.md) | 执行 Mode F：从材料提取增量并固化 |
| [`references/13-skill-merge-playbook.md`](references/13-skill-merge-playbook.md) | 执行 Mode G：合并/拆分/废弃/抽公共参考 |
| [`references/14-index-and-map.md`](references/14-index-and-map.md) | **总索引**：按意图找文件、看文件地图、四类问题最短答案 |
| [`references/15-merge-record.md`](references/15-merge-record.md) | 2.0.0 合并记录：逐动作、逐校验、刻意保留的重复、未验证项 |
| [`references/16-update-and-portability-playbook.md`](references/16-update-and-portability-playbook.md) | **阶段 10 收尾**：更新机制、可传播性、命名与排版 |

### 上游完整原文

| 目录 | 内容 |
|---|---|
| [`references/upstream/book-to-skill/`](references/upstream/book-to-skill/) | 完整 `SKILL.md`、中文 README、架构/用法/安装/FAQ/性能文档、LICENSE |
| [`references/upstream/nuwa-skill/`](references/upstream/nuwa-skill/) | 完整 `SKILL.md`、8 份 references、**15 个成品 examples**、多语言 README、素材、LICENSE |
| [`references/upstream/cangjie-skill/`](references/upstream/cangjie-skill/) | 完整 `SKILL.md`、9 份 methodology、5 个 extractor、5 个模板、全部 schema、LICENSE |
| [`references/upstream/skill-creator/`](references/upstream/skill-creator/) | 完整 `SKILL.md`（33KB）、3 个 agents、9 个 scripts、eval-viewer（含 45KB viewer.html）、schemas、LICENSE |
| [`references/upstream/superpowers/`](references/upstream/superpowers/) | 完整 15 个技能（`writing-skills` 107KB 含 8 份 references）、`docs/`（含移植指南 52KB）、多宿主 plugin 配置、hooks、tests、LICENSE |
| [`references/upstream/hermes-field-kit/`](references/upstream/hermes-field-kit/) | 完整 20 个技能（`hermes-skill-consolidate`/`hermes-skill-audit` 为核心）、`schemas/`、`scripts/`、`templates/`、`tests/`、LICENSE |

### 跨仓知识图谱引擎

| 目录 | 内容 |
|---|---|
| [`vendor/graphify/`](vendor/graphify/) | 完整引擎源码、平台 skill 正文与 references、测试、样例图谱、设计文档；可直接 `pip install ./vendor/graphify` |

### 可运行上游代码

| 目录 | 内容 |
|---|---|
| [`vendor/book-to-skill/`](vendor/book-to-skill/) | 抽取器与校验工具 |
| [`vendor/nuwa-skill/`](vendor/nuwa-skill/) | 调研汇总、结构质检、字幕处理脚本 |
| [`vendor/cangjie-skill/`](vendor/cangjie-skill/) | 能力卡编译与校验；`methodology/`/`extractors/`/`templates/` 已去重，见 `DEDUP.md` |

---

## 11 · 版本与来源

- 整合版本：**2.0.0**（2026-11-15）
  - 1.0.0（2026-11-13）：三条蒸馏路线（A/B/C/D）+ graphify
  - 2.0.0（2026-11-15）：新增 Mode E（技能创建）、Mode F（技能提取）、Mode G（多技能合并）；工作区由 `luzzy-distill_knowledge` 更名为 `luzzy-distill_skill`
- 2.1.0（2026-11-16）：新增阶段 10「收尾」——更新机制（U 组）、可传播性（P 组）、命名与排版（N 组）；新增 `scripts/check_portability.py`、其自测脚本与两份收尾报告模板；补齐 `SKILL.md` 前置条件表；执行型文件清零本机绝对路径；命令统一为 `python`（`10-troubleshooting.md` 保留 `python3` 用于说明平台差异）
- 上游版本（以克隆时点为准）：
  - `book-to-skill`：master 分支，`e7bb659`
  - `nuwa-skill`：`2.0.1`，`73b6f2d`（2026-11-14，含 15 个 examples）
  - `cangjie-skill`：`2.5.0`，`a28de55`
  - `graphify`：`v8` 分支，`d4a5b32`（`0.9.109`）
  - `skill-creator`：本地随附版本（原为本机独立技能目录，已并入本技能）
  - `superpowers`：`7.0.2`，`22f0b46`（2026-11-03）
  - `hermes-field-kit`：`0.2.0`，`367f8a3`（2026-09-09）
- 版本号、commit、许可证与版权归属统一登记在根目录 [`notice-source.md`](notice-source.md)；完整许可证文本见各目录。
- 本技能是整合层，不改变上游许可证；分发时保留各目录的 LICENSE 与 NOTICE。

> 设计原则：**先结构，后压缩；先证据，后表达；先验证，后交付。**
