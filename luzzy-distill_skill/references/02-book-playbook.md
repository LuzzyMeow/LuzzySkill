# 02 · Mode A 文档蒸馏 playbook（book-to-skill 路线）

> 目标：把技术书/文档编译成「核心框架 + 按需加载章节 + 术语/模式/决策速查」。
> 上游完整原文：`references/upstream/book-to-skill/SKILL.md`；本文件是整合后的执行手册。

## 1 · 适用与边界

**适合**：

- 技术书、学术论文、内部文档、规范、手册、课程讲义、资料集。
- 用户希望以后按主题/章节调用，而不是每次把整本书塞进上下文。
- 多个相关文档需要折叠成一个统一知识库。

**不适合**：

- 用户要的是「可执行步骤/能力卡」→ 用 Mode C。
- 用户要的是「模拟作者的思考方式」→ 用 Mode B。
- 扫描件没有文本层 → 先 OCR，再回来。

## 2 · 四种子模式

| 子模式 | 触发 | 执行范围 | 产物 |
|---|---|---|---|
| **Full Conversion** | 默认 | Step 0–10 | 完整章节化 Skill |
| **Analyze Only** | 「先分析」「只想看看」 | Step 0–3 | 结构/框架报告，不生成 Skill |
| **Generate from Prior Analysis** | 用户已有分析稿 | 跳过 0–3，执行 4–10 | 从分析生成 Skill |
| **Update / Fold-in** | 新资料 + 已有 Skill | Step 0/1/1.5/2 + Update 流程 | 合并后的 Skill |

## 3 · 执行步骤

### Step 0 · 范围与重跑检查

1. 解析输入：文件、目录、glob、路径列表。
2. 最后一个参数若不是存在的路径，且形似 slug，则当作 `SKILL_NAME`。
3. 如果输入/名称命中已有 Skill（目录含 `SKILL.md` + `chapters/`），转 Update。
4. **重跑保护**：生成前先查目标 root 是否已有同名 Skill；命中则让用户三选一：
   - Update / Fold-in
   - 确认现有 Skill 完整并停止
   - 强制重新生成
5. 中断恢复：只有在工作目录仍完整、`metadata.json` 可读、源文件指纹（sha256）与当前输入一致、提取模式一致时，才复用；否则重新抽取。

### Step 1 · 校验输入

支持扩展名：

`.pdf` `.epub` `.docx` `.txt` `.md` `.markdown` `.rst` `.adoc` `.html` `.htm` `.rtf` `.mobi` `.azw` `.azw3`

目录/glob 要展开；没有支持文件就停止并报错。

### Step 1.5 · 判定内容类型

问用户：

1. **Technical**：有代码块、表格、公式、图表（编程书、论文、架构指南）
2. **Text-heavy**：主要是散文，很少表格/代码（管理、效率、叙事非虚构）
3. **Not sure**：先用快速方法，质量不足时警告

映射：

- 1 → `BOOK_TYPE=technical`
- 2/3 → `BOOK_TYPE=text`

技术型提示：PDF 会尝试 Docling（布局感知）；EPUB 等仍用原文本抽取器，代码/表格/公式可能丢结构。检查 `metadata.json` 的 `extraction_method` 和 `fallback_reason`。

### Step 2 · 抽取文本

```bash
SKILL="$(pwd)"            # 在技能根目录执行；PowerShell: $SKILL = (Get-Location).Path
python "$SKILL/vendor/book-to-skill/scripts/extract.py" <INPUT_PATHS> \
  --mode <technical|text> --install-missing ask
```

预检：

```bash
python "$SKILL/vendor/book-to-skill/scripts/extract.py" --check
```

产物（每次运行独立目录）：

- `full_text.txt`：所有来源合并，带清晰分隔标记
- `metadata.json`：总大小、词数、页数、token、丢弃图片数、`workdir`、每个来源的详情
- 可选 `pdf_pages.json`：逐页文本证据（`--pdf-page-sidecar`）

**必须核对**：`metadata.json` 里的 `filename`/`source_file`，或 `full_text.txt` 第一行 `SOURCE:`，确认是目标文档。后台运行时，等待**该次运行**的 workdir，不要轮询共享路径。

