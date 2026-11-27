---
name: luzzy-ai-write
description: >
  中英文「去 AI 味 / 人味写作」+「学术写作与科研工作流」整合技能（两大部分，共用一份只读归档）。
  Part I（§0–§11）去 AI 味：改写、润色、审阅文本，消除 AI 写作痕迹，同时保住事实、限定与作者声音。
  英文路线 = blader/humanizer v4.0.0（6 类病根 / 26 条模式 A–F，§1–§5 一次命中即改，§8/§11/§21 标 weak alone）+ hardikpandya/stop-slop（8 条 Core Rules / 12 项 Quick Checks / 5 维打分）；
  中文路线 = op7418/Humanizer-zh（31 条模式 A–F，含 6 条中文专属、编辑约束与优先级 4 条）+ larashero3-dotcom/lieflat-less-ai-tone v2（脚本分级 A/B/C/H/X/F + 语义层判读 + 改前报告 + 复测对比）。
  Part II（§12–§22）学术写作与科研工作流：9 个上游仓库、405 个 SKILL.md，覆盖论文检索、文献综述、开题/基金、中英期刊论文、学位论文、GB/T 7714 引用、审稿回复、图表、PPT/海报、Word 排版、专利，以及 paper-qa 与 thesis-skills 两个可执行工具（全部原样归档在 references/upstream/）。
  在这些说法下使用：去 AI 味、去AI味、人味写作、像人写的、润色、改稿、审稿、模板化表达、AI 腔、翻译腔、检测 AI 味、AI 味报告、改写前后对比、清理套话、humanize writing、remove AI slop、de-slop、AI tells、sound more human、copyedit、rewrite my draft、make this sound like me。
  学术侧触发词：论文写作、写论文、期刊论文、学位论文、毕业论文、开题报告、文献综述、系统综述、Meta 分析、基金申请书、标书、参考文献、GB/T 7714、引用格式、论文润色、论文校对、审稿意见、回复信、rebuttal、cover letter、学术 PPT、海报、论文转 Word、知网检索、文献检索、paper writing、literature review、thesis、dissertation、citation。
  不用于：判定作者身份、承诺通过 AI 检测器、代替事实核查；也不承诺查重/降重（9 个学术源均无查重能力）。
license: MIT（本整合层新增文字）— Part I 四个上游 + Part II 九个学术源的正文版权归各自原作者，许可见 notice-source.md；lieflat-less-ai-tone 为 NOASSERTION，商业用途需另行取得授权
metadata:
  version: "2.0.0"
  integration_date: "2026-11-23"
  merge_mode: "luzzy-distill-skill Mode G（COMPLEMENTARY + EXTENSION：Part I 四源去 AI 味；Part II 九源学术写作，全部原样归档）"
  academic_skills: "405 个 SKILL.md / 9 个仓库 / 8667 个文件 / 419.10 MB（另 paper-qa、thesis-skills 为可执行仓库）"
  upstream_commits: >-
    blader/humanizer@a32f244 · hardikpandya/stop-slop@8da1f03 · op7418/Humanizer-zh@f4518a8 · larashero3-dotcom/lieflat-less-ai-tone@fe77df0 · Imbad0202/academic-research-skills@93d472e5 · K-Dense-AI/scientific-agent-skills@ec59a29a · Yuan1z0825/nature-skills@c6701dbe · Master-cai/Research-Paper-Writing-Skills@77e7c2c1 · LeonChaoX/qinyan-academic-skills@df5a498a · cookjohn/cnki-skills@20d65f66 · lottshin/scholar-kit@8d866ed1 · Future-House/paper-qa@c692d0df · quzhiii/thesis-skills@e15ccc5b
  archive: references/upstream/（8723 个文件，逐字节原样；校验清单 references/00-manifest.md 与 references/02-manifest-academic.md）
---

# luzzy-ai-write · 去 AI 味写作 + 学术写作与科研工作流（中英双语整合）

> 本文件是**整合层 + 索引**，不是上游的替代品。13 个上游（Part I 4 个 + Part II 9 个）的每个文件都原样保存在
> `references/upstream/`，逐字节未改（SHA-256 见 `references/00-manifest.md` 与 `references/02-manifest-academic.md`）。
> 需要例句、完整清单、实测数字、改写案例时，直接读归档原文——本文件给的是「怎么用、用哪条、冲突怎么办」。
> 全文分两大部分：**Part I（§0–§11）去 AI 味**，**Part II（§12–§22）学术写作与科研工作流**；两部分共用一份归档，互不改造。

---

## 两大部分怎么选

| 你的任务 | 去哪 | 主技能 |
|---|---|---|
| 去 AI 味、像人写的、润色一段文字 | **Part I**（§2–§4） | humanizer / stop-slop / Humanizer-zh / lieflat |
| 写论文、找文献、查引用、学位论文、审稿回复、投稿排版 | **Part II**（§13–§15） | 9 个学术仓库，先看 §14 写作类型分类索引 |
| 两者都要（论文先合规，再去 AI 味） | 先 Part II 定稿，再 Part I 清文风 | §17 最后一行裁决 |

> 下面的「前置条件」是全库通用依赖；Part II 各仓库的额外依赖见 §18 与 `references/04-adapters.md`。

---

## 前置条件

| 依赖 | 必需 | 说明 |
|---|---|---|
| Python 3.8+ | 是（Part I 轨道 B；Part II 的 thesis-skills / paper-qa / 校验脚本） | Part I 只用标准库；Windows 必须先设 UTF-8 环境变量 |
| 归档正文 `references/upstream/` | 是 | 已随技能提供，无需另外下载或安装 |
| lieflat 商业授权 | 商业用途必需 | license 为 NOASSERTION，需单独取得授权（见 §9） |
| 作者样本（可选） | 否 | 用户提供自己写过的文本时，其权重高于任何规则清单 |
| 浏览器 MCP + 知网账号 | 仅 cnki-skills 需要 | Chrome DevTools MCP，下载时手动登录 |
| 沁言学术 OpenAPI 凭据 | 仅 qinyan 的 10 个中文原生技能（`沁言学术skills/`）需要 | 无凭据时只能读方法论，不能调用检索/格式化接口 |

---

## 0 · 先读这一段

合并的是四个技能，本质是**两个语言 × 两条工作流**：

| 语言 | 快轨道（直接改写，一步出稿） | 慢轨道（先检测、出报告、再改、再复测） |
|---|---|---|
| 英文 | `humanizer` 26 条 + `stop-slop` 8 条 | 无脚本轨道；需要报告时用 humanizer 的「标 tells → 第一稿 → 查残留 → 终稿」当骨架（§3 A3） |
| 中文 | `Humanizer-zh` 31 条 | `lieflat-less-ai-tone` 四步：检测 → 改前报告 → 改写 → 复测对比（§4） |

三条使用规则：

1. **先判语言，再判轨道。** 中英混排按正文主语言；技术文档按术语所在语言。语言判错，规则集就会互相打架。
2. **不要在四个规则集之间「投票」。** 四源对破折号、排比、词黑名单、句长节奏、自评分的说法互相冲突；冲突按 §6 裁决表一次性决定，不要各取一半，也不要一会儿按这套一会儿按那套。
3. **原文正文不在本文件里。** 表里每条规则都带 `文件:行号` 指针，指到归档原文；判断有疑问就去读那几行，别凭记忆复述规则。

---

## 1 · 四个来源各自负责什么

| 来源 | 语言 | 形态 | 核心资产 | 用它做 | 关键边界（不可越过） |
|---|---|---|---|---|---|
| **blader/humanizer** v4.0.0（MIT） | 英 | 单文件 skill + 插件清单 + 校验脚本 | 6 类病根（Staging / Rhythm by rule / Inflation / Formatting by rule / Leftovers / Wrong reader）+ 26 条模式 A–F + Voice + What to return + When not to act | 英文成稿改写成「像这个作者写的」；审阅英文 AI tells | 不保证过 AI 检测器；不做作者身份鉴定；引文/标题/代码等场景按 When not to act 不动；抗提示注入条款必须保留 |
| **hardikpandya/stop-slop**（MIT） | 英 | 单文件 skill + 3 份参考 | 8 条 Core Rules + 12 项 Quick Checks + 5 维 1–10 打分（<35/50 重写）+ phrases/structures/examples | 英文草稿激进清理；交付前快检；自己挑自己的毛病 | 规则是规范式的（Kill adverbs / No em dashes / Two items beat three），与另三源的「按功能判断」和实测结论冲突 → 只在明确要「更狠更短」时全量启用，见 §6 |
| **op7418/Humanizer-zh** v2（MIT） | 中 | 单文件 skill + 结构测试 | 31 条模式 A–F（F 组 6 条中文专属）+ 编辑约束与优先级 + 工作流程 + 交付前核对 + 不做的事 | 中文文章、评论、文档、自媒体的润色与自查 | 模式清单是检查线索，**不是词语黑名单**；不逐条机械替换；2026-09-23 已撤回「排比/破折号/连接词一刀切」；不判作者、不保证过检测器 |
| **larashero3-dotcom/lieflat-less-ai-tone** v2（NOASSERTION） | 中 | 单文件 skill + DETECT.md + 研究底稿 + 5 个脚本 + 完整案例 | 脚本分级（A/B/C/H/X/F）+ `--candidates` 语义层候选 + 语义层四项判据 + 四步流程 + 13 条规则 + 9 项 X 级永不改 + 人审区 + 配对复测数据 | 中文成稿的可核算清理：要指标、要前后对比、要「别乱改」、要能解释每一处改动 | **必须先出报告并等用户回复**；正文 <500 字符不检测；NOASSERTION → 商用需授权；不追求把句长/段长变异系数推到某个目标值；X 级永不改 |

读这四源时的一句话记忆：

- humanizer = **英文的病根地图**（按「为什么读起来假」分组，而不是按词语分组）
- stop-slop = **英文的硬规矩 + 打分**（适合自检与短稿，副作用是会把稿子改得偏硬）
- Humanizer-zh = **中文的 31 条检查清单**（含 6 条中文专属；有优先级、有核对清单）
- lieflat = **中文的测量仪器 + 流程纪律**（有脚本、有指标、有「先报告后改」，也有明确的不可动清单）

---

## 2 · 怎么选轨道

```
用户要的是什么？
├─ 只给一段文字 / 一个文件，说「润色」「改得像人写的」「去 AI 味」
│    → 轨道 A（快轨道，§3）：直接给改写结果
├─ 说「检测一下 AI 味」「给个分数/报告」「别乱改，先给我看」「改完给我对比数据」
│    → 轨道 B（慢轨道，§4）：中文 + lieflat 四步；英文没有脚本轨道，用 §3 A3 的报告骨架并说明无指标
├─ 整篇文件（md / 导出的 docx / txt）
│    → 轨道 A 的「文件模式」；中文且篇幅长时，先问一句要不要先出检测报告
└─ 只要「看看有什么问题」，不要改写
     → 审阅档（§3 A5）：只给问题清单与改法，不写全文
```

两条轨道的区别**只在「是否先交付检测结论并停等一次确认」**，不在语言。轨道 B 停下的那一次是唯一的确认点（lieflat 第二步），停了就真的停，不要写完报告顺手把稿子也改了。

---

## 3 · 轨道 A · 快轨道（直接改写）

### A1 · 先判输入类型（humanizer 的三种交付形态）

| 输入 | 做法 |
|---|---|
| 粘贴的一段文字 | 改完直接把改写后的全文交回；不要用括号或批注在文中标「此处已改」 |
| 一个文件 | 先读全文（长文分段读完再动手）；只改散文正文——标题层级、列表、表格、代码块、引用块、链接、YAML frontmatter 一律不动。交付时说明改了哪些范围、哪些段落因为缺上下文没敢动 |
| 「这段文字嵌在我的邮件/工单/文档里」 | 先问一句：直接改那个文件的散文部分，还是只给改写后的片段 |
| 没说明、只给一段文字 | 按粘贴处理 |

### A2 · 有作者样本时，先读样本（最高优先级）

用户提供了自己写过的样本文本：先读样本，抓到句长、开头方式、过渡手法、破折号用法、标点密度、常用句式，再动手。
**样本 > 模式清单**：样本里出现的「tell」是作者的声音，不是病，不要删。中文侧对应 Humanizer-zh 的「用户偏好优先」约束与 lieflat 的「尊重作者风格」。
已给样本还照模式清单删，是这个技能最常见的误改。

### A3 · 英文正文：humanizer 两步 + stop-slop 收尾

