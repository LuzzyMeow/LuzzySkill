# 04 · 运行适配层（没有 SKILL.md 的仓库 / 需要外部环境的技能）

本文件补的是「SKILL.md 之外」的那部分：两个不以 SKILL.md 组织的仓库（`paper-qa`、`thesis-skills`）、一个依赖浏览器 MCP 的仓库（`cnki-skills`）、以及几个需要脚本或外部依赖才能跑起来的入口。**归档本身是只读的**，下面的命令都在归档目录之外执行（复制样本到临时目录再跑），不要在 `references/upstream/` 里产生任何新文件。

---

## 1 · paper-qa（PaperQA2，Python 包，184 文件）

**它是什么**：面向本地 PDF/文档库的检索增强问答（RAG）引擎，回答逐句带引用（citation），可当「综述底稿生成器」用：给它一个论文目录，它建索引、检索证据、生成带出处的答案。**不产出**中文期刊格式、不替代写作技能。

**安装**（上游 README §Installation 原文要点）：

```bash
pip install "paper-qa>=5"     # 版本 5 要求 Python 3.11+（仓库 pyproject: >=3.11,<3.15）
export OPENAI_API_KEY=sk-...  # 或任意 LiteLLM 兼容模型/本地 llamafile
```

**用法**（上游 README §CLI Usage）：

```bash
cd <你的论文 PDF 目录>
pqa ask 'What is PaperQA2?'          # 首次会索引当前目录，二次直接复用
pqa -i 'answers' search '关键词'      # 检索历史答案
pqa --help                           # 全部参数
```

- 支持格式：`.pdf .txt .md .html .docx .xlsx .pptx` 以及代码文件（`.py .ts .yaml` 等）。
- 索引与答案默认存 `~/.pqa/`（`PQA_HOME` 可改）；索引可复用、可接外部向量库。
- 归档路径：`references/upstream/paper-qa/`。上游文档：`README.md`（1248 行，安装/CLI/库用法/设置速查全在里面）、`docs/`。

**适用场景**：① 已有大量 PDF，需要「这份资料里到底怎么说」的可溯源问答；② 写综述前的证据检索；③ 需要每条结论都带出处的核对。**不适用**：中文格式排版、学位论文合规检查（交给 `thesis-skills` / `scholar-kit`）。

---

## 2 · thesis-skills（学位论文检查流水线 v3.5.0，CLI，387 文件）

**它是什么**：不是 AI 写作助手，而是**写完之后的确定性检查器**——把「引用、语言、格式、编译、统计、幻觉引用」逐项跑成分数报告。作者自述定位：检查与修复，不生成内容。

**环境**：Python >= 3.10（`pyproject.toml`），无第三方运行时依赖（`dependencies` 为空；LaTeX 编译检查需本机 LaTeX，可用 `--skip-compile` 跳过）。

**跑通冒烟（上游 README §Quickstart 原文）**：

```bash
python run_check_once.py \\
  --project-root examples/minimal-latex-project \\
  --ruleset university-generic \\
  --skip-compile
# 结果写到 <project-root>/reports/：run-summary.json、readiness-report.json
```

**流水线三段**（根目录三个入口脚本）：

| 入口 | 作用 |
|---|---|
| `run_check_once.py` | 一次性检查（只产出报告，不改文件） |
| `run_fix_cycle.py` | 检查→修复→复检循环（dry-run 预览补丁，确认后才写） |
| `run_evidence_pipeline.py` | 证据链流水线（引用审计账本、claim-citation 支撑分级） |

**模块地图（46 个编号目录，全部原样归档）**：

| 段 | 模块 | 说明 |
|---|---|---|
| 文献库 | `00-bib-zotero/` `00-bib-endnote/` | Zotero/EndNote 导出检查、同步 |
| 格式转换 | `01-word-to-latex/` `02-latex-to-word/` `03-latex-review-diff/` `04-word-review-ingest/` | Word↔LaTeX 双向迁移、导师批注回灌 |
| 检查 | `10-check-references` `11-check-language` `12-check-format` `13-check-content` `14-check-language-deep` `15-check-compile` `16-check-readiness` `17-final-reference-set` `18-verify-references` `19-check-hallucination-risk` `20-check-claim-citation` `23-check-final-cleanup` `25-check-statistical-consistency` `26-check-manual-anchor` | 引用/语言/格式/内容/深度语言/编译/就绪度/最终引用集/外部核验/幻觉风险/主张-引用支撑/终清/统计一致性/手工锚点 |
| 修复 | `20-fix-references` `21-fix-language-style` `22-fix-format-structure` `23-fix-final-cleanup` `24-fix-language-deep` `25-fix-statistical-consistency` `26-fix-manual-anchor` `28-fix-reference-audit-ledger` | 对应的安全修复（预览补丁优先） |
| 报告 | `27-final-audit-report` `28-reference-audit-ledger` `29-report-index` `30-final-audit-html` `31-reference-ledger-html` `32-claim-citation-html` `33-final-delivery` | 最终审计报告 / 引用账本 / 报告索引 / HTML 视图 / 交付打包 |
| 规则 | `90-rules/` | 规则包机制：`create_pack.py` `export_pack.py` `lint_pack.py` + `packs/` |
| 运行器 | `99-runner/` | 流水线编排说明 |
| 适配 | `adapters/intake`、`core/` | 输入适配与核心库 |

**内置规则包**（`90-rules/packs/`）：`university-generic`（通用高校）、`tsinghua-thesis`（清华）、`tsinghua-thesis-experimental`、`journal-generic`（期刊）、`demo-university-thesis`。`--ruleset` 传包名；学校自建规则包按 `90-rules/THESIS_RULE_PACKS.md` 写。