### Step 2.5 · 成本估算

读 `metadata.json`，在生成前展示：

```
📖 Sources detected: N
📄 Combined Pages/Sections: ~N | Words: ~N | Total tokens: ~NK

💰 Estimated token cost:
   Input  (reading + prompts): ~NK
   Output (skill files):      ~NK
   Total:                     ~NK

⏱ Estimated time: ~N minutes
📁 Files: SKILL.md + chapters + glossary + patterns + cheatsheet

➡ Proceed? (or "analyze only")
```

估算公式：

- 输入 token ≈ `estimated_tokens × 1.3`
- 输出 token ≈ 章节数 × 每章预算 + 4,000（SKILL.md）+ 4,500（glossary + patterns + cheatsheet）
- 每章预算中点：`text` ≈ 1,000；`technical` ≈ 1,800
- 不要硬编码美元价格；按用户当前模型价格换算，并标注为估算

### Step 2.6 · 大书 REPL 式访问（>50k token）

不要把整本 `full_text.txt` 反复读进上下文。用：

```bash
wc -w "$FULL_TEXT_PATH"
grep -n -E "^\s*(Chapter|CHAPTER)\s+[0-9]+" "$FULL_TEXT_PATH" | head -40
sed -n '<start>,<end>p' "$FULL_TEXT_PATH"
grep -c -i "keyword" "$FULL_TEXT_PATH"
```

或带 offset/limit 的 Read。200 页书约 75k token；每章重读一次会烧掉约 2M 输入 token。

### Step 3 · 分析结构

读前 8,000 字符，识别：

- 书名、作者
- 章节结构（Chapter N / PART I / 编号标题 / 目录）
- 核心主题与领域
- 章节数量

有目录就读目录，映射全部章节。

**Analyze Only 报告格式**：

```markdown
## Extraction Report — <Title>

### Author's Core Frameworks
- **<Framework Name>**: <what it is and when to apply>

### Key Principles
- <Principle>: <actionable rule>

### Techniques & Methods
- <Technique>: <step-by-step>

### Anti-patterns
- <What to avoid>: <why>

### Suggested Skill Name
`{author-lastname}-{core-concept}`

### Chapters Detected
| # | Title | Main Frameworks |
```

### Step 4 · 问目的（仅 Full Conversion）

问用户：

1. 用作者框架工作
2. 用作者心智模型思考
3. 查阅具体章节/概念
4. 全都要

推导 `DEPTH`：

- 只选 3 → `DEPTH=reference`
- 含 1/2/4 → `DEPTH=study`

不要额外问「study 还是 reference」；由目的推导。

### Step 5 · 确定 Skill 名与目标 root

命名：

- 作者-概念：`{author-lastname}-{core-concept}`（如 `cialdini-influence`）
- 书名：`designing-data-intensive-apps`
- 默认作者-概念（如果书有强方法论身份）

目标位置：

| 宿主 | 用户级 | 项目级 |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| 跨 Agent | `~/.agents/skills/` | `.agents/skills/` |
| Copilot CLI | `~/.copilot/skills/` 或 `~/.agents/skills/` | `.github/skills/` |
| Hermes | `$HERMES_HOME/skills/<category>/` | `.hermes/skills/<category>/` |
| OpenClaw | `${OPENCLAW_STATE_DIR:-~/.openclaw}/skills/` | `.agents/skills/` 或 `skills/` |
| OpenCode | `~/.config/opencode/skills/` 或 `~/.agents/skills/` | `.opencode/skills/` |

同名已存在：Update / Overwrite / Rename。

### Step 6 · 建目录

```bash
mkdir -p "$SKILLS_HOME/<skill_name>/chapters"
```

### Step 7 · 生成章节摘要

**预算矩阵**：

| | `DEPTH=reference` | `DEPTH=study` |
|---|---|---|
| `BOOK_TYPE=text` | 800–1,200 tokens | 1,000–1,800 tokens |
| `BOOK_TYPE=technical` | 1,200–1,800 tokens | 2,000–3,000 tokens |

