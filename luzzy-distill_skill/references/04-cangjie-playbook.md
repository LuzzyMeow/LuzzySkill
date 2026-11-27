# 04 · Mode C 方法论蒸馏 playbook（cangjie-skill 路线）

> 目标：把书/长视频/播客/课程/访谈中的方法论，拆成原子化、可验证、可编译的能力卡。
> 上游完整原文：`references/upstream/cangjie-skill/SKILL.md`；本文件是整合后的执行手册。

## 1 · 适用与边界

**做**：

- 方法论、决策框架、操作流程、计算规则、排障、清单、原则的蒸馏。
- 概念体系作为参考支撑。

**不做**：

- 书摘、读后感。
- 作者人设角色扮演（那是 Mode B）。

## 2 · 输入要求

开始前必须确认：

1. **内容文本来源**：PDF / EPUB / TXT / 字幕 / 转写稿路径，或可访问的纯文本。**没有文本就停下来要，不凭记忆蒸馏。**
2. **元信息**：书名 + 作者 + 出版年；视频/播客/课程填标题 + 作者 + 发布时间。
3. **使用目的**：学习/查阅 → 倾向 single；接入工作流/跨书组合 → 倾向 pack；不确定按 single-first。
4. **是否首次试点**：第一次用建议先蒸馏 1 份，验证流程后再批量。

非书籍字段映射：章节 → 视频时间戳/分 P、播客集数、课程讲次；保证可追溯。

依赖：

- Python 3.10+
- PyYAML：`python -m pip install pyyaml`
- 自检：`python vendor/cangjie-skill/scripts/cangjie.py doctor`

## 3 · RIA-TV++ 总览

```
阶段 0   Adler 整书理解              → BOOK_OVERVIEW.md
阶段 1   5 个 extractor 并行/串行     → candidates/
阶段 1.5 三重验证（V1/V2/V3）        → verified / reference / needs_review / rejected
阶段 1.6 独立 Skill 晋级门           → promoted / router
阶段 2   RIA++ 六段能力卡            → Capability Bundle
阶段 3   Zettelkasten 链接           → also_read + GLOSSARY
阶段 4   压力测试                    → test-prompts.json + 回炉
阶段 5   编译与交付                  → single/pack + DIGEST.md + 安装
```

**不变量**：

1. 原子性：一个能力只做一个方法论单元。
2. 可追溯：每个能力有原文引用，指向章节/页码/时间戳/分 P。
3. 可验证：三重验证 + 压力测试。
4. 可进化：晋级 Skill 附带 darwin 兼容评测用例。
5. 用户参与：阶段 0 确认骨架；阶段 1.5 确认入选名单；阶段 5 确认输出模式。
6. 可交付：终点是「用户能调用」，不是「文件写完了」。
7. 单一事实源：single 与 pack 从同一份 Bundle 编译。
8. 能力不失联：未晋级能力保留为路由入口内的能力卡。
9. 覆盖不自证：原书关键任务清单独立于旧版通过候选。

## 4 · 阶段 0 · Adler 整书理解

### 四步

1. **结构**：什么类型？主旨一句话？3–7 个一级论点及关系（并列/递进/对比/反驳）？核心问题？
2. **解释**：关键术语（作者用法，不是字典义）；5–15 个核心命题（自己的话）；论证链与证据。
3. **批判**：时代局限、立场盲点、未证明假设、最强反对意见。
4. **应用潜力**：哪些可 skill 化（框架/清单/原则/决策程序/操作流程/计算规则/排障）；哪些不适合；预估数量与优先级。

### 原书关键任务清单

在 `BOOK_OVERVIEW.md` 建立：

| task_id | 读者要完成的任务 | 原文位置 | 预期交付物 | 重要性及依据 |
|---|---|---|---|---|

以目录、正文、图表、用户目的为依据，**不从旧版 verified 反推**。
内容类型按候选区分；混合型书不套单一门槛。
原文没有提供的任务条件记缺口，不用常识补成作者的方法。

### 质量门

- [ ] 主旨一句话
- [ ] 骨架 3–7 个一级论点
- [ ] 关键术语按原文实际数量
- [ ] 检查局限/前提/未证明假设；无证据标待核查，不编造三条批判
- [ ] 原书关键任务、来源位置、交付物、重要性依据
- [ ] 向用户展示并确认

