# 11 · Mode E：Skill 创建（skill-creator + superpowers:writing-skills 路线）

> 前四种模式把「资料」编译成技能；这一种把**经验、流程、判断**编译成技能。
> 输入不是一个文件，而是「我知道怎么做一件事，但每次都要重新教 Agent」。

本 playbook 由两份上游支撑，二者互补，不是二选一：

| 上游 | 它管什么 | 什么时候读原文 |
|---|---|---|
| `skill-creator` | 工程化流水线：意图采集 → 起草 → 双跑评测（with-skill / baseline）→ 评分 → 迭代 → 描述优化 → 打包 | 需要跑 eval、看 viewer、做盲测对比、优化 description 触发率 |
| `superpowers:writing-skills` | 方法论纪律：把「写技能」当 TDD，先让 Agent 在压力场景下失败，再写技能，再看是否合规 | 需要判断「这个技能到底有没有教对东西」、需要堵漏洞、需要设计压力测试 |

原文位置：

```
references/upstream/skill-creator/SKILL.md
references/upstream/superpowers/skills/writing-skills/SKILL.md
references/upstream/superpowers/skills/writing-skills/references/
```

---

## 1 · 先判断该不该做成技能

`writing-skills` 给的判据（原文照录后归纳）：

**应该做成技能：**

- 这个技术对你来说不是显而易见
- 你会跨项目反复参考
- 这个模式适用面广，不是某个项目专有
- 别人也会受益

**不该做成技能：**

- 一次性解决方案
- 别处已有良好文档的标准做法
- 项目专有约定（写进项目的 instructions 文件）
- 机械约束（能用正则/校验强制执行的，直接自动化；文档只留给需要判断的部分）

**技能的三类形态：**

| 类型 | 说明 | 例子 |
|---|---|---|
| Technique | 有步骤可跟的具体方法 | condition-based-waiting、root-cause-tracing |
| Pattern | 思考问题的方式 | flatten-with-flags、test-invariants |
| Reference | API 文档、语法指南、工具说明 | office docs |

---

## 2 · 铁律：没有失败的测试，不写技能

> `NO SKILL WITHOUT A FAILING TEST FIRST`

这适用于**新建**技能，也适用于**修改**已有技能。原文的措辞很硬：

- 先写技能再测试？删掉，重来。
- 改了技能没测？同罪。
- 没有例外：不是「只是加一小段」、不是「只是更新文档」、不是「先留着当参考」。

**TDD 到技能的映射（原文表）：**

| TDD 概念 | 技能创作对应物 |
|---|---|
| Test case | 带子代理的压力场景 |
| Production code | 技能文档（SKILL.md） |
| Test fails (RED) | 没有技能时 Agent 违规（基线） |
| Test passes (GREEN) | 有技能时 Agent 遵守 |
| Refactor | 在保持遵守的前提下堵漏洞 |
| Write test first | 先跑基线场景，再写技能 |
| Watch it fail | 记录 Agent 使用的具体合理化说辞 |

**核心原则原文：** 如果你没亲眼看到 Agent 在没有技能时失败，你就不知道这个技能教的是不是对的东西。

**必须理解的背景：** 用这个技能前，要先理解 `superpowers:test-driven-development` 定义的 RED-GREEN-REFACTOR 循环；本技能只是把它套到「流程文档」上。

---

## 3 · 按技能类型选测法

`writing-skills` 把技能分成几类，测法不同：

### 3.1 纪律型（规则/要求）

例：TDD、verification-before-completion、designing-before-coding。

测法：

- 学术性问题：他们理解规则吗？
- 压力场景：高压下还遵守吗？
- 多压力叠加：时间 + 沉没成本 + 疲惫
- 找出合理化说辞，逐条加显式反制

通过标准：Agent 在最大压力下仍守规则。

### 3.2 技术型（how-to）

例：condition-based-waiting、root-cause-tracing、defensive-programming。

测法：