这些是每文件目标，不是硬上限。密度优先，**不要注水**。

`study` 深度要靠内容挣来：

- 复现一个书中的 worked example / artifact
- 把每个框架的「怎么做」展开成步骤或标准
- 给前 1–2 个框架加「为什么有效/失败模式」

章节模板：

```markdown
# Chapter N: <Full Title>

## Core Idea
<1–2 sentences>

## Frameworks Introduced
- **<Framework Name>**: <exact formulation — preserve naming>
  - When to use: <specific situation>
  - How: <steps or criteria>

## Key Concepts
- **<Term>**: <precise definition in 1 sentence>

## Mental Models
<2–4 frameworks or thinking tools. "Use X when Y" / "Think of X as Y">

## Anti-patterns
- **<What to avoid>**: <why it fails>

## Code Examples（technical only）
```<language>
<key code example>
```
- **What it demonstrates**: <one line>

## Reference Tables（technical only）
<comparison matrix / parameter table / decision table>

## Worked Example（study only）
<reproduce or reconstruct one concrete example; faithful, compact; no long raw passages>

## Key Takeaways
1. <Actionable insight>
（3–7 条）

## Connects To
- **Ch N**: <why related>
- **<Concept>**: <external concept>
```

### Step 8 · 生成支撑文件

#### glossary.md

- 所有重要术语，按字母排序
- 格式：`**Term** — definition (Ch N)`
- 最多 1,500 token

#### patterns.md

- 所有具体技术、设计模式、算法
- 格式：

```markdown
## Pattern Name
**When to use**: ...
**How**: ...
**Trade-offs**: ...
```

- 最多 2,000 token

#### cheatsheet.md（决策层，最重要）

优先级：

1. **决策规则**：「当 X，做 Y，因为 Z」
2. **决策树/流程**：超过两个分支时用嵌套列表或小表
3. **权衡矩阵**：按作者关心的维度比较选项
4. **阈值与默认值**：具体数字、比例、经验法则
5. **Tells & smells**：快速识别「你遇到 X，大概是在 Y 里」

避免：裸术语定义（那是 glossary）、散文段落（那是 chapters）。
最多 1,200 token。

### Step 9 · 生成主 SKILL.md

**正文 <4,000 token**；压缩会从末尾截断，所以最重要的内容放前面。

```markdown
---
name: <skill_name>
description: "Knowledge base from \"<Full Title>\" by <Author(s)>. Use when applying <author>'s frameworks for <topics>, studying the book, or referencing its concepts."
---

<!-- argument-hint: [topic, framework name, or chapter number] -->

# <Full Title>
**Author**: <Author(s)> | **Pages**: ~<N> | **Chapters**: <N> | **Generated**: <YYYY-MM-DD>

## How to Use This Skill
- **Without arguments** — load core frameworks
- **With a topic** — ask about `<topic>`; I find and read the relevant chapter
- **With chapter** — ask for `ch05`
- **Browse** — ask "what chapters do you have?"

## Core Frameworks & Mental Models
<~2,000 tokens: named frameworks, exact names, "Use X when Y", "Prefer X over Y because Z">

## Chapter Index
| # | Title | Key Frameworks |
|---|---|---|
| [ch01](chapters/ch01-<slug>.md) | <Title> | <frameworks> |

## Topic Index
- **<Term>** → ch<N>[, ch<N>]

## Supporting Files
- [glossary.md](glossary.md)
- [patterns.md](patterns.md)
- [cheatsheet.md](cheatsheet.md)
- Full text: `<output_text from metadata.json>`

## Scope & Limits
This skill covers the book content only. ...
```

> ⚠️ 上面代码块里的 `chapters/ch01-<slug>.md`、`glossary.md`、`patterns.md`、`cheatsheet.md`
> 是**目标产物**的相对路径占位符，不是本技能现有文件。
> 生成器会把它们写到新技能的目录里；链接检查器在生成前会把这 4 条报为断链，属预期。

### Step 9.5 · 安全扫描