1. **标 tells。** 逐段过 §5.1 的 26 条：§1–§5 一次命中即改（强证）；§8/§11/§21 标了 *weak alone*，必须同段有多处证据才动；其余按编号强度当线索（越靠前证据越强）。
2. **写第一稿。** 按 6 类病根对症下药，而不是逐条替换词汇：
   - **Staging**（给自己搭台：宣告要做什么、替读者总结、把话说得很重要）→ 直接说，删掉台子。
   - **Rhythm by rule**（每段同长、每句同构、整齐到机械）→ 按内容分配句子长度，不按目标 CV。
   - **Inflation**（形容词代替判断、拔高、模糊的「很重要/很关键」）→ 换成具体事实、数字、后果。
   - **Formatting by rule**（滥用列表、加粗、破折号连接一切、标题装饰）→ 只在结构真的需要时保留。
   - **Leftovers**（模板残留：占位词、过渡句、多余的「首先/总之」、复述上文）→ 删。
   - **Wrong reader**（对读者说话的方式不对：居高临下、假想敌辩论、把读者当外行反复解释）→ 重写称呼与解释密度。
3. **查残留。** 改完再过一遍 26 条，主要看有没有引入新的 tell——尤其是把「看起来整洁」换成了另一种「看起来整洁」。
4. **stop-slop 收尾（可选，激进档）。** 8 条 Core Rules + 12 项 Quick Checks。只有用户明确要「更狠、更短、更硬」时才全量启用；启用就意味着接受它的「零 em dash」「杀副词」「两项胜过三项」，与 humanizer 冲突处按 §6 裁决。
5. **交付。** 终稿 + 3–6 行说明：处理了哪几类病根、哪几处故意不动及原因。用户只要成品时只给终稿；用户要「看得见过程」时给「第一稿 → 残留 tells → 终稿」。

### A4 · 中文正文：Humanizer-zh 31 条

1. **通读定调。** 先判文体（评论 / 技术 / 公文 / 小说 / 自媒体 / 学术）与读者，再决定哪些「整饬感」是病、哪些是文体要求。Humanizer-zh 的优先级是：**保信息与确定程度 > 用户范围与文体 > 匹配作者声音 > 处理具体表达**。
2. **按 A–F 六组过一遍**（§5.2 表）：A 套话与起手式、B 句式与结构、C 词汇与修饰、D 段落与节奏、E 语气与情绪、F 中文专属 6 条。
3. **找病根，不逐条替换。** 一段读起来像模板，通常是：留白多信息密度低、每段一个套路、形容词代替判断、结构对称到机械、把话说满却没有具体内容。按病根改，改完再回头核对清单。
4. **交付前核对（Humanizer-zh 的清单）：** 信息有无增减；否定与限定有没有被改掉；有没有把「可能/部分/在某种程度上」写成「会/全部」；有没有引入新套话（把「赋能」换成「驱动」不算改好）。
5. **反模式警告：** 2026-09-23 的改版撤回了「排比/破折号/连接词一刀切」。中文里这三样人类用得比 AI 多（lieflat 配对复测亦同），不要按旧教程删。

### A5 · 审阅档（只要问题清单）

逐段给四件事，不写全文改写：

| 字段 | 内容 |
|---|---|
| 位置 | 行号或段落首句 |
| 命中 | 规则编号（§5.1 的 §N / §5.2 的 N / §5.4 的 N） |
| 为什么 | 一句话说明这段为什么读起来像 AI（病根，不是「触发了规则」） |
| 建议 | 一句示例改法（只改这一处，不扩散） |

不要顺手把全文重写；不要打分（除非用户要，打分见 §6 第 5 条）。

---

## 4 · 轨道 B · 慢轨道（中文，lieflat 四步：检测 → 报告 → 改写 → 复测）

### B0 · 前置判定

1. **长度门槛：** lieflat 的脚本对 <500 字符的文本直接报错退出（提示「汉字过少」）。不足 500 字符时，改为人工按 §5.4 与 §5.2 过一遍，并在交付里说明「无脚本指标」。
2. **用途与授权：** lieflat 仓库的 license 为 **NOASSERTION**，其 README 指向付费页（lieflat.work），**商业用途需单独取得授权**。不能确认授权时，只借用它的分级思想人工执行，不对外分发其脚本与报告产物。
3. **是否真要报告：** 用户没提「报告/检测/别乱改」就走轨道 A。提了就严格按 B2 停一次。

### B1 · 第一步：脚本检测

```powershell
$env:PYTHONIOENCODING='utf-8'; $env:PYTHONUTF8='1'
$SK = "<技能根目录>/references/upstream/lieflat-less-ai-tone"   # 技能根目录＝含本 SKILL.md 的那一层
python "$SK/scripts/detect.py" "<文稿路径>" --json > "<临时目录>/detect.json"
python "$SK/scripts/detect.py" "<文稿路径>" --candidates > "<临时目录>/candidates.txt"
```

三个必须知道的坑（都实测过）：

- **Windows 必须先设两个 UTF-8 环境变量。** 否则中文报告在 GBK 编码下抛 `UnicodeEncodeError`（字符 `'\u2212'`）。
- **`>` 重定向会按 cp936 写盘。** 后续 `report.py` 读回时 `UnicodeDecodeError: 0xca`。稳妥写法：`--json` 输出后立刻用 Python 以 `encoding='utf-8'` 读回校验，或改用 `| Out-File -Encoding utf8`。
- **`--candidates` 不是报错。** 它输出的是语义层候选句（正则命中之外的区域），给 B1.5 用。

分级口径（`detect.py` 的 `REGEX_HITS`，可用 `python -c "import detect; print(detect.REGEX_HITS)"` 复得）：

| 级别 | 正则覆盖 | 含义 |
|---|---|---|
| A | 翻案腔 / 提示语冒号 / 起手式 / 「当…时」从句 / 前置话题壳 / 句首连接词 | 强信号，命中即优先处理 |
| B | 顿号并列 ≥3 / 过长前置定语 | 弱信号，需人判断 |
| H | 拟人化喻体 | 人审区，不自动改、不评级 |
| X | 概括替代 / 序数词小标题 / 「这意味着」复述 / 空转句引列表 | 一票不改（§5.4 X 清单） |
| C | 其余弱统计信号 | 只报告，不作删除理由 |
| F | 单模型指纹（如破折号密度 >2/千字） | 只作优先处理线，不作删除理由 |

### B1.5 · 语义层判读（脚本看不出来的那部分）

按 lieflat 的语义层四项判据逐条看 `--candidates` 与正文（判据原文见 `references/upstream/lieflat-less-ai-tone/references/semantic-criteria.md`）：

| 项 | 封闭判据（满足才算） | 处置 |
|---|---|---|
| 同义重命名 | 同段里同一个东西被换成两个不同名字（产品/功能/概念） | 保留一个，全文统一 |
| 衔接连环过长 | 三个及以上分句用同一种连接方式串联（「通过…从而…进而…」） | 拆成两句，或删掉过渡连接词 |
| 结论提示冒号 | 句末冒号 + 后面跟「这就是/这意味着/换句话说」式总结 | 直接说结论，删提示结构 |
| 高度同构三连 | 连续三段以上同骨架（主谓宾 + 同一虚词位置）复用 | 只改其中一段的骨架，不整体重排 |

命中只记候选与规则编号，**不直接改**——要进 B2 的报告让用户决定。

### B2 · 第二步：改前报告（唯一的确认点，必须停）

报告必须包含四部分：

1. **指标摘要**：A/B/C/H/X/F 各级命中数与每千字密度（表格），总量与分布。
2. **逐条候选**：行号 + 原文引文 + 规则编号 + 级别 + 建议处置（改 / 保留 / 交人工）。
3. **不改清单**：X 级 9 项、H 级人审区、引文、代码、专名、结构（标题/列表/表格/前后顺序）。
4. **风险与待确认**：哪些改动可能丢信息或丢限定；哪些句子作者风格明显、改了会失真。

写完**停下**，等用户回复「改 / 不改 / 改哪几条」。没确认就改写＝违反流程，且改完再解释的成本更高。

### B3 · 第三步：改写（最小改动）

lieflat 的改写原则按顺序：**保信息 > 不制造参差 > 结构不动 > 尊重作者风格 > 不代判人审区 > 逐条记录**。落地成六条：

1. 只改确认清单内的句子，逐句最小编辑；能换一个词就不重写整句。
2. 每处改动记录规则编号（B4 的复测报告要用）。
3. H 级（比喻贴切度 / 暗喻 / 拟人）与 X 级（§5.4）不动，交人工。
4. 不改标题层级、段落顺序、列表、表格、引用、代码块；交付时报告覆盖范围。
5. 改了会丢信息或丢限定的句子 → 跳过，并在交付里点名。
6. 不为了「人味」加口语、加第一人称、加情绪——那是改风格，不是去 AI 味。

### B4 · 第四步：复测对比

```powershell
$env:PYTHONIOENCODING='utf-8'; $env:PYTHONUTF8='1'
python "$SK/scripts/report.py" --before "<原稿>" --after "<改后稿>" > "<临时目录>/report.md"
```

`report.py` 依赖 `detect.py`（`from detect import REGEX_HITS`），输出前后各级密度对比表。指标用于核算，**不追求 A/B 清零**：清零往往意味着删多了或改平了。

### B5 · 验收

- 信息与限定无增减（逐段对照，不只看指标）；
- X 级零改动、结构零改动；
- A/B 命中下降，且每一处下降都能对应到具体改法（不能只说「数字降了」）；
- 残留项（故意没改的）在交付里列出原因；
- 用户既要「有人味」又拒绝丢信息时，允许只降 A 级、保留部分 B 级——在交付里说明取舍，不要偷偷删。

---

## 5 · 规则索引（附原文行号，正文见归档）

### 5.1 humanizer 26 条模式（英文，A–F）

强度口径来自原文：编号按「谨慎的作者有多大可能故意这么写」从强到弱排序；§1–§5 单次出现即可判改；标 *weak alone* 的三条（§8/§11/§21）必须同段有其他 tell 才动。

