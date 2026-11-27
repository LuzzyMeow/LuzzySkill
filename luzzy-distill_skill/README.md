# luzzy-distill_skill

> 一个把「资料」「经验」和「已有技能」变成 **Agent 能直接调用的能力** 的整合型元技能。
> 完整整合 7 个上游来源、7 条路线，上游原文一字不删（只做去重与排版）。

## 0. 七条路线一览

| 模式 | 你手里有什么 | 你会得到什么 |
|---|---|---|
| **A · 文档蒸馏** | 一本书、一份规范、一堆文档 | 章节化知识库 + 术语/模式/决策速查 |
| **B · 人物/主题蒸馏** | 一个人名、一个主题、一句模糊需求 | 可运行的人物技能 + 案例库 + 保真度报告 |
| **C · 方法论蒸馏** | 长内容里的可执行方法 | RIA++ 原子能力卡 + 可编译包 |
| **D · 混合蒸馏** | 既要知识又要执行还要口吻 | 路由入口 + 多层结构 + 统一评测 |
| **E · 技能创建** | 一段你会做、但要反复讲的经验 | 经基线测试与双跑评测验证的新技能 |
| **F · 技能提取** | 任意一手材料 | 带增量判据与独立验证的可复用技能 |
| **G · 多技能合并** | 几个重叠/臃肿/该废弃的技能 | 更清晰的行为结构（可逆、有快照、有验证） |

不确定走哪条？看 [`references/14-index-and-map.md`](references/14-index-and-map.md)。

---

## 1. 这是什么

大多数「读书/总结」工具做的是**压缩**：把一本书压成几千字摘要。
本技能做的是**编译**：把资料里的框架、原则、决策规则、反模式、案例、语气，编译成 Agent 下次遇到真实问题时可调用的结构。

它解决七类不同的问题：

| 你的问题 | 走哪条路线 | 产物 |
|---|---|---|
| 「这本书以后能随取随用」 | **Mode A · 文档蒸馏** | 核心框架 + 章节库 + 术语/模式/决策速查 |
| 「用某人的方式看问题」 | **Mode B · 人物/主题蒸馏** | 人物 Skill + 案例库 + 原话库 + 保真度报告 |
| 「把方法论拆成能执行的能力」 | **Mode C · 方法论蒸馏** | RIA++ 能力卡 + 可编译 Skill 包 |
| 「知识、方法、人物都要」 | **Mode D · 混合蒸馏** | 路由入口 + 三层结构 + 统一评测 |
| 「这件事我每次都重新教，想固化成技能」 | **Mode E · 技能创建** | 带基线测试与双跑评测的新技能 |
| 「从这些材料里把模型不知道的抽出来」 | **Mode F · 技能提取** | 带增量判据与封存验证的技能 |
| 「几个技能重了/乱了/该拆」 | **Mode G · 多技能合并** | 可逆、有快照、经验证的结构 |

---

## 2. 七条路线怎么选

```
有文档/转写稿
  ├─ 想查阅/学习 → A
  ├─ 想执行/拆方法 → C
  ├─ 想模拟作者 → B
  └─ 多者都要/多源 → D
有一个人/主题 → 想他的视角 → B
有困惑没有人名 → B 的诊断分支
有一段会做但每次都要重讲的事 → E
有一堆材料，要「提取模型不知道的部分」 → F
已经有好几个技能，要合并/拆分/废弃 → G
```

完整决策表见 [`references/00-routing-matrix.md`](references/00-routing-matrix.md)。

---

## 3. 目录结构