```bash
python "$SKILL/vendor/book-to-skill/tools/scan_generated_skill.py" "$SKILLS_HOME/<skill_name>"
```

非零退出：停止，人工审查；不要静默改写，不要加载/发布，直到问题解决或被明确接受。

### Step 10 · 安装与报告

Claude Code 若使用 `~/.agents/skills`，需要 symlink：

```bash
mkdir -p "$HOME/.claude/skills"
LINK="$HOME/.claude/skills/<skill_name>"
TARGET="$HOME/.agents/skills/<skill_name>"
if [ -d "$LINK" ] && [ ! -L "$LINK" ]; then
  CLAUDE_STATUS="skipped-realdir"
else
  ln -sfn "$TARGET" "$LINK" 2>/dev/null || true
  if [ -L "$LINK" ] && [ "$(readlink "$LINK")" = "$TARGET" ]; then
    CLAUDE_STATUS="linked"
  elif [ -e "$LINK" ]; then
    CLAUDE_STATUS="copy"
  else
    CLAUDE_STATUS="absent"
  fi
fi
```

**读回链接再报告**：不要因为「命令跑了」就宣称 linked。Windows 上 `ln -s` 可能复制而不是链接；必要时用目录 junction。

清理本次 workdir（只删本次创建的）：

```bash
rm -rf "$WORKDIR"
```

报告模板：

```
✅ Skill created: <path>

📚 Book: <Title> — <Author>
📄 Pages: ~N | Chapters: N

Files:
  SKILL.md         — core frameworks + index
  chapters/        — N chapter summaries
  glossary.md
  patterns.md
  cheatsheet.md

Total skill size: ~X tokens (loaded on demand)

Usage:
  /<skill_name>                 → core frameworks
  /<skill_name> about <topic>   → find and explain
  /<skill_name> ch<N>           → dive into a chapter

Discoverable by: <linked / skipped-realdir / copy / absent — 按实际读回结果>
```

### Step 11 · 可选发布

- 只有扫描通过才提供发布。
- 先问可见性，且必须单独问；默认 `--private`。
- 只有回答**裸词** `public`，且版权门允许，才用 `--public`。
- 第三方版权书、内部文档默认私有；「能访问」不等于「有权公开」。
- 嵌套 git 仓库保护：如果 skill 在外层 repo 内，不要原地 `git init`；复制到临时目录再发布。

## 4 · Update / Fold-in

1. 读现有 `SKILL.md` 的 Chapter Index / Topic Index / Core Frameworks。
2. 列出 `chapters/`，找最高章号。
3. 读 `glossary.md` / `patterns.md` / `cheatsheet.md`。
4. 分析新文本：是修订现有章节，还是新增章节。
5. 修订：合并进原章节并重写；新增：从最高章号 +1 开始。
6. 合并 glossary（字母序、追加章号）、patterns、cheatsheet。
7. 重生成 `SKILL.md`：更新章节数、页数、来源、日期、索引。
8. 扫描 → 清理 → 报告；如果有远端，询问是否提交推送。

## 5 · 质量规则

1. 抽结构，不写书摘。
2. 保留作者原始命名（「5 Whys」≠「多问几个为什么」）。
3. 密度优先于完整。
4. 用实践者口吻：「Use X when Y」，不是「The book explains X」。
5. `SKILL.md` 前置重要内容。
6. 章节按需加载，不占常驻预算。
7. 绝不复制大段原文。
8. 主题索引是导航核心。

## 6 · 常见失败与修复

| 现象 | 原因 | 修复 |
|---|---|---|
| 生成的 Skill 像书摘 | 只做摘要，没提框架/条件/反模式 | 回 Step 7，按模板重写 |
| 章节找不到 | 主题索引缺失/太窄 | 补 Topic Index，用用户会说的词 |
| 技术书代码丢失 | 用了 text 模式 | 改 `technical` + Docling |
| 扫描 PDF 抽取为空 | 没有文本层 | 先 `ocrmypdf` |
| 成本超预期 | 反复整本读 | 用 Step 2.6 的 grep/sed/offset |
| 触发不准 | description 太泛 | 重写 description，加具体场景与负例 |