- 应用题：能否正确套用这个技术？
- 变体题：边界情况处理得了吗？
- 缺信息题：指令里有没有空洞？

通过标准：Agent 能把技术用到一个新场景上。

### 3.3 参考型（API/文档）

测法：检索命中率——问一个该文档能答的问题，看 Agent 是否找到并正确引用；再问一个不该由它答的问题，看是否会误触发。

---

## 4 · 标准工作流（skill-creator 流水线）

原文把创建拆成这几步，顺序可依据用户当前位置跳入：

```
定意图 → 起草 → 造测试 prompt → with-skill / baseline 双跑
      → 量化 + 定性评估 → 依据反馈重写 → 重复
      → 扩大测试集 → 优化 description → 打包
```

### 4.1 Capture Intent（采集意图）

当前对话里可能已经包含要固化的流程（用户说「把这个做成技能」）。这时**先从对话历史里抽答案**：用了哪些工具、步骤顺序、用户做过哪些纠正、观察到的输入输出格式。缺口再问用户，并在进入下一步前确认。

四个必答问题：

1. 这个技能要让 Agent 能做什么？
2. 什么时候该触发？（用户会说什么话、处于什么上下文）
3. 期望的输出格式是什么？
4. 要不要建测试用例？

第 4 问的判据：**输出可客观验证**的技能（文件转换、数据抽取、代码生成、固定流程步骤）值得建测试；**输出主观**的技能（写作风格、美术）通常不需要。给出建议默认值，但让用户决定。

### 4.2 Interview and Research（访谈与调研）

主动问边界情况、输入输出格式、示例文件、成功标准、依赖。

**在把这些问清楚之前，不要写测试 prompt。**

有 MCP 可用于调研（查文档、找同类技能、查最佳实践）时就用；有子代理就并行调研，没有就内联做。带着上下文去问，减少用户负担。

### 4.3 Write the SKILL.md（起草）

基于访谈填这几项：

| 字段 | 要求 |
|---|---|
| `name` | 技能标识符 |
| `description` | 主触发机制：**既写做什么，也写具体在什么上下文用**；所有「何时用」信息都放这里，不放正文 |
| `compatibility` | 必需工具/依赖（可选，很少需要） |
| 正文 | 其余内容 |

**原话提醒：** 模型有「触发不足」的倾向——该用时不用。所以 description 要稍微「pushy」一点。原文示例：不要写「如何做一个展示内部数据的简单快速 dashboard」，而要写「……**务必**在用户提到 dashboard、数据可视化、内部指标、或想展示任何公司数据时使用这个技能，即使他们没有明确说 dashboard」。

⚠️ 注意与 `writing-skills` 的一处张力：`writing-skills` 明确说 description **只写何时用，绝不总结工作流**，因为读到工作流摘要的 Agent 会照着摘要做而不去读技能本身。两者可以同时满足：description 写「触发条件 + 症状 + 何时不用」，不写步骤摘要。详见本 playbook 第 9 节。

### 4.4 技能解剖（原文结构）

```
skill-name/
├── SKILL.md (required)
│   ├── YAML frontmatter (name, description required)
│   └── Markdown instructions
└── Bundled Resources (optional)
    ├── scripts/    - 确定性/重复任务的代码
    ├── references/ - 按需加载进上下文的文档
    └── assets/     - 用于产出的文件（模板、图标、字体）
```

### 4.5 渐进披露（三级加载）

1. **Metadata**（name + description）：始终在上下文，约 100 词
2. **SKILL.md 正文**：技能触发时进入上下文，理想 < 500 行
3. **附带资源**：只有被明确引用时才加载

写作要点：

- 用 `references/` 装重文档，正文只留判断与路由
- 文件用意图明显的名字（`form-validation-rules.md` 而不是 `doc2.md`）
- 大段参考放引用文件，不要塞进 SKILL.md

### 4.6 文件组织三种形态（writing-skills）

```
# 自包含
defense-in-depth/
  SKILL.md

# 带可复用工具
condition-based-waiting/
  SKILL.md
  example.ts

# 带重参考
pptx/
  SKILL.md
  pptxgenjs.md
  ooxml.md
  scripts/
```