```
luzzy-distill_skill/
├── SKILL.md                     # 统一入口：路由 + 10 阶段 + 质量红线
├── README.md                    # 本文件
├── notice-source.md             # 上游版本/commit/许可证/收录与去重边界
├── references/
│   ├── 00-routing-matrix.md     # 路线选择
│   ├── 01-unified-pipeline.md   # 10 阶段总控
│   ├── 02-book-playbook.md      # Mode A 执行手册
│   ├── 03-nuwa-playbook.md      # Mode B 执行手册
│   ├── 04-cangjie-playbook.md   # Mode C 执行手册
│   ├── 05-hybrid-playbook.md    # Mode D 组合
│   ├── 06-quality-gates.md      # 验收与测试
│   ├── 07-templates.md          # 模板库
│   ├── 08-legal-ethics.md       # 版权/隐私/伦理
│   ├── 09-source-inventory.md   # 收录结构/文件映射/graphify 目录用途
│   ├── 10-troubleshooting.md    # 排障
│   ├── 11-skill-creation-playbook.md   # Mode E 技能创建
│   ├── 12-skill-extraction-playbook.md # Mode F 技能提取
│   ├── 13-skill-merge-playbook.md      # Mode G 多技能合并
│   ├── 14-index-and-map.md             # 总索引与内容地图
│   ├── 15-merge-record.md              # 2.0.0 合并记录（可复核）
│   ├── 16-update-and-portability-playbook.md  # 阶段 10 收尾
│   └── upstream/                # 七个上游的完整原文（不删减）
│       ├── book-to-skill/
│       ├── nuwa-skill/
│       ├── cangjie-skill/
│       ├── skill-creator/       # 原独立技能，已并入
│       ├── superpowers/         # 含 skills/writing-skills
│       └── hermes-field-kit/    # 含 hermes-skill-consolidate / -audit
├── vendor/                      # 可直接运行的上游脚本与引擎
│   ├── book-to-skill/
│   ├── nuwa-skill/
│   ├── cangjie-skill/
│   └── graphify/                # 跨仓知识图谱引擎（完整源码，可直接 pip install）
├── scripts/
│   ├── doctor.py                # 环境自检
│   ├── validate_output.py       # 统一产物校验
│   ├── check_portability.py     # 阶段 10：可传播性 / 命名 / 排版机检
│   └── selftest_check_portability.py  # 检查器的反向测试（改规则后必跑）
└── templates/                   # 计划书/来源清单/覆盖审计/保真度/上游更新/可传播性报告
```

### 为什么既有 `references/upstream/` 又有 `vendor/`

- `references/upstream/`：**给人/Agent 读的完整方法论文本**，用于执行时查阅，保证「不精简」。
- `vendor/`：**可运行代码**，用于抽取、质检、编译、校验。
- 两者都保留上游 LICENSE 与来源说明。

### 去重口径

本工作区只做**字节级去重**，不删任何独有内容：

| 处理 | 对象 | 说明 |
|---|---|---|
| 保留全部 | 7 个上游 `references/upstream/` | 含 nuwa 的 15 个成品示例、宣传素材、多语言 README |
| 删除重复 | `vendor/cangjie-skill/` 下 `methodology/`、`extractors/`、`templates/` 共 19 个文件 | 与 `references/upstream/cangjie-skill/` **逐字节相同**；详见 `vendor/cangjie-skill/DEDUP.md` |
| 改名 | 各上游仓库根的 `AGENTS.md` → `AGENTS.upstream.md` | 防止归档目录的 AGENTS 指令越界生效；内容一字未改 |
| 保留 | graphify 的打包必需重复文件 | `pyproject.toml` 按确切路径读取，删了就无法 `pip install` |

`vendor/graphify/` 的角色不同：它不是蒸馏路线，而是**跨文档/跨仓的结构化层**，可挂在 Mode A 或 Mode D 之后。它去掉了宣传图、29 语种 README 翻译和可再生的 `graph.html`，其余内容与代码完整保留；打包必需的字节重复文件（多宿主 references、生成器快照）保持原位，因此可以直接安装：

```bash
pip install ./vendor/graphify        # 或 pip wheel ./vendor/graphify
graphify install --platform codex    # 把 skill 写到 ~/.codex/skills/graphify/
```

重复关系与 canonical 路径见 `notice-source.md` 第 5 节。

---

## 4. 安装

把整个目录放到宿主扫描的 skills 目录：

| 宿主 | 用户级 | 项目级 |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| 跨 Agent | `~/.agents/skills/` | `.agents/skills/` |
| Copilot CLI | `~/.copilot/skills/` 或 `~/.agents/skills/` | `.github/skills/` |
| Hermes | `$HERMES_HOME/skills/<category>/` | `.hermes/skills/<category>/` |
| OpenClaw | `${OPENCLAW_STATE_DIR:-~/.openclaw}/skills/` | `.agents/skills/` 或 `skills/` |
| OpenCode | `~/.config/opencode/skills/` 或 `~/.agents/skills/` | `.opencode/skills/` |

### 依赖

