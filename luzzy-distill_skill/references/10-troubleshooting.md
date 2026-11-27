# 10 · 排障手册

> 先看现象，再定位阶段，再做最小修复。不要用「重跑一遍」掩盖根因。

## 1 · 环境与依赖

### `python3` 不存在 / 命令找不到

- Windows 上可能是 `python` 而不是 `python3`。
- 先运行：

```bash
python --version
python3 --version
```

- 本技能脚本兼容 Python 3.10+；低于 3.10 会失败。

### `ModuleNotFoundError: yaml`

```bash
python -m pip install pyyaml
```

### book-to-skill 抽取器缺失

```bash
python vendor/book-to-skill/scripts/extract.py --check
```

按输出安装对应依赖：

| 格式 | 依赖 |
|---|---|
| PDF 快速 | `pdftotext`（poppler） |
| PDF 技术型 | `docling` |
| EPUB | `ebooklib` |
| DOCX | `python-docx` 或标准库回退 |
| HTML 正文 | `trafilatura`（较重）或 `bs4` 回退 |
| MOBI/AZW | Calibre `ebook-convert` |

### cangjie 脚本报 PyYAML/路径错误

```bash
python vendor/cangjie-skill/scripts/cangjie.py doctor
```

在 `vendor/cangjie-skill` 目录下运行，或使用绝对路径；脚本可能按相对路径找 `schemas/`、`templates/`。

### nuwa `quality_check.py` 报错

```bash
python vendor/nuwa-skill/scripts/quality_check.py <人物skill目录>
```

确认目录里有 `SKILL.md`；缺文件会直接失败。

---

## 2 · 文档抽取

### 扫描版 PDF 抽取为空

原因：PDF 是页面图片，没有文本层。

处理：

```bash
ocrmypdf input.pdf output.pdf
```

然后重新抽取。book-to-skill 不内置 OCR，这是刻意设计。

### 技术书代码/表格丢失

- 用了 `--mode text`。
- 改用 `--mode technical`（Docling）。
- 检查 `metadata.json` 的 `extraction_method` / `fallback_reason`。
- Docling 慢（约 1.5 秒/页），但保留表格/代码。

### 中文出现「判断⼒」等怪字

- PDF 字体子集没有正确 Unicode 映射，抽取成康熙部首。
- book-to-skill 会做 CJK radical folding；如果仍异常，检查是否用了旧版本。
- 必要时用其他抽取器交叉验证。

### 多来源合并后章节错乱

- `full_text.txt` 有来源分隔标记；先确认每个来源的边界。
- 用 `metadata.json` 的 `chapter_ranges`（如果存在）。
- 多来源的书，章节编号可能不连续；在 `SKILL.md` 里按来源分组。

### 抽取结果不是目标文档

- 检查 `metadata.json` 的 `filename` / `source_file`。
- 后台运行可能拿到另一个 run 的 workdir；等待本次运行的 `Workdir ->` 路径。

---

## 3 · 大书 / 长视频

### 上下文爆掉

- 不要一次 `Read(full_text.txt)`。
- 用 `wc -w`、`grep -n`、`sed -n`、带 offset/limit 的 Read。
- 按章节/分 P 切块；每块附 `BOOK_OVERVIEW.md` 作为全局锚点。

### 长视频没有字幕

- 先用转写工具（Whisper/faster-whisper 等）生成带时间戳文本。
- 没有转写能力就请用户提供文字稿。
- 不许凭记忆蒸馏视频内容。

### 成本过高

- 先做 Analyze Only，确认值得再做 Full Conversion。
- 用 REPL 式访问，不要反复整本读。
- 章节预算取下限；密度优先。

---

## 4 · 人物蒸馏

### 搜不到足够材料

- 可用来源 <10 条：提前告知质量受限。
- 模型减到 2–3 个，标注「基于有限信息」。
- 边界加大篇幅；跳过封存，写明「未做增量测试」。

### 各路材料矛盾

- 保留矛盾，写进「我没想清楚的事」。
- 不要替人物调和。
- 时间上的矛盾记演化轨迹；领域上的分开记；本质上的两头给证据。

### 人物 Skill 像通用助手

- 检查招式是否全是形容词；改成可观察动作。
- 检查模型是否去掉名字仍成立；重做排他性验证。
- 检查声音样本是否只有金句；换成有思考过程的段落。

### 验证时带 Skill 反而更差

- 封存件可能挑成了金句。
- Skill 可能盖住了模型原本记得的东西（运行纪律第 2/5 条）。
- 评分依据可能不独立（拿了 Skill 自己的内容当标准）。