### 常见失败

- 跳过批判 → 把作者偏见当真理。
- 骨架写成读后感，不是作者的骨架。
- 术语用字典义，不是作者用法。

## 5 · 阶段 1 · 5 个 extractor

### 并行/串行

有子代理：一次调用并发 5 个。
没有：用同样 5 个 prompt 串行，每次「干净视角」，不带上一个 extractor 的判断。

### 五个 extractor

| # | extractor | 查找对象 | 产出 |
|---|---|---|---|
| 1 | framework | 思维模型 / 决策框架 / 推理方法 / 操作流程 / 排障机制 | `candidates/frameworks.md` |
| 2 | principle | 原则 / 清单 / 规则 / 公式 / 指标口径 / 工作模板 | `candidates/principles.md` |
| 3 | case | 亲历/转述案例、例题、演算 | `candidates/cases.md` |
| 4 | counter-example | 失败模式 / 反例 / 陷阱 / 认知偏误 | `candidates/counter-examples.md` |
| 5 | glossary | 关键概念词典 | `candidates/glossary.md` |

### 上下文策略

| extractor | 分布特性 | 策略 |
|---|---|---|
| framework | 可能跨章节；也可能只在一处讲透 | **全量扫描** |
| principle | 散落在正文/表格/脚注 | **全量扫描** |
| case | 局部命中，有文本锚点 | 检索式取块 |
| counter-example | 局部命中，有警告性措辞 | 检索式取块 |
| glossary | 局部命中，可脚本预筛 | 检索式取块 + 预筛 |

检索式取块前先建索引：

```bash
python vendor/cangjie-skill/scripts/build_chunks.py <源文件> --out books/<slug>/.cangjie/
python vendor/cangjie-skill/scripts/build_index.py books/<slug>/.cangjie/chunks/chunks.jsonl
```

流程：关键词召回 → 取邻接块 → 证据不足扩大窗口 → 回原文核验。

### 候选最小字段

```yaml
id: f01
title: 逆向思维
type: framework
source_chapter: 第三讲
source_quote: |
  "……"          # ≤150 字 / 英文 ≤100 词
summary: |
  ……
tags: [decision, mental-model]
task_ids: [task-01]
```

框架/流程补 `inputs / outputs / steps / missing_conditions`。
计算补 `inputs / formula / units / output / missing_conditions`。
案例补 `example_kind: firsthand | reported_case | worked_example` 和 `bound_to`。
反例补 `failure_mode / mechanism / warning_signs / bound_to`。
术语补 `author_definition / key_distinction / why_it_matters`。

### 覆盖率硬门

同时对照：
- 全量扫描候选池
- 阶段 0 的原书关键任务清单

对重要任务逐项标记：有候选 / 有依据降为参考 / 待核查 / 确有遗漏。
未解释遗漏先扩大窗口；仍漏则退回全量扫描。**不虚报零遗漏。**

### 本阶段不做

- 不做筛选（留给 1.5）
- 不写 Skill
- 不做跨单元链接（留给 3）

## 6 · 阶段 1.5 · 三重验证

### V1 来源充分性

问题：可定位的原文，是否足以支持候选在限定范围内的内容？

- framework/principle：原文是否明确提出或足以重建规则；解释是否越过原文。
- procedure/calculation/troubleshooting：适用条件、必要输入、步骤/公式/分支、输出是否完整；图表/脚注/单位有没有漏读。
- case/counter-example/term：作为支持材料保留；升级为能力需另有可执行规则支持。

**一处完整说明可以通过**；只有名称/口号/半条公式不能补出完整方法。
多语境是辅助，不是数量门槛；重复转述不算新证据。
记录 `source_id`、版本、章节/页码/时间戳/chunk_id。
冲突保留，未解决转 `needs_review`。

### V2 可执行性

问题：换一组合法输入，能否按方法完成明确任务并检验结果？