| 依赖 | 必需 | 缺失后果（可观察症状） | 安装 |
|---|---|---|---|
| Python 3.10+ | 是 | 报 `SyntaxError` 或 `python: command not found` | 系统包管理器或 python.org |
| PyYAML | 是 | 报 `ModuleNotFoundError: No module named 'yaml'` | `python -m pip install pyyaml` |
| pdftotext（poppler） | 否 | PDF 走 pypdf 降级；扫描件抽出空文本 | `apt install poppler-utils` / `choco install poppler` |
| docling | 否 | DOCX/复杂版面降级为纯文本，表格结构丢失 | `python -m pip install docling` |
| ebooklib / python-docx / trafilatura | 否 | 对应格式降级到内置解析器 | `python -m pip install ebooklib python-docx trafilatura` |
| Calibre | 否 | MOBI/AZW3 报「格式不支持」 | https://calibre-ebook.com |
| `gh` CLI | 否 | 同类仓库搜索改用 REST API 或网页 | `winget install GitHub.cli` / `brew install gh` |

- 解释器：Windows 通常只有 `python`，macOS/Linux 上是 `python3`；本文命令统一写 `python`。
- 只装「必需」两项即可跑通核心流程；缺可选依赖只降级，不报错。
- 自检：

```bash
python scripts/doctor.py
```

### 命名说明

目录名按用户要求保留 `luzzy-distill_skill`（下划线）；
`SKILL.md` 的 `name` 使用 Agent Skills 规范要求的 kebab-case：`luzzy-distill-skill`。
如果宿主严格按 frontmatter 名称加载，以 `luzzy-distill-skill` 为准。

---

## 5. 快速使用

### Mode A：一本书 → 可查阅的 Skill

```bash
python vendor/book-to-skill/scripts/extract.py "<path-to-book>.pdf" --mode technical --install-missing ask
```

然后按 [`references/02-book-playbook.md`](references/02-book-playbook.md) 生成章节、术语、模式、cheatsheet。

### Mode B：一个人 → 思维操作系统

按 [`references/03-nuwa-playbook.md`](references/03-nuwa-playbook.md)：
先验快照 → 六路采集 → 封存 → 提炼 → 成形 → 验证。

```bash
python vendor/nuwa-skill/scripts/quality_check.py <person-skill-dir>
```

### Mode C：一本书/视频 → 能力卡

```bash
python vendor/cangjie-skill/scripts/cangjie.py doctor
python vendor/cangjie-skill/scripts/cangjie.py compile \
  --bundle <book>/.cangjie/capabilities --out dist/<slug> --output auto
python vendor/cangjie-skill/scripts/validate_skill_pack.py <dist-dir>
```

### Mode D：混合蒸馏

按 [`references/05-hybrid-playbook.md`](references/05-hybrid-playbook.md) 组合 A+B+C；
核心是单一事实源、触发不打架、不重复蒸馏。

### Mode E：从零造一个技能

按 [`references/11-skill-creation-playbook.md`](references/11-skill-creation-playbook.md)。

```bash
# 先跑基线，再写技能，然后双跑评测
python references/upstream/skill-creator/scripts/quick_validate.py <新技能目录>
python references/upstream/skill-creator/scripts/run_eval.py --help
python references/upstream/skill-creator/scripts/package_skill.py <新技能目录> <输出目录>
```

铁律：**没有失败的测试，不写技能。**

### Mode F：从材料里提取可复用技能

按 [`references/12-skill-extraction-playbook.md`](references/12-skill-extraction-playbook.md)。

```bash
python vendor/nuwa-skill/scripts/merge_research.py <产物目录>
python vendor/nuwa-skill/scripts/quality_check.py <产物目录>
```

判据：只保留「推翻 / 加深 / 新增」三类增量。

### Mode G：合并多个技能

按 [`references/13-skill-merge-playbook.md`](references/13-skill-merge-playbook.md)。

```bash
# 回滚快照（只写备份，不改在线技能）
python references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/scripts/snapshot_skills.py --help
# 校验暂存结果
python references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/scripts/validate_bundle.py --help
```

流程：只读规划 → 显式批准 → 快照 → 暂存 → 可逆切换 → 行为验证 → 验收/回滚。

### 统一校验

```bash
python scripts/validate_output.py <产物目录> --mode document|persona|method|hybrid
```

### 阶段 10：收尾（更新 / 可传播 / 命名排版）

按 [`references/16-update-and-portability-playbook.md`](references/16-update-and-portability-playbook.md)。

```bash
# 可传播性 + 命名 + 排版 机检（P 组与 N 组）
python scripts/check_portability.py .
python scripts/check_portability.py . --strict   # 警告也算失败
```

三组必做：