| # | 模式 | 组 | 强度 | 原文 |
|---|---|---|---|---|
| §1 | Not X but Y | A | **★ 一次命中即改** | `references/upstream/humanizer/SKILL.md:61` |
| §2 | One-line closers and dramatic fragments | A | **★ 一次命中即改** | `references/upstream/humanizer/SKILL.md:85` |
| §3 | Sayings that sound deep | A | **★ 一次命中即改** | `references/upstream/humanizer/SKILL.md:111` |
| §4 | Staged run-up before the point | A | **★ 一次命中即改** | `references/upstream/humanizer/SKILL.md:129` |
| §5 | Arguing with no one | A | **★ 一次命中即改** | `references/upstream/humanizer/SKILL.md:153` |
| §6 | Forced triads | B | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:175` |
| §7 | Repeated sentence openings | B | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:191` |
| §8 | Dashes as the universal connector | B | weak alone（需同段多处） | `references/upstream/humanizer/SKILL.md:201` |
| §9 | Stacked qualifiers | B | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:213` |
| §10 | Hyphenated pairs everywhere | B | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:225` |
| §11 | Passive voice and missing subjects | B | weak alone（需同段多处） | `references/upstream/humanizer/SKILL.md:237` |
| §12 | Overused AI words | C | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:251` |
| §13 | Inflated significance | C | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:263` |
| §14 | Vague connection or association | C | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:287` |
| §15 | Shallow -ing phrases | C | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:299` |
| §16 | Sales language | C | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:311` |
| §17 | Borrowed authority | C | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:323` |
| §18 | Avoiding is, are, and has | C | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:341` |
| §19 | Bold as decoration | D | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:357` |
| §20 | Decorative headings | D | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:375` |
| §21 | Curly quotation marks | D | weak alone（需同段多处） | `references/upstream/humanizer/SKILL.md:392` |
| §22 | Chatbot residue | E | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:406` |
| §23 | Knowledge-limit disclaimers and guesses | E | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:418` |
| §24 | A heading repeated in the first sentence | E | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:436` |
| §25 | Writing about the document instead of its subject | E | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:452` |
| §26 | Re-explaining what the reader knows | F | 按编号强度（越靠前越强） | `references/upstream/humanizer/SKILL.md:474` |

组义（A–F 对应原文的六类病根分区）：A 开场与自我搭台；B 节奏与整齐；C 词汇与拔高；D 排版与格式；E 模板残留与过渡；F 对读者的错误预设。

配套必读（同文件）：`Voice`（有样本时怎么读）、`What to return`（交付形态）、`When not to act`（哪些文本不该改）、`Source`（引用的 Wikipedia Signs of AI writing 底稿）。

### 5.2 Humanizer-zh 31 条模式（中文，A–F）

| # | 模式 | 组 | 原文 |
|---|---|---|---|
| 1 | 不是 X，而是 Y | A | `references/upstream/humanizer-zh/SKILL.md:62` |
| 2 | 单句收尾与戏剧性碎片 | A | `references/upstream/humanizer-zh/SKILL.md:72` |
| 3 | 格言与伪深度 | A | `references/upstream/humanizer-zh/SKILL.md:82` |
| 4 | 起跑式铺垫 | A | `references/upstream/humanizer-zh/SKILL.md:92` |
| 5 | 与假想敌辩论 | A | `references/upstream/humanizer-zh/SKILL.md:102` |
| 6 | 强凑三段式 | B | `references/upstream/humanizer-zh/SKILL.md:114` |
| 7 | 句式开头复读 | B | `references/upstream/humanizer-zh/SKILL.md:124` |
| 8 | 破折号当万能连接 | B | `references/upstream/humanizer-zh/SKILL.md:134` |
| 9 | 限定词堆叠 | B | `references/upstream/humanizer-zh/SKILL.md:144` |
| 10 | 生造复合词与连接号 | B | `references/upstream/humanizer-zh/SKILL.md:154` |
| 11 | 被动与缺主语 | B | `references/upstream/humanizer-zh/SKILL.md:164` |
| 12 | AI 高频词 | C | `references/upstream/humanizer-zh/SKILL.md:176` |
| 13 | 意义拔高 | C | `references/upstream/humanizer-zh/SKILL.md:186` |
| 14 | 模糊关联 | C | `references/upstream/humanizer-zh/SKILL.md:196` |
| 15 | 句尾补充式拔高 | C | `references/upstream/humanizer-zh/SKILL.md:206` |
| 16 | 宣传语 | C | `references/upstream/humanizer-zh/SKILL.md:216` |
| 17 | 借权威 | C | `references/upstream/humanizer-zh/SKILL.md:226` |
| 18 | 回避“是／有” | C | `references/upstream/humanizer-zh/SKILL.md:236` |
| 19 | 粗体当装饰 | D | `references/upstream/humanizer-zh/SKILL.md:248` |
| 20 | 装饰性标题 | D | `references/upstream/humanizer-zh/SKILL.md:258` |
| 21 | 引号与中文标点 | D | `references/upstream/humanizer-zh/SKILL.md:268` |
| 22 | 客服腔 | E | `references/upstream/humanizer-zh/SKILL.md:280` |
| 23 | 知识边界免责与猜测填充 | E | `references/upstream/humanizer-zh/SKILL.md:290` |
| 24 | 首句复读标题 | E | `references/upstream/humanizer-zh/SKILL.md:300` |
| 25 | 谈论上一稿 | E | `references/upstream/humanizer-zh/SKILL.md:310` |
| 26 | 层叠的“的” | F | `references/upstream/humanizer-zh/SKILL.md:324` |
| 27 | “进行＋动词” | F | `references/upstream/humanizer-zh/SKILL.md:334` |
| 28 | 被字句堆叠 | F | `references/upstream/humanizer-zh/SKILL.md:344` |
| 29 | 四字词排比 | F | `references/upstream/humanizer-zh/SKILL.md:354` |
| 30 | “随着……的发展”式开头 | F | `references/upstream/humanizer-zh/SKILL.md:364` |
| 31 | 套话收尾 | F | `references/upstream/humanizer-zh/SKILL.md:374` |

其中 **F 组（27–31）是中文专属补充**，英文侧没有对应条目：中文书面语里特有的对称、四字格、破折号、连接词密度、以及「翻译腔」的固定搭配。

配套必读（同文件）：编辑约束与优先级 4 条、工作流程、交付前核对清单、不做的事（不判作者、不承诺过检测器、不做词语黑名单）。

### 5.3 stop-slop 的 8 条 Core Rules / 12 项 Quick Checks / 5 维打分

以下为原文照录（仅调整标题层级与参考文件路径，使其在本技能内可点）：

#### Core Rules

1. **Cut filler phrases.** Remove throat-clearing openers, emphasis crutches, and all adverbs. See [references/phrases.md](references/upstream/stop-slop/references/phrases.md).

2. **Break formulaic structures.** Avoid binary contrasts, negative listings, dramatic fragmentation, rhetorical setups, false agency. See [references/structures.md](references/upstream/stop-slop/references/structures.md).

3. **Use active voice.** Every sentence needs a human subject doing something. No passive constructions. No inanimate objects performing human actions ("the complaint becomes a fix").

4. **Be specific.** No vague declaratives ("The reasons are structural"). Name the specific thing. No lazy extremes ("every," "always," "never") doing vague work.

5. **Put the reader in the room.** No narrator-from-a-distance voice. "You" beats "People." Specifics beat abstractions.

6. **Vary rhythm.** Mix sentence lengths. Two items beat three. End paragraphs differently. No em dashes.

7. **Trust readers.** State facts directly. Skip softening, justification, hand-holding.

8. **Cut quotables.** If it sounds like a pull-quote, rewrite it.

#### Quick Checks

Before delivering prose:

- Any adverbs? Kill them.
- Any passive voice? Find the actor, make them the subject.
- Inanimate thing doing a human verb ("the decision emerges")? Name the person.
- Sentence starts with a Wh- word? Restructure it.
- Any "here's what/this/that" throat-clearing? Cut to the point.
- Any "not X, it's Y" contrasts? State Y directly.
- Three consecutive sentences match length? Break one.
- Paragraph ends with punchy one-liner? Vary it.
- Em-dash anywhere? Remove it.
- Vague declarative ("The implications are significant")? Name the specific implication.
- Narrator-from-a-distance ("Nobody designed this")? Put the reader in the scene.
- Meta-joiners ("The rest of this essay...")? Delete. Let the essay move.

#### Scoring

Rate 1-10 on each dimension:

| Dimension | Question |
|-----------|----------|
| Directness | Statements or announcements? |
| Rhythm | Varied or metronomic? |
| Trust | Respects reader intelligence? |
| Authenticity | Sounds human? |
| Density | Anything cuttable? |

Below 35/50: revise.

### 5.4 lieflat 13 条规则 + X 级永不改清单

| # | 规则 | 检测载体 | 备注 | 原文 |
|---|---|---|---|---|
| 1 | 翻案腔 | A · 正则 | 人类≈0.22/千字（原文） | `references/upstream/lieflat-less-ai-tone/SKILL.md:118` |
| 2 | 提示语冒号 | A · 正则 |  | `references/upstream/lieflat-less-ai-tone/SKILL.md:132` |
| 3 | 起手式 | A · 正则 |  | `references/upstream/lieflat-less-ai-tone/SKILL.md:150` |
| 4 | 翻译腔（四种） | A（过长前置定语为 B）· 正则 | 只处理四种结构 | `references/upstream/lieflat-less-ai-tone/SKILL.md:154` |
| 5 | 顿号罗列过密 | B · 正则 |  | `references/upstream/lieflat-less-ai-tone/SKILL.md:174` |
| 6 | 相邻句结构同款 | B / 结构指标 + 人工复核 |  | `references/upstream/lieflat-less-ai-tone/SKILL.md:180` |
| 7 | 拟人化喻体（人审区，不自动改） | H · 人审区 | 不自动改、不评级 | `references/upstream/lieflat-less-ai-tone/SKILL.md:191` |
| 8 | 破折号（指纹规则，密度决定优先级） | F · 指纹（密度） | >2/千字为优先处理线 | `references/upstream/lieflat-less-ai-tone/SKILL.md:208` |
| 9 | 段首零主语评论（降级：不再自动检测） | 已降级（2026-10-26 起不再检测） |  | `references/upstream/lieflat-less-ai-tone/SKILL.md:217` |
| 10 | 同义重命名（段级） | 语义层 | 第 10–13 条 | `references/upstream/lieflat-less-ai-tone/SKILL.md:229` |
| 11 | 衔接连环过长 | 语义层 |  | `references/upstream/lieflat-less-ai-tone/SKILL.md:240` |
| 12 | 结论提示冒号（语义层版） | 语义层 |  | `references/upstream/lieflat-less-ai-tone/SKILL.md:251` |
| 13 | 高度同构三连 | 语义层 / 指纹 | 封闭判据 | `references/upstream/lieflat-less-ai-tone/SKILL.md:257` |

**X 级清单（永不改，防误改）**——原文照录：

| 特征 | v1 依据 | 配对复测结果 | 处置 |
|------|--------|--------------|------|
| 序数词小标题 | 3.1× | **反转**：人类 8.6% vs AI 4.9% | 永不改 |
| 「这意味着」复述 | 翻译腔收录 | **反向**：人类 0.027 vs AI 0.016/千字 | 永不改 |
| 空转句引列表 | 9.4× | **反向**：人类高一个量级 | 永不改 |
| 概括替代（同段有数也不改） | 语义层 24.7%（单侧口径） | **对称口径净零**：更含糊 24.7% vs 更具体 26.0%，数字保留 98% | 永不改（2026-10-13 撤销 v2 规则 9） |
| 精确数字堆砌 | 曾疑 AI 多 3 倍 | δ−0.06，话题混杂假象 | 永不改 |
| 漂亮词黑名单 | 赋能/闭环/抓手 | δ+0.10 不显著 | 永不改 |
| 名词化、明喻、设问、模糊量词、首先/其次/总之 | 经典清单 | 全部 \|δ\|<0.2 | 永不改 |
| 句长/段落长度不参差 | 曾疑 AI 均匀 | 配对复测两轮均无差异 | 不为节奏改句长 |
| 「其」字用量 | — | 人类更多（反向） | 不删 |

**H 级人审区**（拟人化喻体 / 比喻贴切度 / 暗喻）与 **F 单模型指纹**（破折号密度等）：只列给人看，不作删除理由，不评级。

配套必读（同目录）：`DETECT.md`（分级与检测细节）、`references/upstream/lieflat-less-ai-tone/references/semantic-criteria.md`（语义层判据）、`RESEARCH.md`（配对复测数据与被推翻的预设）、`examples/agent-memory-case/`（原稿 → 改前报告 → 改后全文 → 复测结论的完整案例）。

---

## 6 · 冲突裁决表（四源说法不一致时按这张表）

这张表是本整合层的核心价值：四个上游不是同一个作者写的，硬规则互相打架。执行时**按议题定性，不按来源投票**。

| # | 议题 | 四源各自说法 | 裁决 |
|---|---|---|---|
| 1 | 破折号 | humanizer §8：装饰性连接才改，且单用是 weak alone，样本有破折号就跟着用；Humanizer-zh §8：破折号当万能连接（v2 已撤回一刀切）；stop-slop 6：No em dashes（硬）；lieflat §8：指纹规则，>2/千字为优先处理线，作者风格优先 | 按**密度与功能**判（lieflat 口径）：>2/千字且承担连接功能才处理；作者样本里有破折号就保留。只有 stop-slop 单跑、用户明确要硬稿时才执行「零 em dash」 |
| 2 | 三段式 / 排比 | humanizer §6 forced triads；Humanizer-zh 强凑三段式；stop-slop「Two items beat three」；lieflat 规则 5/13：句内排比人类用得不比 AI 少、宽口径排比无区分力（都不在规则范围），只有「高度同构三连」是信号且需封闭判据 | 只判**是否机械复用**（语义层封闭判据）；清单、枚举、叙事三件事本来该三项就保留。不因「有三项」就删一项 |
| 3 | 词语黑名单 | stop-slop phrases.md（杀副词、删填充语）；humanizer §12 overused AI words；Humanizer-zh 明确不是词语黑名单；lieflat X「漂亮词黑名单 δ+0.10 不显著，永不改」 | 不作删除理由。只处理**功能性冗余**（空洞副词、纯填充语）；中文「赋能/闭环/抓手」这类漂亮词不删，只在该处信息为空时改具体 |
| 4 | 句长 / 段落节奏 | humanizer 4 / stop-slop 6：vary length，别让三段同长；lieflat：不制造参差（配对复测无差异），C 级只报告；Humanizer-zh：不硬拆或硬合 | 不做逐句参差化，也不追 CV 目标值。只在**整篇明显单调**时做一次篇章级决策；局部不动 |
| 5 | 自评打分 | stop-slop：5 维 1–10，<35/50 重写；Humanizer-zh：不附自评分；lieflat：用复测指标代替自评分；humanizer：不给分数，给残留 tells 清单 | 要分数才用 stop-slop 五维，并标注「启发式自评，非度量」；中文轨道以核对清单 + 复测指标为准，不用自评分冒充验收 |
| 6 | 直接改 vs 先报告 | lieflat：必须先报告并停等回复；其余三源：直接给改写 | 用户没要求过程/报告 → 轨道 A 直接改；用户要检测/评分/报告/别乱改，或篇幅长且是成稿 → 轨道 B |
| 7 | 序数词小标题 | lieflat X：永不改（人类反而更多）；humanizer §20 / zh §20：装饰性标题要处理 | 中文不因序数词改；英文仍按 §20 判「标题是装饰还是结构」，是装饰才动 |
| 8 | 设问 | lieflat X 级：「名词化、明喻、设问、模糊量词、首先/其次/总之」整组 |δ|<0.2 无区分力，永不改；humanizer §5 打假想敌（设问是常见载体）；stop-slop：Wh- 开头句重构（指口语化开头，不是所有设问） | 保留设问；只有构成**假想敌辩论**（自问自答替读者立一个不存在的反对者）时才改 |
| 9 | 第一人称 / 口语化 | Humanizer-zh：不为「人味」强行口语化，看文体；lieflat：代码/学术/技术文档不强加「我/你」；stop-slop 5：You beats People；humanizer §19/§24 按文体 | 按文体：技术、学术、公文不硬加第二人称；面向读者的说明文可以，但要具体而非亲昵 |
| 10 | 概括替代（该不该把数字写具体） | lieflat X：永不改（同段有数也不改，净零）；humanizer §13/§14/§16：模糊关联、拔高、销售话术要具体；stop-slop 4：Name the specific thing | 中文段落里数字已有则不动（lieflat）；英文宣传/总结句仍要求具体化（humanizer）；两者不冲突：一个管「已有具体信息别抽象掉」，一个管「本来就空的话要填实」 |

遇到表外冲突，按**三条上位原则**裁决：① 不改变信息与确定程度；② 不改变作者声音与文体；③ 能少改就少改。

---

## 7 · 常用命令

所有路径用正斜杠（Windows 与 POSIX 都认）。`$SK` 指 `references/upstream/lieflat-less-ai-tone` 目录，`<技能根目录>` 指含本 `SKILL.md` 的那一层。

| 目的 | 命令 | 备注 |
|---|---|---|
| 中文单篇检测（轨道 B 第一步） | `python "$SK/scripts/detect.py" "<文稿>" --json` | 单篇可用；<500 字符直接退出 |
| 语义层候选 | `python "$SK/scripts/detect.py" "<文稿>" --candidates` | 给 B1.5 用，不是报错 |
| 前后对比报告（轨道 B 第四步） | `python "$SK/scripts/report.py" --before "<原稿>" --after "<改后稿>"` | 依赖 detect.py，输出 Markdown 表格 |
| 结构保持检查（改前 vs 改后） | `python "<技能根目录>/references/upstream/humanizer-zh/tests/check_structure.py" "<原文>" "<改后文>"` | 输出 JSON，看 `passed` 字段 |
| 英文技能包自检 | `python "<技能根目录>/references/upstream/humanizer/scripts/validate-package.py"` | 通过时输出 `Humanizer package v4.0.0 is valid` |
| 语料级：结构特征对比 | `python "$SK/scripts/check-structure.py" --human <目录...> --ai <目录...>` | 分母是段数；不是单篇工具 |
| 语料级：翻译腔频率 | `python "$SK/scripts/check-translationese.py" <语料目录> [更多目录...]` | 只给 AI 侧绝对频率；无人类语料时只能作参考 |
| 语料级：人类 vs AI 命中率 | `python "$SK/scripts/compare-human-ai.py" --human <目录> --ai <目录>` | 复现原文「区分力」表用 |

`$SK` 指 `references/upstream/lieflat-less-ai-tone`（正斜杠路径，Windows 与 POSIX 都认）。
前五项是单篇工具；标「语料级」的三个是研究脚本，需要成批语料目录，不要在单篇文稿上硬试——它们的分母是段数或语料条数，对单篇没有意义。
归档完整性校验片段：

```python
import hashlib, pathlib
bad = 0; n = 0
for line in open('references/00-manifest.md', encoding='utf-8'):
    line = line.strip()
    parts = line.split('  ', 2)
    if len(parts) != 3 or len(parts[0]) != 64:
        continue
    h, _size, rel = parts
    n += 1
    if hashlib.sha256(pathlib.Path(rel).read_bytes()).hexdigest() != h:
        bad += 1
        print('MISMATCH', rel)