### 触发太泛/太窄

- description 写「何时用 + 何时不用 + 语言信号」。
- 加 8–10 条 should_trigger 和 8–10 条近邻负例。
- 用独立代理测触发率；不要只靠自己感觉。

---

## 5 · 方法论蒸馏

### 产出太多 Skill

- 回阶段 1.6 晋级门。
- 未晋级降为 `router`，保留能力卡。
- 可发现入口软预算默认 8。

### 能力卡像书摘

- I 段必须用自己的话，5–15 行。
- 禁止照搬原文；读完应能理解方法在做什么。

### 触发不准

- A2 太宽：写具体情境 + 语言信号 + 相邻区分。
- 加诱饵和跨 Skill 混淆测试。
- 修改后重跑触发评测。

### 覆盖审计被质疑

- 回阶段 0，独立列原书关键任务清单。
- 不要用旧版 verified 反推任务。
- 重要但只出现一次的机制也要有候选和去向。

### 编译失败

- 先跑 `cangjie.py doctor`。
- 检查 `verified.yaml` 是否符合 schema。
- 检查 `destinations.json` 是否每个 active 能力恰好一个去向。
- 跑 `validate_skill_pack.py` 看具体路径/相对引用/frontmatter 错误。

### 安装后不触发

- 确认安装到了宿主扫描的目录。
- Claude Code 重启会话；Copilot `/skills reload`。
- 用 should_trigger prompt 实测。
- 检查 description 是否被截断/过长。

---

## 6 · 混合模式

### 两个子入口互相抢触发

- 给每个入口写近邻负例。
- 做跨 Skill 选择题测试。
- 明确路由优先级。

### 同一内容两份定义

- 建单一事实源（术语/案例/规则）。
- 其他层只引用，不重定义。
- 冲突无法解决时并列标注，不强行调和。

### 端到端任务失败，但单测都过

- 加端到端任务测试：从用户问题到最终交付。
- 检查路由是否选对子入口。
- 检查子入口之间是否有信息断裂。

---

## 7 · Windows 特有

### `ln -s` 变成复制或失败

- Windows 默认需要开发者模式/管理员权限。
- 可以用目录 junction：

```cmd
mklink /J "%USERPROFILE%\.claude\skills\<skill>" "%USERPROFILE%\.agents\skills\<skill>"
```

或 PowerShell：

```powershell
New-Item -ItemType Junction -Path "$HOME\.claude\skills\<skill>" -Target "$HOME\.agents\skills\<skill>"
```

- 无论用哪种，**读回**确认是链接还是复制，再报告。

### 路径含空格/中文

- 所有命令给路径加引号。
- 脚本内部尽量用绝对路径。
- 产物中不要写死本机路径。

### Git Bash 与 PowerShell 混用

- 本技能命令以 Git Bash 为主。
- PowerShell 中用 `python` 而不是 `python3`，路径用 `$HOME` 或 `$env:USERPROFILE`。

---

## 8 · 质量与交付

### 扫描器报提示注入

- 停止，人工审查文件/行。
- 不要静默改写。
- 解决或明确接受后才加载/发布。

### 验证结果缺失

- 没有跑就标 `NOT_RUN`。
- 没有独立代理就标「未独立验证」。
- 不要把「纸面演练」写成「实测通过」。

### 临时文件残留

- 只清理本次创建的目录。
- 删除前核对绝对路径。
- 被占用时在最终回复列出残留路径。

---

## 9 · 技能创建（Mode E）

### 技能写完了但从不触发

按顺序查：

1. `description` 是否只写了「做什么」，没写触发词与上下文 → 补触发词
2. `description` 是否在正文里找（放错位置）→ 所有「何时用」必须进 frontmatter
3. 宿主是否真的加载了（`skills list` / 重启 / `/skills reload`）
4. 是否 `name` 与目录名冲突或不合规范（kebab-case）

### 技能到处乱触发

- `description` 过宽 → 补「何时不用」与近邻技能的区分
- 缺少近邻负例 → 按 `06-quality-gates.md` §5.2 补
- 跑 `improve_description.py` 前先人工确认负例边界

### 加载了但 Agent 不照做

- 正文过长，硬规则被埋在中间 → 前置硬规则
- 只写了「要做什么」，没写「不许做什么」 → 补反制条款
- 缺少输出契约与判停点 → 补

### 评测跑不起来

```bash
python references/upstream/skill-creator/scripts/run_eval.py --help
```

- 需要子代理/后台能力的宿主不支持 → 降级为 `walkthrough`，标 `NOT_RUN`，不得宣称已验证
- 断言写得太主观 → 改成可判定的检查项
- baseline 与 with-skill 不同轮跑 → 环境漂移，结果不可比