| 组 | 内容 | 报告模板 |
|---|---|---|
| U | 拉上游 **并行** 搜索同类仓库，列本地改动，冲突三选一 | `templates/upstream-update-report.md` |
| P | 零绝对路径、前置条件表、陌生路径实测 | `templates/portability-report.md` |
| N | 文件名统一、标题不跳级、精度红线 | 同上 |

触发词：「检查上游更新」「帮我更新这个 skill」「有没有更好的替代」「这个 skill 能发给别人用吗」。

---

## 6. 设计原则

1. **先结构，后压缩**：不是摘要，是可调用的框架/步骤/边界。
2. **先证据，后表达**：每个框架、案例、引语都要能追溯。
3. **先验证，后交付**：没有压测，只能交草稿。
4. **单一事实源**：混合模式下，术语/案例/规则只有一个定义处。
5. **渐进披露**：`SKILL.md` 是入口；详情在 `references/`；代码在 `vendor/`。
6. **能力不失联**：未晋级的能力不删除，保留为路由入口内的能力卡。
7. **诚实优先**：信息不足就标注，不硬造；未实测就标 `NOT_RUN`。
8. **先失败，后写作**（E）：没看到 Agent 在没有技能时出错，就不知道技能该教什么。
9. **增量优先**（F）：模型本来就知道的内容不占篇幅。
10. **安全单调**（G）：合并可以减重复，不能减保护。
11. **上游原文不精简**：归档正文一字不删，只允许去重与排版。

---

## 7. 与上游的关系

| 上游 | 版本 | 许可 | 本技能的角色 |
|---|---|---|---|
| [book-to-skill](https://github.com/virgiliojr94/book-to-skill) | 1.4.0 | MIT | Mode A 文档蒸馏 |
| [nuwa-skill](https://github.com/alchaincyf/nuwa-skill) | 2.0.1 | MIT | Mode B 人物/主题蒸馏 |
| [cangjie-skill](https://github.com/kangarooking/cangjie-skill) | 2.5.0 | MIT | Mode C 方法论蒸馏 |
| [graphify](https://github.com/Graphify-Labs/graphify) | 0.9.109 | Apache-2.0 | 跨仓知识图谱（Mode A/D 的结构化增强） |
| skill-creator（本地随附） | — | 见 `references/upstream/skill-creator/LICENSE.txt` | Mode E 创建流水线 |
| [superpowers](https://github.com/obra/superpowers) | 7.0.2 | MIT | Mode E 方法论底座（`writing-skills`） |
| [hermes-field-kit](https://github.com/asimons81/hermes-field-kit) | 0.2.0 | Apache-2.0 | Mode G 合并流程与安全契约 |

本技能是整合层，不改变上游许可；分发时保留各目录的 LICENSE 与 NOTICE。
版本/commit/许可证/收录边界见 [`notice-source.md`](notice-source.md)；目录与文件映射见 [`references/09-source-inventory.md`](references/09-source-inventory.md)。

---

## 8. 已知限制

- 扫描版 PDF 需要先 OCR；本技能不内置 OCR。
- 视频需要先转写；没有转写稿时不做「凭记忆蒸馏」。
- 人物蒸馏的效果高度依赖一手材料质量；公开信息少时会明确降级。
- 混合模式需要更多维护成本；不要为了「看起来完整」而强行三层都做。
- 上游脚本的依赖与宿主兼容性以各自 README 为准；本技能只做整合与编排。
- Mode E 的评测脚本需要宿主支持子代理与后台运行；不支持时按 `walkthrough` 标注，不得宣称已验证。
- Mode G 是写操作，且必须由人批准；本工作区只提供流程与工具，不代替用户做授权决定。
- 归档的上游技能保持原有 `name` 与 `description`，不参与本技能的自动触发；只有本工作区的 `SKILL.md` 作为入口。

---

## 9. 许可证

整合层代码与文档：MIT。

上游组件许可（各自独立，不因整合而改变）：

- `book-to-skill`、`nuwa-skill`、`cangjie-skill`、`superpowers`：MIT
- `graphify`、`hermes-field-kit`：Apache-2.0（graphify 另含 `LICENSE-MIT` 与 `NOTICE`）
- `hermes-field-kit` 的 `hermes-skill-consolidate`：Apache-2.0
- `skill-creator`：见 `references/upstream/skill-creator/LICENSE.txt`

详见 `references/upstream/*/LICENSE*`、`vendor/graphify/LICENSE` 与根目录 `notice-source.md`。分发时不要删除任何 LICENSE / NOTICE。