print('checked:', n, 'mismatch:', bad)
```

Windows 下运行任何中文脚本前，先执行：`$env:PYTHONIOENCODING='utf-8'; $env:PYTHONUTF8='1'`。

---

## 8 · 文件地图

本图只画 **Part I 四源**（细到文件）；Part II 九源的文件地图见 §19，全库共 **8723** 个归档文件。

```
luzzy-ai-write/
├─ SKILL.md                      本文件（整合层：路由、流程、索引、裁决）
├─ notice-source.md              13 源署名、许可、改动声明（Part I 四源 + Part II 九源）
└─ references/
   ├─ 00-manifest.md     第一批归档校验清单（sha256 / 字节数 / 路径 三列）
   ├─ 01-merge-record.md         合并记录：两批的关系判断、边界、改名与去重清单
   └─ upstream/                  56 个文件，逐字节原样，未改写任何正文
      ├─ humanizer/               15 文件｜SKILL.md(33KB) README CHANGELOG AGENTS.upstream.md LICENSE scripts/validate-package.py 插件清单
      ├─ stop-slop/                7 文件｜SKILL.md references/{phrases,structures,examples}.md LICENSE CHANGELOG
      ├─ humanizer-zh/             9 文件｜SKILL.md(20KB) tests/{check_structure.py,fixtures} LICENSE CHANGELOG
      └─ lieflat-less-ai-tone/    25 文件｜SKILL.md(28KB) DETECT.md RESEARCH{,en}.md references/semantic-criteria.md scripts/{detect,report,check-structure,check-translationese,compare-human-ai}.py examples/agent-memory-case/ LICENSE