**输出**：`<project>/reports/` 下的 JSON + `final-audit-report.md/.html`、引用审计账本、claim-citation 报告；可交付导师的 Word 版由 `02-latex-to-word` 生成。

---

## 3 · cnki-skills（知网操作，10 个，需浏览器 MCP + 登录态）

**前置条件**（上游 README §Prerequisites）：Claude Code CLI、Chrome 浏览器、[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)、知网账号（下载时**手动登录**，脚本不代登录）、可选 Zotero 桌面版。

```bash
claude mcp add chrome-devtools -- npx -y chrome-devtools-mcp@latest
```

**10 个技能的调用顺序**（也是检索到导出的标准链路）：

`cnki-search`（快速检索）→ `cnki-advanced-search`（高级检索/布尔式）→ `cnki-parse-results`（解析结果列表）→ `cnki-paper-detail`（详情页：摘要/关键词/基金/被引）→ `cnki-navigate-pages`（翻页）→ `cnki-download`（下载 PDF，需登录）→ `cnki-export`（导出到 Zotero/GB/T 7714 文本）；期刊线：`cnki-journal-search` → `cnki-journal-index`（收录/核心目录）→ `cnki-journal-toc`（目录浏览）。

**已知限制**：所有操作靠 `evaluate_script` 直连页面 DOM，知网改版会导致选择器失效（上游 2026-03 后未再更新）；下载有腾讯滑块验证码，脚本会检测并暂停等人工处理。**不能**在没有 Chrome 的环境里运行。

---

## 4 · academic-research-skills 的脚本层（`scripts/`，2881 文件的一部分）

5 个 SKILL.md 是「人机协同流水线」的编排说明，真正干活的是同目录 `scripts/*.py`（数十个：`arxiv_client.py`、`bibliographic_integrity_signals.py`、`ars_*.py`、`audit_*.py`、`build_*.py` 等）。它们假设 **当前工作目录 = 技能目录**，按 SKILL.md 里写的相对路径读写。

**输入适配器**（`scripts/adapters/`）：`folder_scan/`（扫文件夹）、`zotero/`（Zotero 库）、`obsidian/`（vault）三种，各带 `input_fixture` 样例。用法见各 SKILL.md 的 "Inputs" 段，不要自己猜参数。

**依赖**：Python 3；具体第三方包见各脚本头部 import 与 `scripts/` 下的 requirements/说明文件。未逐个安装验证（见 §7）。

---

## 5 · nature-skills 的 router 结构（24 个）

每个 `skills/nature-*/` 都是「路由 + 分层资源」：先读该技能自己的 `manifest.yaml`，再按其中 `always_load` 列出的 `static/core/*.md` 加载；其余文件按 SKILL.md 里写的「触发条件」按需读，**不要预加载**。部分技能带 `scripts/`（如 `nature-figure` 的绘图脚本、`nature-downloader` 的下载器）与 `requirements`，按各自 README 装。

入口对照：写作 `nature-writing`、润色 `nature-polishing`、投稿信/返修 `nature-response`、审稿 `nature-reviewer`、文献检索 `nature-academic-search`、引用 `nature-citation`、核验 `nature-ref-verifier`、精读 `nature-paper-xray`、图 `nature-figure`、数据 `nature-data`、统计 `nature-statistics`、PPT `nature-paper2ppt`/`nature-image2ppt`、Word `nature-paper2word`、翻译 `nature-paper-trans`、专利 `nature-paper-to-patent`、开题 `researchwrite`（目录名 `nature-proposal-writer`）。

---

## 6 · scientific-agent-skills / qinyan-academic-skills 的依赖

- `scientific-agent-skills`（177 个）：每个技能自带 `SKILL.md` + `scripts/` + `references/`，依赖在该技能自己的说明里（多数是 Python 包：`scanpy`、`rdkit`、`pysam`…，部分是云 API/数据库凭据）。**按需装单技能，不要整库装**。
- `qinyan-academic-skills`（187 个）：与上者 123 个同名（见 `03-skill-inventory.md` 附录 A），但**内容不同、且绝大多数仍是英文**（多为同一上游的不同版本/二次封装，并非中文翻译）；其中只有 12 个中文原生技能（`qinyan-*` 10 个 + nsfc/nssfc），另有 `research-proposal` 支持中文输出。`沁言学术skills/` 下 10 个走「沁言学术 OpenAPI」，需要该服务的 API 凭据，无凭据时只能读其方法论部分。
- 两者都是「读 SKILL.md 按需加载」模式，没有统一安装脚本。

---

## 7 · 环境落位与验证状态

| 项 | 状态 |
|---|---|
| 归档完整性 | **已验**：8667 文件逐字节 SHA-256 与源仓库一致（`02-manifest-academic.md`） |
| thesis-skills 冒烟 | **已验**：见 `01-merge-record.md` 第四节（`run_check_once.py --skip-compile` 在临时副本上跑通，产出 JSON 报告） |
| paper-qa 安装 | **NOT_RUN**：未执行 `pip install paper-qa`（依赖较重，且需 LLM key）；命令取自上游 README 原文 |
| cnki-skills | **NOT_RUN**：需要 Chrome + 知网账号登录，本机未实测 |
| ARS 脚本层 | **NOT_RUN**：未逐个安装第三方依赖 |
| 宿主加载 | **NOT_RUN**：未在 Claude Code / Codex 等宿主实测 |

**建议的落位**（若之后要真跑）：为 paper-qa 与 thesis-skills 各建独立 venv 在 D 盘（例如 `D:\\.Luzzy\\Tool\\.venvs\\paperqa`、`...\\thesis`），不要装进技能目录，也不要装进系统 Python——归档目录必须保持只读、可校验。