判据：内容装得下就别拆；工具有复用价值才拆成独立文件；参考资料大到正文放不下才拆。

**脚本调用纪律（原文）：** 在正文里通过解释器调用附带脚本（`bash scripts/tool.sh`、`node scripts/tool.js`），不要用裸路径——某些宿主打包会剥掉可执行位，裸路径会 `Permission denied`。

### 4.7 代码示例纪律

**一个优秀示例胜过多个平庸示例。**

- 按场景选语言：测技术 → TypeScript/JavaScript；系统调试 → Shell/Python；数据处理 → Python
- 好示例：完整可运行、注释解释**为什么**、来自真实场景、模式清晰、可直接改造
- 不要：用 5 种以上语言各写一遍、做填空模板、编造场景

---

## 5 · 评测（skill-creator 的五步）

### Step 1 · 同一轮里并行起跑（with-skill 与 baseline）

每个测试 prompt 起两个 run：一个加载技能，一个不加载。同一轮发起，减少环境漂移。

### Step 2 · run 跑着的时候起草断言

还没有量化评测就趁这段时间起草；已有就评估是否需要改，然后向用户解释这些断言测的是什么。

### Step 3 · run 完成时记录时间数据

记录耗时（以及可得的 token/成本），用于判断技能是否让流程变慢到不可接受。

### Step 4 · 评分、聚合、打开 viewer

用 `eval-viewer/generate_review.py` 生成可看的结果页；同时给用户看量化指标。

### Step 5 · 读反馈并决定改什么

用户看完结果给出定性反馈；结合量化指标里明显的异常，一起决定下一版改哪里。

### viewer 里用户能看到什么

技能版与基线版并排的输出、每条断言通过与否、耗时对比、失败原因。

---

## 6 · 改进循环

### 6.1 怎么想改进（原文要点）

- 优先修「技能没起作用」而不是「输出不够漂亮」
- 区分「技能写错了」与「测试场景本身不合理」
- 一次只改一类问题，否则无法归因
- 修改后必须重跑同一批测试，确认没有回归

### 6.2 迭代循环

```
读失败 → 定位是技能文本、还是场景、还是断言 → 只改一处
      → 重跑 → 确认修好且未破坏其他 → 进入下一轮
```

### 6.3 堵漏洞（writing-skills 的 refactor）

Agent 违规时不会说「我违规了」，而是给一个听起来合理的理由。做法：

1. 记录它用的**原话**
2. 在技能里加一条**显式反制**（直接引用这个理由并驳回）
3. 重跑同一压力场景，确认它换了别的理由或直接遵守
4. 重复到它没有新理由可用

参考：`references/upstream/superpowers/skills/writing-skills/references/bulletproofing.md`、`persuasion-principles.md`。

---

## 7 · 盲测对比（Advanced）

准备两个版本的技能（或技能 vs 无技能），把输出去标识后让评审在不知道来源的情况下选。适用于：

- 判断新版是否真的更好
- 判断增益来自技能还是来自模型随机性
- 主观型技能（文风、设计）的质量比较

---

## 8 · description 优化（触发率）

### Step 1 · 生成触发评测 query

覆盖：明确该触发、模糊该触发、明确不该触发、邻近但属于别的技能。

### Step 2 · 与用户一起 review

确认「该触发」和「不该触发」的边界是用户认可的，而不是你自己想的。

### Step 3 · 跑优化循环

用 `references/upstream/skill-creator/scripts/improve_description.py` 迭代；每轮记录命中/误触发。

### Step 4 · 应用结果

把最优 description 写回 frontmatter，重跑一次全量评测确认没有副作用。

### 触发是怎么工作的

宿主只把 name + description 常驻上下文，靠语义匹配决定是否加载正文。所以：

- description 里没写的场景，基本不会触发
- description 写得过宽，会抢占别的技能
- 正文写得再好，description 不对就等于没写