```

归档里两个特殊文件：

- `humanizer/AGENTS.upstream.md`：原仓库根的 `AGENTS.md`，为避免与本机全局 AGENTS.md 语义冲突而改名（内容未改）。
- `humanizer/SKILL.md` 是英文规则原文（33KB）；本文件的 §5.1 只是索引，不含全文。

---

## 9 · 许可与商用

| 来源 | 许可 | 商用 | 本仓处理 |
|---|---|---|---|
| blader/humanizer | MIT | 可 | 归档 LICENSE 原样保留，notice-source.md 署名 |
| hardikpandya/stop-slop | MIT | 可 | 同上 |
| op7418/Humanizer-zh | MIT | 可 | 同上 |
| larashero3-dotcom/lieflat-less-ai-tone | **NOASSERTION**（README 指向 lieflat.work 付费页） | **需单独取得授权** | 归档原样保留（含 LICENSE 原文件）；本文件只做执行引用，不复制其正文；未取得授权前不用于商业交付 |
| 本整合层新增文字（本文件、notice、merge-record） | MIT | 可 | — |

归档正文的版权与许可归各原作者；本整合层只新增编排与索引，不改写上游正文。

---

## 10 · 维护与更新

**不要手改归档文件。** `references/upstream/` 下任何改动都会破坏与 `00-manifest.md` 的一致性，也会失去「一字未删」的保证。要修的永远是本文件、`notice-source.md`、`references/01-merge-record.md`。

更新上游的流程（保持同一策略，不要只更新一半）：

1. clone 新版本到临时目录（不放技能目录内），记录 commit。
2. 按原结构复制到 `references/upstream/<name>/`，排除 `.git`；根目录 `AGENTS.md` 一律改名 `AGENTS.upstream.md`。
3. 逐文件算 SHA-256 与字节数，重写 `references/00-manifest.md`，确认 mismatch=0。
4. 更新本文件 frontmatter 的 `upstream_commits`、`integration_date`、`version`，以及 §8 的文件数与大小。
5. 若上游改了规则编号或增删条目，同步改 §5 的表（表内行号指针也会失效，需重算）。

上游更新时优先看这几处：`humanizer/CHANGELOG.md`（模式增删）、`Humanizer-zh/CHANGELOG.md`（2026-09-23 曾撤回一刀切规则）、`lieflat-less-ai-tone/RESEARCH.md`（配对复测会推翻旧预设，X 级清单由此而来）、`stop-slop/references/`（短语与结构的更新）。

---

## 11 · 未验证与已知边界（NOT_RUN）

写下这些是为了不把「合并完成」误读成「效果已验证」：

- **未做真实稿件盲测与 A/B 对比。** 只做过一次小样本冒烟：`detect.py --json`、`report.py` 在归档路径下跑通并生成了对比报告；未评估改写质量。
- **未验证任何 AI 检测器的通过率。** 四源均明确不保证；本技能同样不承诺。
- **未在非 Windows 宿主实测脚本。** 脚本本身是纯 Python 标准库，理论跨平台，但只在 Windows 上跑过；Windows 需设 UTF-8 环境变量（§4 B1）。
- **lieflat 商用授权未取得。** license 为 NOASSERTION，商业用途需另行授权。
- **未在 Claude Code / Copilot / Codex 等宿主实测加载。** frontmatter 按通用 skill 约定写，宿主差异未验证。
- **归档未做逐行人工校对。** 只做了 SHA-256 一致性校验（证明与原仓库 byte-identical），未逐字比对内容正确性。
- **规则编号与原文行号会随上游更新漂移。** 本文件写的是 2026-11-23 的快照；更新上游后需按 §10 第 5 步重算。

---

来源：blader/humanizer@a32f244 · hardikpandya/stop-slop@8da1f03 · op7418/Humanizer-zh@f4518a8 · larashero3-dotcom/lieflat-less-ai-tone@fe77df0
合并方式：luzzy-distill-skill Mode G（COMPLEMENTARY）· 2026-11-23 · 整合层重写，上游正文零改动

---

## Part II · 学术写作与科研工作流（九源合并）

> Part II 是把 9 个学术类上游仓库合并进来的结果。与 Part I 一样：**本文件只做路由与索引，不是上游的替代品**。
> 9 个仓库的全部文件都原样保存在 `references/upstream/` 下（8667 个文件 / 419.10 MB，不含 .git），
> 逐文件 SHA-256 见 `references/02-manifest-academic.md`；405 个 `SKILL.md` 的逐条清单（名字 + 原始 description + 完整路径）见 `references/03-skill-inventory.md`。
> 上游正文一个字都没有删改；连上游自带的许可证、示例、数据、图片、脚本也都在。

---

## 12 · 九源总览（学术侧）

| # | 仓库（归档目录名） | 它是什么 | SKILL.md | 许可 | 首先想到它，当…… |
|---|---|---|---|---|---|
| 1 | `academic-research-skills` | 12-agent 论文流水线：研究 → 写作 → 完整性检查 → 审稿 → 修改 → 再审 → 定稿；含 5 个技能 | 5 | **CC BY-NC 4.0（禁止商用）** | 要「一条龙」跑完一整篇英文论文；要 5 席位模拟审稿；要 PRISMA 筛文 |
| 2 | `scientific-agent-skills` | 177 个科学技能：生物/化学/材料/医学/物理/ML 的工具与数据库封装 + 写作/审稿/演示工作流，全英文 | 177 | MIT | 英文科研；要调某个专业数据库或工具（scanpy、rdkit、pymatgen……） |
| 3 | `nature-skills` | 24 个 Nature 系期刊工作流：检索、精读、写作、润色、图表、审稿、回复、转 Word/PPT、专利，中英双语路由 | 24 | Apache-2.0 | 单任务、要「Nature 风格」：写一节、润一段、画一张图、回一封信 |
| 4 | `research-paper-writing-skills` | 1 个技能：ML/CV/NLP 论文各章节的写作与修订（彭思达写作笔记封装） | 1 | MIT | 计算机方向论文，按章节逐节写 |
| 5 | `qinyan-academic-skills` | 187 个技能，按 17 个中文分类组织（01 检索与文献管理 … 17）；其中 12 个中文原生（沁言学术skills 10 个 + nsfc-proposal + nssfc-proposal），另有 research-proposal 正文为英文但支持中文输出，其余 174 个为英文（多为 K-Dense 同源版本） | 187 | MIT | **中文任务优先看这里**（其中 12 个中文原生技能；`research-proposal` 可出中文）；要中文界面、中文术语、GB/T 7714 |
| 6 | `cnki-skills` | 10 个知网操作技能：检索、高级检索、解析结果、论文详情、翻页、下载、导出、期刊检索、期刊索引、期刊目录 | 10 | MIT（README 声明；仓库无 LICENSE 文件） | 要在知网里真检索、真下载、真导出 |
| 7 | `scholar-kit` | 1 个技能覆盖全生命周期：多库检索 + 期刊筛选 + 综述矩阵 + 引用审计 + 三线表 + GB/T 7714/APA + 选刊 + rebuttal | 1 | MIT | 要一站式中文助手；要查北核/CSSCI/预警期刊；要做综述对比矩阵 |
| 8 | `paper-qa` | PaperQA2（Python 包，不是 skill）：对本地 PDF 库做带引用的问答与摘要 | 0 | Apache-2.0 | 手上有一堆 PDF，要「带出处地回答」 |
| 9 | `thesis-skills` | 学位论文检查/修复 CLI（不是 skill）：46 个检查模块 + 90 条高校规则 + Word↔LaTeX | 0 | MIT | 中文学位论文定稿前的确定性体检 |

**怎么读这张表：**

1. **先按语言分流。** 中文任务从第 5 行里 12 个中文原生技能（另加 `research-proposal`）+ 第 6、7、9 行入手；英文任务从第 1、2、3、4 行入手；第 8 行按「有没有本地 PDF 库」决定。
2. **按「一次任务 = 一个主技能」使用。** 这些仓库大量互相重叠（见 §17），同时开两个「写作」技能只会得到两套互相打架的规范。
3. **405 个 SKILL.md 不等于 405 种能力。** qinyan 与 scientific 有 123 组同名技能（附录 A 已列全），真正不同的工作流约 280 个；另有大量技能是某个数据库/工具的封装，只在对应学科用得上。

两个不是 skill 的源（paper-qa、thesis-skills）是**可执行代码**，用法见 `references/04-adapters.md` 与 §18；它们没有 `SKILL.md`，所以不在 405 条清单里，但文件一样完整归档。

---

## 13 · 学术侧路由：先定位你在哪一步

```
你现在要做什么？
├─ 还没有题目 / 只有方向
│    → qinyan-topic-analysis（选题分析）+ scientific-brainstorming / hypothesis-generation（§14.3 S0）
├─ 要找文献
│    ├─ 中文 / 知网 → cnki-skills（§18.3）+ qinyan-paper-search + scholar-kit
│    ├─ 英文 / 多库 → nature-academic-search / literature-review / paper-lookup（§14.3 S1）
│    └─ 本地 PDF 库 → paper-qa（§18.1）
├─ 要读一篇论文 → nature-paper-xray / nature-reader / nature-paper-card / qinyan-paper-analysis（S2）
├─ 要写（按文体） → §14.2 写作类型分类索引（15 类产出物）
├─ 已经有稿子，要「去 AI 味 / 像人写的」 → 回 Part I（§2–§4），不是 Part II
├─ 已经有稿子，要「校对 / 查引用 / 查格式 / 查逻辑」 → thesis-skills / nature-ref-verifier / scholar-kit（S7）
├─ 审稿意见回来了 → nature-response / qinyan-nature-review / peer-review（S8）
└─ 要做 PPT / 海报 / Word / 网页 → scientific-slides / latex-posters / nature-paper2ppt / nature-paper2word / paper-2-web（S9）
```

**三条红线（学术侧与 Part I 的最大区别）：**

1. **引用格式先判国标。** 中文期刊/学位论文要 GB/T 7714；ARS 的 5 种格式里**没有** GB/T 7714，别拿它凑。正确来源是 `qinyan-citation`、`scholar-kit`、`nature-paper2word`（CSL 支持 GB/T 7714）。
2. **不编引用、不补 DOI。** 所有上游都写了同一条：检索不到就留省略号或标注缺失。`qinyan-citation` 与 `nature-ref-verifier` 把这条写成了硬规则。
3. **没有任何一个源能「查重 / 降重 / 保证过 AIGC 检测」。** 9 个仓库里没有查重系统对接；Part I 也只做文风，不承诺过检测器。用户要查重时，如实说明并建议学校/期刊指定系统。

---

## 14 · 写作类型分类索引（核心）

这一节回答一个问题：**用户说「帮我写/改一篇 XX」时，到底该打开哪个技能？**

### 14.1 路径约定与用法

- 下表中的 `UP/` = `references/upstream/`。每个条目给的是**技能目录**，其 `SKILL.md` 就是入口（`UP/.../nature-writing/` → `UP/.../nature-writing/SKILL.md`）。
- `qinyan` 的技能多一层中文分类目录（如 `UP/qinyan-academic-skills/skills/02-科学写作与学术交流/scientific-writing/`）；`沁言学术skills` 是它下面的另一个分类目录。
- **首选**=能力最对口、约束最完整的那一个；**备选**=首选不可用或风格不合时的替代；**关键约束**=这一类型最容易犯的错，先看这一列。
- 每条路径都在 §18.6 的脚本里做过存在性校验；索引不是凭印象写的。

### 14.2 主索引：按产出物类型（15 类）

| 编号 | 写作类型 | 首选 | 备选 | 关键约束 |
|---|---|---|---|---|
| T01 | **英文期刊原创论文**（IMRaD / 理论分析 / 案例研究 / 政策简报 / 会议论文） | `UP/academic-research-skills/academic-paper/`（11 模式：full / plan / outline / revision / revision-coach / abstract / lit-review / format-convert / citation-check / disclosure / rebuttal-audit） | `UP/nature-skills/skills/nature-writing/`（按节起草，Nature 风格）；`UP/scientific-agent-skills/skills/scientific-writing/`（IMRaD，CONSORT/STROBE/PRISMA） | ARS 只有 6 种论文结构、5 种引用格式（APA7/Chicago/MLA/IEEE/Vancouver）；中文输出默认**繁体**，要简体必须明说 |
| T02 | **中文期刊论文** | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-writing/`（中文论证骨架：claim–evidence map + 章节职责）+ `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-citation/`（GB/T 7714 等 6 种） | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-polish/`（通用润色）；`UP/scholar-kit/`（GB/T 7714 + 期刊筛选）；`UP/nature-skills/skills/nature-writing/`（中英双语） | 别用 ARS 出中文期刊稿：格式与语言都不对；也**别把 qinyan 目录里的 `scientific-writing` 当中文写作技能**——那是 K-Dense 英文原版的同文副本（APA/AMA/Vancouver，无 GB/T 7714） |
| T03 | **中文学位论文**（本科 / 硕士 / 博士） | `UP/thesis-skills/`（定稿体检：46 模块 + 90 条高校规则 + 5 个规则包） | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-polish/`（学位论文润色）；`UP/nature-skills/skills/nature-paper2word/`（学位论文 Word 排版，支持 GB/T 7714） | thesis-skills 是**检查器不是写手**：它查引用、语言、格式、内容、编译、幻觉风险、统计一致性，不改写正文；写作要另配 T02 的技能 |
| T04 | **文献综述（叙述性）** | `UP/scholar-kit/`（中文原生；`literature.py review --project <课题> --cluster --gaps --verify-gaps` 出对比矩阵与空白核验） | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-topic-analysis/`（选题/脉络）；`UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-analysis/`（单篇证据卡）；`UP/qinyan-academic-skills/skills/01-论文检索与文献管理/literature-review/`（英文系统综述流程）；`UP/nature-skills/skills/nature-literature-pipeline/` | 综述要先定「分类维度」再写；scholar-kit 的矩阵负责横向比较，综述正文由 Agent 按矩阵综合；qinyan 的 `literature-review` 是英文 K-Dense 副本，不是中文写作技能；不要把叙述性综述写成 PRISMA（那是 T05） |
| T05 | **系统综述 / Meta 分析 / PRISMA** | `UP/academic-research-skills/sr-screener/`（PRISMA 筛文） | `UP/academic-research-skills/deep-research/`（8 模式，含系统综述）；`UP/scientific-agent-skills/skills/literature-review/` | PRISMA 要求可复现的检索式与筛选流程，sr-screener 会记录淘汰理由；Meta 分析的统计合并仍要自己做 |
| T06 | **开题报告 / 研究计划** | `UP/qinyan-academic-skills/skills/02-科学写作与学术交流/research-proposal/`（正文英文，支持中英输出，可产出中文，博士申请/研究计划） | `UP/nature-skills/skills/nature-proposal-writer/`（frontmatter name=`researchwrite`，中文 pipeline）；`UP/qinyan-academic-skills/skills/04-研究方法与科学思维/hypothesis-generation/` | 开题的核心是「问题—假设—方法—可行性」四段对齐，不是把综述抄一遍；研究计划要写清里程碑与风险；qinyan `research-proposal` 与 `nature-proposal-writer` 二选一，不要同时改 |
| T07 | **基金申请书**（NSFC / NSSFC / NSF / NIH / ERC） | `UP/qinyan-academic-skills/skills/04-研究方法与科学思维/nsfc-proposal/`（国自然） | `UP/qinyan-academic-skills/skills/04-研究方法与科学思维/nssfc-proposal/`（国社科）；`UP/qinyan-academic-skills/skills/04-研究方法与科学思维/research-grants/`；`UP/scientific-agent-skills/skills/research-grants/` | 基金本子有官方模板与字数限制，先拿模板再让技能填；评审语言与论文不同（要「创新点 + 可行性 + 预期成果」） |
| T08 | **会议论文与海报** | `UP/scientific-agent-skills/skills/venue-templates/`（会议模板） | `UP/scientific-agent-skills/skills/latex-posters/`（LaTeX 海报）；`UP/scientific-agent-skills/skills/pptx-posters/`（PPT 海报）；`UP/qinyan-academic-skills/skills/03-学术演示与可视化/latex-posters/`（英文版；与 scientific 同名不同版本） | 先确认会议是双盲还是单盲、页数限制、模板版本；海报字号与信息密度和论文完全不同；中文海报没有专门模板，可复用这些模板但需自行中文化 |
| T09 | **审稿意见 / 回复信（rebuttal / response letter）** | `UP/nature-skills/skills/nature-response/`（逐条回复） | `UP/nature-skills/skills/nature-reviewer/`（先模拟审稿人）；`UP/academic-research-skills/academic-paper-reviewer/`（5 席位）；`UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-review/`（中文审稿意见） | 回复信必须「意见原文 → 回应 → 改动位置」三列对齐；不要反驳情绪，只反驳证据；改动要回填到正文 |
| T10 | **投稿材料**（cover letter / highlights / submission package） | `UP/nature-skills/skills/nature-writing/`（`task=submission-package`，首次投稿材料） | `UP/qinyan-academic-skills/skills/02-科学写作与学术交流/venue-templates/`（期刊模板）；`UP/scholar-kit/`（选刊）；`UP/nature-skills/skills/nature-figure/`（graphical abstract / TOC 图） | cover letter 不要复述摘要；要写「为什么适合这本刊」；highlights 通常 3–5 条、每条限字数；graphical abstract 按 nature-writing 的边界归 nature-figure |
| T11 | **学术演示**（组会 / 答辩 / 会议 slides） | `UP/nature-skills/skills/nature-paper2ppt/`（**中文**论文/组会/答辩 PPTX，带源图与讲稿备注） | `UP/scientific-agent-skills/skills/scientific-slides/`（英文会议 slides）；`UP/qinyan-academic-skills/skills/03-学术演示与可视化/paper-slide-deck/`（英文版）；`UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-figures/`（中文科研绘图） | 答辩 PPT 与会议 PPT 结构不同：答辩要「工作量 + 创新点 + 不足」，会议要「问题 + 方法 + 结果」；中文任务优先 `nature-paper2ppt`，英文会议才用 `scientific-slides` |
| T12 | **专利（技术交底书）** | `UP/nature-skills/skills/nature-paper-to-patent/`（中文专利草稿 + DOCX） | `UP/qinyan-academic-skills/skills/12-科学数据库/uspto-database/`（仅专利检索，不撰写） | 专利要写「权利要求」而不是「论文贡献」；公开前先确认新颖性与保密要求 |
| T13 | **图表与数据可视化** | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-figures/`（**中文**科研绘图：单图/多面板、Python/R 代码、SVG/PDF/TIFF、图注与可访问性检查） | `UP/nature-skills/skills/nature-figure/`（Nature 英文规范）；`UP/scientific-agent-skills/skills/scientific-visualization/`；`UP/scientific-agent-skills/skills/scientific-schematics/`（示意图）；`UP/scientific-agent-skills/skills/markdown-mermaid-writing/`（流程图） | 图要先定「这张图要证明什么」，再选图型；配色与字号按期刊要求；不要用默认 Excel 风格；中文图注优先 `qinyan-nature-figures`，投 Nature 系再按 `nature-figure` 复核 |
| T14 | **排版与交付**（Word / LaTeX / PDF / 网页） | `UP/nature-skills/skills/nature-paper2word/`（Markdown → 期刊/学位论文 Word，OMML 公式、三线表、交叉引用、GB/T 7714） | `UP/qinyan-academic-skills/skills/02-科学写作与学术交流/paper-2-web/`（论文转网页）；`UP/scientific-agent-skills/skills/latex-posters/`（LaTeX） | paper2word 的输入会先归一化为 Markdown（可来自粘贴文本、`.txt`、`.md`、旧 `.docx`、PDF），但不保留原排版；HTML 标签会被阻断替换。转换前先把稿子定稿，否则往返改格式很痛 |
| T15 | **论文校对与质量检查**（引用 / 格式 / 语言 / 内容 / 统计 / 幻觉） | `UP/thesis-skills/`（确定性检查：`10-check-references`、`11-check-language`、`12-check-format`、`13-check-content`、`14-check-language-deep`、`15-check-compile`、`18-verify-references`、`19-check-hallucination-risk`、`20-check-claim-citation`、`25-check-statistical-consistency`、`27-final-audit-report`） | `UP/nature-skills/skills/nature-ref-verifier/`（引用核验）；`UP/scholar-kit/`（claim 极性 / 无出处审计）；`UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-review/`（中文审稿意见）；`UP/academic-research-skills/academic-paper/`（`citation-check` 模式） | thesis-skills 是**检查器不是改写器**：只发现和定位问题，修改要回到写作技能；英文稿引用核验用 nature-ref-verifier；查重 / AIGC 检测不在能力范围 |