- 思维框架：用新问题检查分析步骤、依据、边界；不能只复述原句。
- 流程/计算/排障：同领域新输入，检查步骤/分支/单位/输出/判停；**不要求跨领域迁移**。
- 先固定输入和完成标准，再做演练。
- 计算型给独立核对的预期值/容差；流程型给必要步骤、交付物、缺失输入处理。
- 演练不得补造原书没提供的关键规则；不足转 `needs_review`；完整但无具体动作降 `reference`。
- 阶段 1.5 的纸面演练记 `walkthrough`，不是宿主实测；阶段 4 必须另测真实输出。

### V3 任务增益

至少说明一种可检查价值：

- 减少遗漏
- 统一指标口径
- 稳定交付格式
- 改善决策结构
- 识别失败边界
- 节省重复操作

标准 SOP、普通公式、常见检查表只要有增益就可以保留；不要求作者独创/反常识。
「努力就好」这类无行为约束的句子保留为参考，不包装成能力。
不凭自评宣称比无 Skill 更好；阶段 4 用基线评测核实。

### 判定与去向

| decision | 条件 | 保存 |
|---|---|---|
| `verified` | V1/V2/V3 全过 | `verified.md`，进 1.6；不等于独立入口 |
| `reference` | 有来源价值，但不是可独立执行方法 | `references.md`，写进 Bundle 参考区 |
| `needs_review` | 关键条件缺失/冲突/暂不能检验 | `needs-review.md`，列缺口 |
| `rejected` | 无原文依据/错误归因/被完整覆盖 | `rejected/<id>.md` + 理由 |

重要但待核查的内容不能静默消失；没有完成参考映射不能声称「知识已保留」。
没有 verified 候选 → 不凑数量，交付参考/缺口清单并停止编译。

## 7 · 阶段 1.6 · 晋级门

知识验证 ≠ 值得成为独立 Skill。

| # | 判据 | 问题 | 要求 |
|---|---|---|---|
| 1 | 独立意图 | 用户会不提书名单独提出这个任务吗？ | 必须 |
| 2 | 独立契约 | 有输入、步骤、输出、完成标准？ | 必须 |
| 3 | 独立运行 | 不加载全书/兄弟能力也能正确执行？ | 必须 |
| 4 | 独立复用 | 会重复调用或被其他 Skill 组合？ | 与 5 至少一条 |
| 5 | 独立评测 | 能写正向/负向/近邻/输出断言？ | 与 4 至少一条 |

结果写入 Bundle 的 `promotion.destination`：

- 通过 → `promoted`
- 未通过 → `router`（保留为能力卡，经来源路由入口访问）

**可发现入口软预算默认 8**（含 1 个来源路由入口）。超出按调用频率、跨场景复用、独特性、证据强度、触发可分性排序。
未晋级不淘汰；不能为了卡数量强行拼成模糊 Skill。
晋级 Skill 与路由入口必须互有近邻负例。

## 8 · 阶段 2 · RIA++ 能力卡

### R — Reading

- 直接引用 ≤150 字（英文 ≤100 词）。
- 标章节/页码/段落；视频时间戳/分 P；播客集数。
- 英文原书：引英文 + 自己翻译，不用现成译本。

### I — Interpretation

- 用自己的话重写核心骨架，5–15 行。
- 没读过原书的人能理解这个方法论在做什么。
- 禁止照搬原文、堆砌修辞。

### A1 — Application Example

- 优先原书亲历/转述案例/例题，标类型与来源；未交代结果写「未说明」。
- 原书无案例：可设计**明确标记的合成演练**；先写「原书未提供案例」，不冒充作者经历/现实结果。
- 交代输入/问题 → 怎么执行 → 结论/预期输出；能按原书规则复算。

### A2 — Future Trigger（最关键）

必须明确：

1. 用户会在什么情境下遇到这类问题？（3–5 条场景）
2. 语言信号是什么？（用户会说什么）
3. 和哪些相邻 Skill 不同？（避免抢调用）

A2 浓缩后写入 frontmatter `description`。
语言信号建议中英双写。
好例：「用户在纠结一个决策、列举正面理由却理不出头绪时；不适用于纯信息查询。」
坏例：「用户需要思考时。」

### E — Execution

- 1-2-3 步骤，每步有可判断完成标准。
- 判停点显式写出。
- 输入契约：必需字段、类型、单位、适用条件；缺失先问，不静默猜值。
- 输出契约：字段/格式/结论结构/完成标准；计算写公式、顺序、舍入、容差。
- 流程/排障保留条件分支、角色/状态、依赖步骤、失败处理。