---

## 9 · 两份上游的冲突与合并口径

| 议题 | `skill-creator` | `writing-skills` | 本技能采用 |
|---|---|---|---|
| description | 写做什么 + 何时用，可略带 pushy | 只写何时用，**不写工作流摘要** | 写「触发条件 + 症状 + 何时不用 + 与邻近技能的区分」，不写步骤摘要；需要 pushy 时靠列举触发词实现，而不是靠复述流程 |
| 是否必须先跑基线 | 建议但可跳过（用户说「就陪我聊聊」时可以） | 铁律，无例外 | 默认按铁律；用户明确说不要评测时，产物必须标 `UNVERIFIED`，不得宣称已验证 |
| 技能粒度 | 偏向一个技能解决一类任务 | 偏向窄而专，必要时拆 | 一个技能一个意图；跨意图用 orchestrator，不合并成巨无霸 |
| 目录结构 | `scripts/` / `references/` / `assets/` | 同上，另强调 flat namespace | 采用同一套；`assets/` 只在真的要产出文件时才有 |

---

## 10 · 本工作区内的落地约定

新增一个技能到本工作区时：

1. 先按第 1 节判断该不该做
2. 按第 2 节跑基线场景，把失败记录存进 `references/upstream/` 之外的证据目录（不要污染上游原文）
3. 起草时套第 4 节结构，正文控制在 500 行内，超出的进 `references/`
4. 用 `skill-creator` 的脚本跑评测：

```bash
python "$SKILL/references/upstream/skill-creator/scripts/run_eval.py" --help
python "$SKILL/references/upstream/skill-creator/scripts/aggregate_benchmark.py" --help
python "$SKILL/references/upstream/skill-creator/scripts/quick_validate.py" <技能目录>
python "$SKILL/references/upstream/skill-creator/scripts/package_skill.py" <技能目录> <输出目录>
```

5. 用 `scripts/validate_output.py` 做统一结构校验
6. description 优化后才算完成触发调优
7. **走第 12 节的阶段 10 收尾**：前置条件表、可传播性实测、命名与排版机检；缺这步只能算草稿

---

## 11 · 常见失败模式

| 现象 | 根因 | 处理 |
|---|---|---|
| 技能从不触发 | description 只写了「做什么」 | 补触发词、症状、上下文；跑第 8 节优化 |
| 技能到处乱触发 | description 过宽，抢了邻近技能 | 补「何时不用」与近邻负例 |
| 加载了但 Agent 不照做 | 正文太长、关键规则埋在中间 | 前置硬规则，删解释性废话 |
| 每次输出都不一样 | 没有输出契约 | 补输出格式、完成标准、判停点 |
| 看起来很好但没法验证 | 只测了正向场景 | 补基线对比、诱饵测试、边界测试 |
| 改了以后别的场景坏了 | 没跑回归 | 固定测试集，每次全量重跑 |

---

## 12 · 交付前必须走阶段 10（收尾）

写完技能、跑通评测**不等于**交付。开工前就要把这一步排进计划，交付时逐项打勾。

完整规则见 [`16-update-and-portability-playbook.md`](16-update-and-portability-playbook.md)；本节只列 Mode E 必须做的部分。

| 组 | 新建技能时必须做的事 | 报告 |
|---|---|---|
| **U** | 若技能内含上游代码或第三方资料，建上游登记表（9 字段）；无上游则写 `no upstream` | `templates/upstream-update-report.md` |
| **P** | 写「前置条件」表进 `SKILL.md` 开篇；零本机绝对路径；脚本用解释器调用；复制到无关路径实测一次 | `templates/portability-report.md` |
| **N** | 文件名合规范、单 H1、无相对指代、精度红线未破 | 同上 |

```bash
python scripts/check_portability.py <新技能目录>
```

**验收**：机检 0 error；陌生路径实测通过；报告里的未做项标 `NOT_RUN` + 原因。
三项缺任一，产物只能叫「草稿」，不能写「完成」。