### 14.3 副索引 A：按写作阶段

| 阶段 | 你要做的事 | 主入口 | 备选 / 说明 |
|---|---|---|---|
| S0 | 选题、找 gap、立假设 | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-topic-analysis/` | `UP/qinyan-academic-skills/skills/04-研究方法与科学思维/scientific-brainstorming/`；`UP/qinyan-academic-skills/skills/04-研究方法与科学思维/hypothesis-generation/`；`UP/academic-research-skills/deep-research/`（socratic 模式） |
| S1 | 检索文献（中/英/多库） | `UP/nature-skills/skills/nature-academic-search/` | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-search/`；`UP/scholar-kit/`；`cnki-skills`（§18.3）；`UP/scientific-agent-skills/skills/paper-lookup/` |
| S2 | 精读单篇、做卡片 | `UP/nature-skills/skills/nature-paper-xray/` | `UP/nature-skills/skills/nature-reader/`；`UP/nature-skills/skills/nature-paper-card/`；`UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-analysis/` |
| S3 | 证据综合、综述矩阵 | `UP/scholar-kit/`（中文原生；对比矩阵 + claim 审计 + 空白核验） | `UP/qinyan-academic-skills/skills/01-论文检索与文献管理/literature-review/`（英文系统综述）；`UP/academic-research-skills/sr-screener/`（系统综述） |
| S4 | 大纲与起草 | `UP/academic-research-skills/academic-paper/`（plan/outline 模式） | `UP/nature-skills/skills/nature-writing/`（单节）；`UP/research-paper-writing-skills/research-paper-writing/`（ML/CV/NLP） |
| S5 | 语言润色（学术） | `UP/nature-skills/skills/nature-polishing/`（英文） | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-polish/`（中文通用）；`UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-polishing/`（Nature 级）；Part I 的「去 AI 味」是另一件事 |
| S6 | 引用与参考文献 | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-citation/`（GB/T 7714 等 6 种） | `UP/nature-skills/skills/nature-citation/`；`UP/scholar-kit/`；`UP/scientific-agent-skills/skills/citation-management/` |
| S7 | 校对：引用/格式/语言/内容 | `UP/thesis-skills/`（确定性检查） | `UP/nature-skills/skills/nature-ref-verifier/`（引用核验）；`UP/scholar-kit/`（claim 极性/无出处审计）；`UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-review/`（中文审稿意见） |
| S8 | 审稿模拟与回复 | `UP/nature-skills/skills/nature-reviewer/` | `UP/nature-skills/skills/nature-response/`；`UP/academic-research-skills/academic-paper-reviewer/`；`UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-review/` |
| S9 | 投稿、演示、交付 | `UP/scientific-agent-skills/skills/venue-templates/` | `UP/nature-skills/skills/nature-paper2ppt/`；`UP/nature-skills/skills/nature-paper2word/`；`UP/scientific-agent-skills/skills/scientific-slides/` |
| S10 | 统计与数据支持 | `UP/scientific-agent-skills/skills/statistical-analysis/` | `UP/scientific-agent-skills/skills/statistical-power/`；`UP/nature-skills/skills/nature-statistics/`；`UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-statistics/` |

### 14.4 副索引 B：按语言与地区

| 语言场景 | 默认首选 | 不要用 |
|---|---|---|
| **简体中文**（大陆期刊、学位论文、基金） | `qinyan-academic-skills` 的 **12 个中文原生技能**（`qinyan-*` 10 个 + `nsfc-proposal` / `nssfc-proposal`）+ `research-proposal`（支持中文输出）+ `scholar-kit` + `cnki-skills` + `thesis-skills` + `nature-paper2word`（GB/T 7714） | ARS 的 `academic-paper`（中文默认繁体、无 GB/T 7714）；`scientific-agent-skills`（全英文）；qinyan 其余 174 个英文技能 |
| **英文**（国际期刊、会议） | `academic-research-skills`（整篇流水线）+ `nature-skills`（单任务）+ `scientific-agent-skills`（学科工具）+ `research-paper-writing-skills`（CS/ML） | qinyan 的 12 个中文原生技能 + `research-proposal`（中文产出；术语与规范按中文场景写）；qinyan 其余 174 个英文技能不受此限 |
| **中英双语**（中文作者写英文稿、或双语投稿） | `nature-skills`（description 中英双语、按任务路由） | 不要在两个语言版本之间来回改同一段：先定主语言，再一次译完 |
| **繁体中文** | ARS 默认输出即是繁体；或 `qinyan-paper-polish` 后手工转 | 不要用 ARS 的默认稿直接投大陆期刊 |

### 14.5 副索引 C：按学科领域

| 学科 | 首选技能 | 说明 |
|---|---|---|
| 医学 / 临床 | `UP/scientific-agent-skills/skills/clinical-reports/`、`UP/scientific-agent-skills/skills/clinical-decision-support/`、`UP/scientific-agent-skills/skills/treatment-plans/`；`UP/qinyan-academic-skills/skills/02-科学写作与学术交流/medical-imaging-review/` | 报告规范（CONSORT/STROBE/PRISMA）在 `scientific-writing` 里；影像综述用 medical-imaging-review |
| 生物 / 组学 | `UP/scientific-agent-skills/skills/scanpy/`、`UP/scientific-agent-skills/skills/pydeseq2/`、`UP/scientific-agent-skills/skills/biopython/`、`UP/scientific-agent-skills/skills/pysam/`、`UP/scientific-agent-skills/skills/anndata/` 等 | 177 个技能里大半是这类工具封装；写作仍走 T01/T02 |
| 化学 / 材料 | `UP/scientific-agent-skills/skills/rdkit/`、`UP/scientific-agent-skills/skills/pymatgen/`、`UP/scientific-agent-skills/skills/pycalphad/`、`UP/scientific-agent-skills/skills/deepchem/` | 计算与表征工具为主 |
| 计算机 / ML / CV / NLP | `UP/research-paper-writing-skills/research-paper-writing/` | 彭思达写作笔记：按章节讲「怎么把方法写成论文」；配套 `UP/scientific-agent-skills/skills/pytorch-lightning/` 等工具 |
| 经济 / 社科 | `UP/nature-skills/skills/nature-social-science/`；`UP/qinyan-academic-skills/skills/04-研究方法与科学思维/nssfc-proposal/` | 社科基金用 nssfc；实证论文的识别策略与稳健性检验要自己把关 |
| 人文 / 理论思辨 | `UP/academic-research-skills/academic-paper/`（Theoretical Analysis 结构） | 9 源里没有专门的人文学科写作技能；ARS 的理论分析结构 + Part I 的文风规则是最接近的组合 |

### 14.6 这张索引怎么自检

1. **路径存在**：§18.6 脚本会抽出本文所有 `references/upstream/...` 路径并逐个 `os.path.exists`，输出 `checked / missing`。
2. **能力对得上**：每条「首选」都对照过该技能 `SKILL.md` 的 frontmatter description 与正文目录，不是按仓库名猜的；`03-skill-inventory.md` 里留有原始 description 可复核。
3. **不与 Part I 打架**：Part II 只管学术文体与流程；「去 AI 味」的规则、阈值、冲突裁决全部以 Part I 为准，两边不重复定义。
4. **一条类型只给一个首选**：两选一是刻意的，防止「两个技能各改一半」把稿子改坏。

---

## 15 · 三条端到端主线

索引是「点」，下面给三条「线」：每条线按顺序走，前一步的产出就是后一步的输入。三条线都只在**用户明确要走完整流程**时使用；只做其中一步时直接跳 §14。

### 15.1 主线 A：英文期刊论文（ARS 流水线）

| 步 | 技能 | 输入 | 产出 | 检查点 |
|---|---|---|---|---|
| A0 | `UP/academic-research-skills/academic-paper/`（`plan` 模式） | 研究材料（数据、图、实验记录）、目标期刊 | 论文计划：结构、图表清单、证据缺口 | 先确认 6 种结构选哪一种（IMRaD / Thematic LR / Theoretical / Case Study / Policy Brief / Conference）；选错结构后面全白写 |
| A1 | `UP/academic-research-skills/deep-research/` | 题目、关键词 | 检索报告、证据表 | 8 个模式按任务选；查新结论要能落到「gap 在哪」 |
| A2 | `academic-paper`（`outline` 模式） | A0 + A1 | 章节大纲 + 每节论点 | 大纲先过用户确认，再动笔 |
| A3 | `academic-paper`（`full` 模式）或 `UP/nature-skills/skills/nature-writing/` | 大纲、材料 | 各节初稿 | ARS 适合整篇；nature-writing 适合按节重写论证 |
| A4 | `academic-paper`（`citation-check` / `format-convert`） | 初稿 | 引用问题清单 | 只能转 APA7 / Chicago / MLA / IEEE / Vancouver；中文格式见 §16.1 |
| A5 | `UP/academic-research-skills/academic-paper-reviewer/` | 匿名稿 | 5 席位审稿意见（方法/统计/写作/伦理/领域） | 审稿是模拟的，不等于真实同行评审 |
| A6 | `academic-paper`（`revision` / `revision-coach`） | 审稿意见 + 稿 | 修改稿 / 修改策略 | 逐条对齐意见，改一处记一处 |
| A7 | `UP/nature-skills/skills/nature-polishing/` | 修改稿 | 语言终稿 | 只改语言，不动事实与术语 |
| A8 | `UP/nature-skills/skills/nature-writing/`（首次投稿材料） | 终稿 | cover letter、highlights | 不要复述摘要 |
| A9 | `UP/nature-skills/skills/nature-paper2word/` 或期刊 LaTeX 模板 | Markdown 终稿 | 投稿用 Word/PDF | 先定稿再转格式 |

### 15.2 主线 B：中文学位论文（本科 / 硕士 / 博士）