### 「改了反而更差」

- 一次改太多处，无法归因 → 一次只改一处
- 没跑全量回归 → 修好 A 坏了 B
- 测试集太小 → 扩充到覆盖模糊与边界

## 10 · 技能提取（Mode F）

### 提取出来的东西像维基百科

- 没有先验快照 → 无法区分常识与增量
- 处理：重做先验，只保留「推翻 / 加深 / 新增」三类

### 验证永远通过

- 评分依据来自技能自身 → 换封存件或独立检索材料
- 封存件被写进了成品 → 重新封存新的材料

### 案例很多但读起来用不上

- 案例卡只有故事，没有「下次遇到同类情境第一步做什么」→ 补判断规则

### 「像本人但判断不像」

- 只提取了 `voice`，漏了 `moves` / `models` → 回第 3 节结构化提炼

## 11 · 多技能合并（Mode G）

### 合并后触发混乱

- 合并时丢了反向触发 → 从原件恢复反向触发条款
- 两个技能的安全边界不同却被合到一起 → 回退为 `COMPLEMENTARY` 或编排者

### 合并后行为退化

- 首次切换删了原件 → 从快照恢复
- 只校验了文件存在，没做行为验证 → 补 `Phase D`

### 方案批准后又要改

- 批准绑定精确方案；新增路径/删除/权限变化 → **重新批准**，不要拉伸旧授权

### 快照创建失败

- 选中的技能包里含符号链接 → 先清理或排除
- 目标路径不在预期根目录 → 停下核实，不要猜路径

### 「合并成功了但没人接受」

- `APPLIED AND VERIFIED` 只代表已验证，不代表用户接受
- 回滚材料要保留到用户显式接受

## 12 · 本工作区自身的维护

### `doctor.py` 报某个上游文件缺失

```bash
python scripts/doctor.py
```

按输出的相对路径检查；新增上游时先补 `REQUIRED` 列表，再跑一次。

### `vendor/cangjie-skill/` 少了一批 Markdown

这是**刻意去重**，不是丢失。见 `vendor/cangjie-skill/DEDUP.md`：

- `methodology/`、`extractors/`、`templates/` 的 canonical 在 `references/upstream/cangjie-skill/`
- `schemas/` 与 `scripts/` 是运行依赖，不能删

### 归档上游的 `AGENTS.md` 找不到

已改名为 `AGENTS.upstream.md`（内容一字未改），防止它作为 AGENTS 指令对本目录树生效。

### 想装 `vendor/graphify`

```bash
pip install ./vendor/graphify
graphify install --platform codex
```

`vendor/graphify` 里的多宿主重复文件是 `pyproject.toml` 的 package-data，不能去重。

---

## 13 · 快速诊断表

| 现象 | 最可能原因 | 第一步 |
|---|---|---|
| 抽取为空 | 扫描件/无文本层 | `ocrmypdf` |
| 代码表格丢失 | text 模式 | 改 technical |
| 上下文爆 | 整本读 | grep/sed/offset |
| 人物不像 | 招式/案例太泛 | 回提炼 |
| 人物带偏 | 封存件是金句 | 换决策型封存件 |
| 产出太多 Skill | 没做晋级门 | 回 1.6 |
| 能力卡像书摘 | I 段抄原文 | 重写 I |
| 触发不准 | A2 太宽/无负例 | 重写 description + 测试 |
| 编译失败 | schema/路径 | `doctor` + `validate_skill_pack` |
| 安装不触发 | 目录/刷新 | 检查路径 + 重启 |
| 混合互相抢 | 没写路由 | 加负例 + 端到端测试 |
| **技能从不触发** | description 只写做什么 | 补触发词与上下文 |
| **技能到处触发** | description 过宽 | 补「何时不用」+ 负例 |
| **写了技能但没证据** | 跳过基线 | 补失败基线，或标 `UNVERIFIED` |
| **提取物像维基** | 无先验快照 | 重做先验，只留增量 |
| **验证总通过** | 评分依据来自技能本身 | 换封存件/独立材料 |
| **合并后触发乱** | 丢了反向触发 | 恢复反触条款或回退 |
| **合并后行为退化** | 无快照/无行为验证 | 回滚 + 补 Phase D |
| **批准后又要改** | 授权被拉伸 | 重新走批准门 |
| **cangjie 少 Markdown** | 已去重（正常） | 看 `DEDUP.md` |
| **找不到上游 AGENTS.md** | 已改名 | 看 `AGENTS.upstream.md` |