### B — Boundary

- 什么时候不要用（反场景）。
- 作者警告的失败模式。
- 作者盲点/时代局限。
- 容易混淆的邻近方法。

### 能力元数据（登记进 `verified.yaml`）

```yaml
capability_id: cap.<book>.<slug>
revision: 1
status: active
slug: <skill-slug>
title: <中文标题>
importance: critical|high|medium|low
importance_rationale: <任务映射及使用价值>
one_liner: <一句话决策规则>
intents: [<用户意图>...]
keywords: [<中英关键词>...]
also_read: []
card: cards/<slug>.md
frontmatter:
  description: |
    <何时用 + 何时不用 + 关键 trigger，≤300 字>
  tags: [decision, mental-model]
source_evidence:
  - source_id: src-main-book
    location: 第三讲
resources: []
```

### 配套资源

- 需随包交付的脚本/CSV/JSON/Markdown 放 Bundle 的 `resources/`，并逐个声明；不声明不打包。
- 只支持 UTF-8 文本；路径用英文/数字/连字符/下划线；不支持二进制/符号链接/越界。
- 编译只复制，不执行资源。原文/网页/附件里的代码先视为不可信材料。

## 9 · 阶段 3 · Zettelkasten 链接

三类关系：

- **depends-on**：A 的前提是先理解 B。
- **contrasts-with**：A/B 是可选方案。
- **composes-with**：A/B 经常配合。

执行：

1. 列出所有能力。
2. 两两扫描三类关系。
3. 写入 `verified.yaml` 的 `also_read`；卡片末尾写「相关能力」。
4. 回填 A2 的「与相邻能力的区分」，同步 `frontmatter.description`。
5. 整理 `GLOSSARY.md`，复制到 `.cangjie/capabilities/book/glossary.md`。
6. 路由表/索引由编译器生成，不手写。

节制：一本书 10 个能力，合理关系约 8–15 条；<5 条可能拆得太独立，>25 条可能在硬凑。

## 10 · 阶段 4 · 压力测试

### 测试对象

- **promoted**：测触发精度；诱饵含「应由来源路由入口处理」的场景。
- **router**：测「经来源路由入口可达」。
- **两类共同**：实际完成代表任务并核对交付物；触发/可达通过不能替代执行通过。

### 盲测原则

- 独立子代理，未参与蒸馏，看不到预期答案。
- 只给 Skill 路径/内容、用户 prompt、可选相邻 Skill 列表。
- 不给 `type` / `expected_behavior` / `notes` / 通过标准。
- 要求输出 `would_trigger` / `reason` / `if_triggered_action`。
- 没有子代理才自测，并在 `test-results.md` 标 fallback。

### `test-prompts.json`（darwin 兼容）

```json
{
  "skill": "inversion-thinking",
  "version": "0.1.0",
  "test_cases": [
    {
      "id": "should-trigger-01",
      "type": "should_trigger",
      "prompt": "我要决定要不要接这个新项目，列了一堆好处但还是没底",
      "expected_behavior": "调用 inversion-thinking，反问'最不希望发生什么'",
      "notes": "正面场景：决策纠结"
    },
    {
      "id": "should-not-trigger-01",
      "type": "should_not_trigger",
      "prompt": "帮我查一下这个 API 的参数",
      "expected_behavior": "纯信息查询，不应调用任何决策 skill",
      "notes": "诱饵：非决策场景"
    },
    {
      "id": "edge-01",
      "type": "edge_case",
      "prompt": "我在想晚饭吃什么",
      "expected_behavior": "日常琐事，不应调用",
      "notes": "边界：严肃决策 vs 日常选择"
    }
  ]
}
```

数量：

- `should_trigger` 3–5
- `should_not_trigger` 2–3
- `edge_case` 1–3
- 跨 Skill 混淆至少 1 条

**没有诱饵测试的 Skill 一律打回。**

### 实际输出评测

1. 从原书关键任务清单选代表任务；每个 active 能力至少 1 个正常 + 1 个边界/缺输入。
2. 预先固定输入、参考依据、输出检查项；执行者只看任务与输入。
3. 固定宿主/模型/工具/输入/预算；比较 `old_skill / new_skill / without_skill`。
4. 保存最终回答与文件；先机械断言，再盲评语义。
5. 报告计划数、完成数、断言通过数、失败原因、耗时/token；缺失样本不从分母排除。