| 步 | 技能 | 输入 | 产出 | 检查点 |
|---|---|---|---|---|
| B0 | `UP/thesis-skills/90-rules/`（`packs/`） | 学校格式文件 | 选定的规则包 | 先看 5 个内置包（`university-generic` / `tsinghua-thesis` / `tsinghua-thesis-experimental` / `journal-generic` / `demo-university-thesis`）哪个匹配；不匹配就按 `THESIS_RULE_PACKS.md` 建包 |
| B1 | `UP/qinyan-academic-skills/skills/02-科学写作与学术交流/research-proposal/`（支持中文输出）或 `UP/nature-skills/skills/nature-proposal-writer/`（中文 pipeline） | 方向、预实验 | 开题报告 | 问题—假设—方法—可行性四段对齐 |
| B2 | `cnki-skills`（§18.3）+ `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-search/` | 关键词 | 文献列表 + PDF | 知网导出用 `cnki-export` 直接出 GB/T 7714 文本 |
| B3 | `UP/scholar-kit/`（中文原生）+ `UP/qinyan-academic-skills/skills/01-论文检索与文献管理/literature-review/`（英文系统综述参考） | 文献 | 综述章节 + 对比矩阵 | 先定分类维度；矩阵里每篇的结论、方法、样本、局限四列要齐 |
| B4 | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-writing/` | 大纲、数据 | 正文章节 | 中文正文不要用英文 IMRaD 套话直译；术语前后一致；`02-科学写作与学术交流/scientific-writing` 是英文副本，不要拿它写中文 |
| B5 | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-polish/` | 章节初稿 | 润色稿 | 保持作者观点；学位论文润色优先于「降 AI 味」，Part I 只在用户明确要求时叠加 |
| B6 | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-citation/` | 文献元数据 | GB/T 7714 参考文献表 | 检索不到的字段留省略号，绝不编造 |
| B7 | `UP/nature-skills/skills/nature-paper2word/` | Markdown 稿 | 学位论文 Word（三线表、题注、交叉引用、目录域、分节页码） | 摘要、公式编号、参考文献格式一次成型 |
| B8 | `UP/thesis-skills/`（`run_check_once.py`） | Word/LaTeX 项目 | `reports/run-summary.json` + `final-audit-report` | 先 `--skip-compile` 跑逻辑检查，再补 LaTeX 编译检查 |
| B9 | `thesis-skills` 的 `19-check-hallucination-risk` / `20-check-claim-citation` | 终稿 | 幻觉引用风险 + 主张-引用支撑分级 | 高风险条目逐条回原文核对 |
| B10 | `thesis-skills` 的 `run_fix_cycle.py` | B8/B9 的问题清单 | 修复补丁（先 dry-run） | 补丁必须人工确认后再写回 |

### 15.3 主线 C：系统综述 / Meta 分析（PRISMA）

| 步 | 技能 | 输入 | 产出 | 检查点 |
|---|---|---|---|---|
| C0 | 人工 | 研究问题（PICO） | 方案 | 技能不代注册 PROSPERO；注册与伦理自己办 |
| C1 | `UP/academic-research-skills/sr-screener/` | 检索式、数据库 | 检索记录 + 筛选流程 | 检索式、日期、库名要可复现 |
| C2 | `sr-screener` | 题录 | PRISMA 流程图数据（识别/去重/筛题/全文/纳入） | 每个淘汰都要有理由码 |
| C3 | `UP/nature-skills/skills/nature-paper-card/` 或 `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-analysis/` | 纳入全文 | 单篇证据卡 | 统一字段：设计、样本、干预、结局、偏倚 |
| C4 | `UP/qinyan-academic-skills/skills/04-研究方法与科学思维/scholar-evaluation/` | 证据卡 | 质量评价 | 评价工具要与研究类型匹配（RoB 2 / ROBINS-I / NOS 等） |
| C5 | `UP/scholar-kit/`（综述对比矩阵） | 证据卡 | 横向对比矩阵 | 矩阵是写作的骨架，不是装饰 |
| C6 | `UP/academic-research-skills/academic-paper/`（Thematic Literature Review 结构）或 `UP/qinyan-academic-skills/skills/01-论文检索与文献管理/literature-review/` | 矩阵 | 综述正文 | 叙述性综述与系统综述的写法不同，别混 |
| C7 | `UP/scientific-agent-skills/skills/scientific-schematics/` | PRISMA 数据 | 流程图 | 数字必须与 C2 一致 |
| C8 | `UP/academic-research-skills/academic-paper-reviewer/` | 综述稿 | 模拟审稿 | 重点查检索遗漏与方法透明度 |

---

## 16 · 中文合规与格式

### 16.1 参考文献：GB/T 7714 的三个正确来源

| 来源 | 能力 | 什么时候用 |
|---|---|---|
| `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-citation/` | 通过沁言学术 OpenAPI 检索元数据，按 GB/T 7714 / IEEE / APA / MLA / Chicago / Harvard 输出；缺失字段留省略号 | 中文期刊、学位论文的参考文献表；需要「检索 + 格式化」一条龙 |
| `UP/scholar-kit/` | GB/T 7714 与 APA 格式化、纯 ASCII BibTeX、多库检索 | 要 BibTeX；要同时管中文与英文文献；要期刊筛选 |
| `UP/nature-skills/skills/nature-paper2word/` | CSL 渲染，支持 GB/T 7714 / APA / Nature / IEEE | 已经在写 Markdown、要在导出 Word 时统一渲染参考文献 |

**必须记住的反例：** `academic-research-skills` 的 `format-convert` / `citation-check` 只支持 APA 7.0（含中文著录规则）、Chicago、MLA、IEEE、Vancouver，**没有 GB/T 7714**。中文期刊/学位论文拿它转格式，出来的是错的。

### 16.2 学位论文格式与规则包

- `thesis-skills` 的规则包在 `UP/thesis-skills/90-rules/packs/`：`university-generic`（通用）、`tsinghua-thesis`（清华）、`tsinghua-thesis-experimental`、`journal-generic`（期刊）、`demo-university-thesis`（示例）。`--ruleset <包名>` 选用。
- 规则包是「90 条高校规则」的载体；学校有自己的格式文件时，按 `UP/thesis-skills/90-rules/THESIS_RULE_PACKS.md` 新建包（`create_pack.py` / `export_pack.py` / `lint_pack.py`）。
- 版式类检查（字号、行距、页边距、标题层级、图表题注）走 `12-check-format`；参考文献真实性与一致性走 `10-check-references` / `17-final-reference-set` / `18-verify-references`。
- 导出 Word 时用 `nature-paper2word`：摘要、OMML 公式、三线表、题注、交叉引用、目录域、分节页码、CSL 参考文献一次成型。

### 16.3 语言、术语与中英混排

| 任务 | 用哪个 | 注意 |
|---|---|---|
| 中文通用润色（论文/学位论文/报告） | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-polish/` | 保持原观点与研究内容；不指定期刊时的默认选择 |
| 中文 Nature 级润色 | `UP/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-polishing/` | 章节级论证重构、声称—证据边界、投稿级英文精修 |
| 英文润色 / 学术翻译 / LaTeX 版式修复 | `UP/nature-skills/skills/nature-polishing/` | 只改语言，不动事实、术语与证据边界 |
| 术语一致性 | `UP/thesis-skills/11-check-language` / `14-check-language-deep`；`UP/scholar-kit/` | 缩写首次出现要给全称；中英术语表要固定 |
| 数字、单位、不确定度 | `UP/scientific-agent-skills/skills/uncertainty-and-units/` | 有效数字与单位换算不要手改 |

### 16.4 学术诚信与能力边界（必须对用户说清）

1. **不编引用。** 所有引用必须来自真实检索到的元数据；缺字段留省略号或 `[缺失]`。`qinyan-citation` 把这条写成「极其重要」的硬规则，`nature-ref-verifier` 与 `thesis-skills/19-check-hallucination-risk` 是它的检查器。
2. **不代写。** 这些技能是写作助手：结构、语言、格式、检查可以帮，研究设计、数据、结论与署名责任在作者。
3. **没有查重。** 9 个仓库都不对接知网/万方/ Turnitin 查重；不要承诺「降重」。
4. **没有 AIGC 检测。** 想「去 AI 味」用 Part I；那部分明确不保证过任何检测器。
5. **统计不是自动的。** `statistical-analysis` / `statistical-power` / `qinyan-nature-statistics` 给方法与代码建议，不能替代统计师；`thesis-skills/25-check-statistical-consistency` 只查报告内部一致性。

### 16.5 中文默认与繁体问题

- `academic-research-skills` 的默认中文输出是**繁体**（上游面向港台/海外作者）；大陆期刊投稿必须显式要求简体，或直接用 qinyan 的 12 个中文原生技能（`qinyan-*` 10 个 + `nsfc/nssfc`）与 `research-proposal`（可出中文）。
- `nature-skills` 的 description 是中英双语，按任务语言路由；同一个技能可以处理中英，但**一次只用一种主语言**。
- 中文文献的英文著录（作者拼音、期刊译名、卷期页）按 APA 7.0 的中文规则处理（ARS 的 APA 实现里带这部分）；GB/T 7714 则按国标用中文标点与全角符号。

---

## 17 · 重叠与冲突裁决（学术侧）

九源之间大量重叠。规则只有一条：**一次任务只选一个主技能，其余当资料源；不要同时开两个「写作」技能。**

| 冲突 | 裁决 | 理由 |
|---|---|---|
| qinyan 与 scientific 的 123 组同名技能 | **先看语言**：qinyan 同名技能绝大多数仍是英文，不是中文翻译；只有 12 个中文原生技能与 `research-proposal`（可出中文）按中文优先，其余按完整度选（默认 `scientific` 版），不要因为放在 qinyan 目录就当中文技能 | 同名不等于同文：两库文件 hash 全部不同，但语言多为英文；混用会出现两套术语与两套参数 |
| `nature-X` 与 `qinyan-nature-X` | 英文/原版流程用 `nature-X`；中文任务用 `qinyan-nature-X` | qinyan 版是中文重写，不是逐字翻译；两者章节结构有差异 |
| `qinyan-paper-polish` vs `qinyan-nature-polishing` vs `nature-polishing` | 通用中文润色 → `qinyan-paper-polish`；Nature 级中文 → `qinyan-nature-polishing`；英文 → `nature-polishing` | 三者的「改写力度 / 是否重构论证」不同；通用润色不乱动结构 |
| `academic-paper`（ARS）vs `nature-writing` | 整篇多轮流水线 → ARS；单节起草/重构 → nature-writing | ARS 是 12-agent 编排，重；nature-writing 是单任务路由，轻 |
| `academic-paper-reviewer` vs `nature-reviewer` vs `peer-review` | 5 席位模拟 → ARS；Nature 审稿人视角 → nature-reviewer；通用同行评审 → peer-review | 席位模型与评审表不同，按需要的「严格度」选 |
| `thesis-skills` vs `scholar-kit` vs `qinyan-paper-polish` | 定稿体检 → thesis-skills；全流程助手 → scholar-kit；润色 → qinyan-paper-polish | thesis-skills 是确定性检查器，不改内容；scholar-kit 是「陪跑」；润色只管语言 |
| `paper-qa` vs `nature-academic-search` vs `cnki-skills` | 本地 PDF 库问答 → paper-qa；英文在线检索 → nature-academic-search；知网 → cnki-skills | 数据源不同；paper-qa 不联网找新文献 |
| `citation-management`（qinyan/scientific）vs `qinyan-citation` vs `nature-citation` | 文献库管理（Zotero/EndNote 同步）→ citation-management；中文格式生成 → qinyan-citation；英文引用插入 → nature-citation | 「管理库」「生成格式」「插入正文」是三件事 |
| `nature-figure` vs `scientific-visualization` vs `qinyan-nature-figures` | Nature 级图表 → nature-figure；通用科研绘图 → scientific-visualization；中文说明 → qinyan-nature-figures | 图型规范与配色体系不同 |
| `nature-paper2word` vs `paper-2-web` vs `thesis-skills` | Word 交付 → paper2word；网页 → paper-2-web；检查 → thesis-skills | 交付形态不同，不要串 |
| `nature-academic-search` vs `literature-review` vs `deep-research` vs `scholar-kit` vs `research-lookup` | 快速找文献 → nature-academic-search；写综述 → literature-review；深度调研 → deep-research；中文全流程 → scholar-kit；通用检索 → research-lookup | 前三个是「检索深度」递增，后两个是「中文/通用」替代 |
| Part I（去 AI 味）与 Part II（学术写作） | 文风问题回 Part I；文体、结构、引用、格式问题用 Part II | 两边规则会打架：Part I 反对模板化连接词，学术写作又需要固定结构。先保学术规范，再按 Part I 清文风 |

---

## 18 · 常用命令与自检

### 18.1 paper-qa（本地 PDF 库带引用问答）

```bash
pip install "paper-qa>=5"        # 需要 Python 3.11–3.14；索引默认存 ~/.pqa/
export OPENAI_API_KEY=sk-...     # 或任意 LiteLLM 兼容模型 / 本地 llamafile
cd <论文 PDF 目录>
pqa ask "What is PaperQA2?"      # 首次索引当前目录，二次复用
pqa -i "answers" search "关键词"  # 检索历史答案
```

完整说明见 `references/04-adapters.md` §1 与 `UP/paper-qa/README.md`（1248 行）。

### 18.2 thesis-skills（学位论文检查）

```bash
cd references/upstream/thesis-skills
python run_check_once.py \
  --project-root examples/minimal-latex-project \
  --ruleset university-generic \
  --skip-compile
# 报告写到 <project-root>/reports/：run-summary.json、readiness-report.json
```

三个入口：`run_check_once.py`（只检查）、`run_fix_cycle.py`（检查→修复→复检，先 dry-run）、`run_evidence_pipeline.py`（引用账本 + claim-citation 分级）。

> 注意：上面这条命令会把 `reports/` 写进归档目录。**归档必须保持只读**——真跑时先把 `references/upstream/thesis-skills/` 复制到临时目录（本库 2026-11-23 的冒烟就是这么做的，见 `01-merge-record.md` §4），再在副本里执行。

### 18.3 cnki-skills（知网 10 技能）

```bash
claude mcp add chrome-devtools -- npx -y chrome-devtools-mcp@latest
# 需要 Chrome + 知网账号；下载时手动登录，脚本不代登录
```

调用顺序：`cnki-search` → `cnki-advanced-search` → `cnki-parse-results` → `cnki-paper-detail` → `cnki-navigate-pages` → `cnki-download` → `cnki-export`；期刊线：`cnki-journal-search` → `cnki-journal-index` → `cnki-journal-toc`。

### 18.4 academic-research-skills 的脚本层

5 个 `SKILL.md` 是编排说明，实际工作在同目录 `scripts/*.py`（`arxiv_client.py`、`bibliographic_integrity_signals.py`、`ars_*.py`、`audit_*.py`、`build_*.py` 等）。它们假设**当前工作目录 = 技能目录**，按 `SKILL.md` 里的相对路径读写；输入适配器在 `scripts/adapters/`（`folder_scan` / `zotero` / `obsidian`）。不要猜参数，按各 `SKILL.md` 的 Inputs 段走。

### 18.5 归档完整性校验（8667 个文件）

在本技能根目录（`SKILL.md` 所在目录）下保存为 `verify_archive.py` 并执行：

```python
import hashlib, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent
MAN = ROOT / "references" / "02-manifest-academic.md"
pat = re.compile(r"^([0-9a-f]{64})\s+(\d+)\s+(\S.*)$")
checked = mismatch = missing = 0
for line in MAN.read_text(encoding="utf-8").splitlines():
    m = pat.match(line.strip())
    if not m:
        continue
    sha, size, rel = m.group(1), int(m.group(2)), m.group(3)
    p = ROOT / rel
    if not p.is_file():
        missing += 1; print("MISSING", rel); continue
    b = p.read_bytes()
    if len(b) != size or hashlib.sha256(b).hexdigest() != sha:
        mismatch += 1; print("MISMATCH", rel)
    else:
        checked += 1
print(f"checked: {checked} mismatch: {mismatch} missing: {missing}")
```

期望输出：`checked: 8667 mismatch: 0 missing: 0`。（第一批四源 56 个文件的清单是 `references/00-manifest.md`，格式相同，另跑一次即可。）

### 18.6 索引路径校验（本文件里每条路径都要能落地）

```python
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent
text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
paths = sorted(set(re.findall(r"`((?:UP|references/upstream)/[^`]+)`", text)))
bad = []
for raw in paths:
    rel = raw.replace("UP/", "references/upstream/", 1) if raw.startswith("UP/") else raw
    if "..." in rel or "<" in rel or ">" in rel:  # 跳过示意路径
        continue
    rel = re.sub(r":\d+$", "", rel)  # 去掉 SKILL.md:111 这类行号后缀再检查文件
    p = ROOT / rel
    if not p.exists():
        bad.append(rel)
print(f"paths: {len(paths)} missing: {len(bad)}")
for b in bad:
    print("MISSING", b)
```

期望输出：`missing: 0`。有缺失就是索引写错了路径，必须改到 0 才能交付。

---

## 19 · 文件地图（Part II 相关）

```
luzzy-ai-write/
├─ SKILL.md                      ← Part I（§0–§11）+ Part II（§12–§22）
├─ README.md                     ← 两层入口表 + 目录树
├─ notice-source.md              ← 13 个上游的来源、改动声明、许可、致谢
└─ references/
   ├─ 00-manifest.md             ← 第一批 4 源 56 文件的 SHA-256 清单
   ├─ 01-merge-record.md         ← 合并记录（关系判定 / 执行动作 / 审计 / 冒烟）
   ├─ 02-manifest-academic.md    ← 第二批 9 源 8667 文件的 SHA-256 清单
   ├─ 03-skill-inventory.md      ← 405 个 SKILL.md 全量清单（name + description + 路径）
   ├─ 04-adapters.md             ← 没有 SKILL.md / 需要外部环境的仓库怎么跑
   └─ upstream/
      ├─ humanizer/                     （Part I，15 文件）
      ├─ stop-slop/                     （Part I，7 文件）
      ├─ humanizer-zh/                  （Part I，9 文件）
      ├─ lieflat-less-ai-tone/          （Part I，25 文件）
      ├─ academic-research-skills/      （Part II，2881 文件）
      ├─ scientific-agent-skills/       （Part II，2781 文件）
      ├─ nature-skills/                 （Part II，897 文件）
      ├─ research-paper-writing-skills/ （Part II，43 文件）
      ├─ qinyan-academic-skills/        （Part II，1424 文件）
      ├─ cnki-skills/                   （Part II，17 文件）
      ├─ scholar-kit/                   （Part II，53 文件）
      ├─ paper-qa/                      （Part II，184 文件）
      └─ thesis-skills/                 （Part II，387 文件）
```

| 想找什么 | 先打开 |
|---|---|
| 某个技能到底支持什么、触发词是什么 | `references/03-skill-inventory.md`（按仓分组，qinyan 按 17 个中文分类） |
| 某个仓库有哪些文件 | `references/02-manifest-academic.md`（搜路径关键字） |
| 怎么装、怎么跑 | `references/04-adapters.md` + 本文件 §18 |
| 合并时做了什么、有没有删东西 | `references/01-merge-record.md` |
| 授权与商用 | `notice-source.md` + 本文件 §20 |
| 上游原始正文 | `references/upstream/<仓库名>/...`（只读） |

---

## 20 · 许可与商用

| 仓库 | 许可 | 商用 | 备注 |
|---|---|---|---|
| `academic-research-skills` | **CC BY-NC 4.0** | **禁止** | 非商业使用；商用需另行取得原作者授权 |
| `scientific-agent-skills` | MIT | 允许 | 保留版权声明与许可全文 |
| `nature-skills` | Apache-2.0 | 允许 | 保留 NOTICE；修改文件需注明 |
| `research-paper-writing-skills` | MIT | 允许 | 保留版权声明 |
| `qinyan-academic-skills` | MIT | 允许 | 仓库内 `docx`/`pdf`/`pptx`/`xlsx` 等目录带各自的第三方 LICENSE，以子目录为准 |
| `cnki-skills` | MIT（README 声明） | 允许（有风险） | **仓库没有 LICENSE 文件**，只有 README 的 MIT 声明；严格合规需向作者确认 |
| `scholar-kit` | MIT | 允许 | 保留版权声明 |
| `paper-qa` | Apache-2.0 | 允许 | 保留 NOTICE |
| `thesis-skills` | MIT | 允许 | 保留版权声明 |

**三条商用提醒：**

1. 只要用了 `academic-research-skills` 的任何内容（包括它的 5 个技能、模板、脚本），就受 CC BY-NC 4.0 约束：不能用于商业产品、付费服务、企业内训收费等场景。
2. `cnki-skills` 的 MIT 只是 README 里的一句话，没有 LICENSE 文件；对公使用前先核实。
3. 各技能目录内部的 `LICENSE` / `THIRD_PARTY_NOTICES` 优先于仓库根许可；`qinyan-academic-skills` 与 `paper-qa` 都有子目录级许可文件。本文件不构成法律意见。

Part I 的许可另见 §9 与 `notice-source.md`：`lieflat-less-ai-tone` 是 NOASSERTION，商用需单独授权。

---

## 21 · 维护与更新

### 21.1 三条不可违反的维护规则

1. **`references/upstream/` 只读。** 不修改、不删除、不「顺手优化」任何上游文件；连文件名也只允许 `AGENTS.md → AGENTS.upstream.md` 这一条约定（已在 02-manifest 注明）。
2. **改名/移动必须重算清单。** 任何归档文件变动后，重跑 §18.5 生成新的 `02-manifest-academic.md`，否则校验会失配。
3. **索引与归档同版本。** 改了 `references/03-skill-inventory.md` 或技能目录，必须同步改本文件的 §14 路径，并跑 §18.6。

### 21.2 更新单个上游仓库

1. 在临时目录 clone 新版本（`git clone --depth 1 https://gh-proxy.com/https://github.com/<owner>/<repo>`）；
2. 对比新旧 `SKILL.md` 清单与文件数，记录新增/删除/重命名的技能；
3. 用 robocopy /E /XD .git 覆盖到 `references/upstream/<repo>/`（先删旧目录，避免残留已删文件）；
4. 处理根目录 `AGENTS.md` 命名；
5. 重跑 §18.5 的脚本生成 `02-manifest-academic.md`；重跑 `03-skill-inventory.md` 的生成逻辑；
6. 更新本文件 §12 的 commit 表与 §14 受影响的行；跑 §18.6；更新 frontmatter 的 `upstream_commits`。

### 21.3 新增一个仓库

1. 按 §21.2 第 1–4 步归档到 `references/upstream/<repo>/`；
2. 在 `notice-source.md` 加来源、许可、改动声明；
3. 在 §12 表里加一行（定位 / SKILL.md 数 / 许可 / 场景）；
4. 在 §14 相应类型下加「备选」，不要动「首选」——除非它确实比现有首选更对口；
5. 重算 manifest 与 inventory；跑 §18.5 / §18.6。

### 21.4 版本与日期

| 项 | 值 |
|---|---|
| 本整合层版本 | 2.0.0（Part I 1.0.0 + Part II 首次合并） |
| 合并日期 | 2026-11-23 |
| 归档规模 | 8723 文件（第一批 56 + 第二批 8667） |
| 技能总数 | 405 个 SKILL.md（+2 个无 SKILL.md 的可执行仓库） |
| 上游快照 | 见 `02-manifest-academic.md` 顶部 commit 表 |

---

## 22 · NOT_RUN 与已知限制（学术侧）

Part II 的「已验」与「未验」分开写，不要混：

| 项 | 状态 | 说明 |
|---|---|---|
| 归档完整性 | **已验** | 8667 文件逐字节 SHA-256 与源仓库一致（`02-manifest-academic.md`，2026-11-23 计算） |
| 索引路径存在性 | **已验** | 本文件所有 `UP/...` 路径经脚本校验（§18.6），交付前 paths 163 / checked 156 / missing 0 |
| 清单完整性 | **已验** | `03-skill-inventory.md` 405 条路径全部存在、无重复（405 / 405 unique） |
| thesis-skills 冒烟 | **已验** | `run_check_once.py --project-root examples/minimal-latex-project --ruleset university-generic --skip-compile` 在临时副本上 exit 0，生成 12 份报告 |
| paper-qa 安装与运行 | **NOT_RUN** | 未执行 `pip install "paper-qa>=5"`；命令取自上游 README |
| cnki-skills | **NOT_RUN** | 需 Chrome + 知网账号手动登录，本机未实测；上游 2026-03 后未更新，选择器可能失效 |
| ARS 脚本层 | **NOT_RUN** | 数十个 Python 脚本的第三方依赖未逐个安装 |
| scientific / qinyan 技能依赖 | **NOT_RUN** | 177+187 个技能按需装包（scanpy、rdkit 等），未整库安装 |
| 宿主加载测试 | **NOT_RUN** | 未在 Claude Code / Codex / 其他宿主实际加载这 405 个技能 |
| 端到端真实论文 | **NOT_RUN** | 未用真实研究数据跑完主线 A/B/C；流程是「按 SKILL.md 的编排说明 + 已核对的路径」写的 |
| 技能输出质量 | **NOT_RUN** | §14 的「能力判断」基于各 `SKILL.md` 的 description 与正文结构，不是逐个实测生成质量 |
| 查重 / AIGC 检测 | **NOT_RUN（且无此能力）** | 9 源均无查重或检测器对接；不要向用户承诺 |
| 法律合规审查 | **NOT_RUN** | 许可信息取自仓库文件；ARS 的 NC 条款、cnki 的缺失 LICENSE、qinyan 的子目录许可需法务按实际用途判断 |
| Word 项目 / fix cycle | **NOT_RUN** | thesis-skills 只跑了 LaTeX 最小示例的 check 入口；`run_fix_cycle.py` 与 Word 输入未实测 |
| 中文期刊模板 | **NOT_RUN** | 各刊模板需用户自备；技能只提供通用结构与格式规则 |

**遇到未验项时的正确说法：**「这个技能按上游文档应该能做 X，但本机没有实跑过，命令取自它的 README/SKILL.md」——不要写成「已支持」或「已测试」。