```bash
python vendor/cangjie-skill/scripts/run_output_evals.py prepare suite.json --out /tmp/eval-run
python vendor/cangjie-skill/scripts/run_output_evals.py score suite.json \
  --outputs /tmp/eval-run --mapping /tmp/eval-run/mapping.json --out report.md
```

退出码：0 全过；1 完成但有失败；2 输入无效/输出缺失。
`0` 只证明机械断言通过，不替代来源核查/语义评估。

### 修 Skill 还是修测试

- 触发描述有歧义 → 修 Skill。
- 失败是新合理场景 → 修 Skill 覆盖/排除。
- 诱饵设计过狠 → 修测试，但记录理由。

## 11 · 阶段 5 · 编译与交付

### 编译

```bash
python vendor/cangjie-skill/scripts/cangjie.py compile \
  --bundle books/<slug>/.cangjie/capabilities \
  --out dist/<slug> --output auto
```

1. `auto` 按 single-first-v1 给推荐。
2. 用户轻确认：按推荐 / 改 single / 改 pack。
3. 加 `--yes` 或显式 `--output` 执行；编译器做 staging 校验、发布哈希、原子发布。
4. 必须通过 `validate_skill_pack.py`。

### DIGEST.md

- 篇幅 5,000–10,000 字（按内容体量伸缩）。
- 按书的骨架组织，不按 Skill 列表。
- 每个核心方法论：解决什么问题 → 核心逻辑 → 原书示例（没有就说明）→ 什么时候失效。
- 必须有「反例/陷阱」和「作者局限」。
- 每个方法论小节链接对应 Skill。
- 只写通过验证的内容；引用 ≤150 字/段。

### 安装

- single：复制整个入口目录（含 references/resources）。
- pack：复制路由入口 + 各晋级 Skill 目录。
- 只安装通过阶段 4 的产物。
- 安装后抽 1–2 个 should_trigger prompt 验证能加载/触发；pack 另抽 1 条 router 意图。
- 不要同时安装同一本书的 single 和 pack。

### 收尾

> 已完成。产出：N 个 Skill（已安装到 X）、INDEX、GLOSSARY、DIGEST（约 X 字）。
> 如需持续进化：`darwin evolve books/<slug>/`，它会用 `test-prompts.json` 做 ratcheting 自动进化。

只有来源核查、覆盖映射、输出评测、交付都完成，才把 `PIPELINE_STATE.md` 标为全部完成。
参考项写实际文件；待核查/未实测单独列出，不用收尾模板掩盖缺口。

## 12 · 质量红线

1. 每个能力通过全部三重验证。
2. 每张卡 R/I/A1/A2/E/B 六段完整；A1 无案例如实标注，合成演练不冒充事实。
3. 原文引用 ≤150 字/段（英文 ≤100 词/段）。
4. 每个 active 能力在 `destinations.json` 中恰好一个去向。
5. 晋级 Skill 的 description 明确 trigger，与路由入口互有近邻负例。
6. 编译产物通过 `validate_skill_pack.py`。
7. 生成目录只读；本地手改不得静默覆盖。
8. 关键任务覆盖有可追溯去向；有重要缺口只能交明确标注范围的草稿。

## 13 · 常见失败与修复

| 现象 | 原因 | 修复 |
|---|---|---|
| 产出 19 个 Skill，用户嫌多 | 没做晋级门 | 回 1.6，按五条判据合并/降为 router |
| 能力卡像书摘 | I 段抄原文 | 用自己的话重写，5–15 行 |
| 触发不准 | A2 太宽/没有语言信号 | 写具体场景 + 中英 trigger + 负例 |
| 边界缺失 | 没做反例 extractor | 补 counter-example，写 B 段 |
| 覆盖审计自证 | 用旧版通过项当分母 | 回阶段 0，独立列原书任务清单 |
| 编译后能力失联 | destinations 缺失 | 每个 active 能力恰好一个去向 |
| 压力测试只测正向 | 没有诱饵 | 加 should_not_trigger 和跨 Skill 混淆 |
