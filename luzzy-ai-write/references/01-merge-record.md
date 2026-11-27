# 合并记录（01-merge-record）

记录两次合并的判断依据、执行动作与验证结果，便于日后复核或重做：第一批（Part I 四源，§一–§五）与第二批（Part II 学术九源，§六）。执行依据是同一 skills 目录下的 `luzzy-distill_skill` 元技能（v2.1.0）Mode G 与其中的合并 playbook（skill-merge-playbook，该技能 references 目录 13 号文件）§6.2。

## 一、关系判定

**Mode G · COMPLEMENTARY（互补合并，不是替代）。** 四个上游覆盖的是一个二维网格：语言（英/中）× 工作流（直接改写 / 检测驱动）。任一两两组合都不重叠，因此不存在「谁替代谁」的问题，四源全部保留为独立可读原文档，整合层只做路由与裁决。

| | 直接改写 | 检测 / 报告驱动 |
|---|---|---|
| 英文 | blader/humanizer（+ stop-slop 作激进收尾） | 无（用 humanizer 的残留 tells 清单充当报告骨架） |
| 中文 | op7418/Humanizer-zh | larashero3-dotcom/lieflat-less-ai-tone |

因此**没有设定 canonical 源**：四源都是权威原文，整合层不取代它们，只在它们之上加一层「什么时候用哪个」。

## 二、执行动作

1. 克隆四源到本机临时工作目录（不放入技能目录），记录 commit：a32f244 / 8da1f03 / f4518a8 / fe77df0。
2. 复制为 `references/upstream/<repo>/`，排除 `.git`；`humanizer/AGENTS.md` 改名 `AGENTS.upstream.md`。
3. 逐文件 SHA-256 + 字节数比对：**56 文件，mismatch=0**；生成 `references/00-manifest.md`（每行 `<sha256>  <bytes>  <路径>`，路径相对技能根目录）。
4. 去重检查：四源之间无字节完全相同的文件，未删除任何文件。
5. 写整合层：`SKILL.md`（路由 / 两轨道流程 / 规则索引 / 冲突裁决 / 命令 / 文件地图 / 许可 / 维护 / 未验证）、`notice-source.md`、本文件。
6. 清理：删除冒烟产生的 `scripts/__pycache__/`，重新校验归档与 manifest 一致；删除临时目录。

## 三、整合层新增了什么（可审计）

| 内容 | 位置 | 是否来自上游 |
|---|---|---|
| 四源分工表、轨道路由、A/B 两套流程 | SKILL.md §1–§4 | 由四源内容归纳，**文字为新增** |
| 26 / 31 / 13 条规则索引表（编号、标题、组、强度、原文行号） | SKILL.md §5.1 §5.2 §5.4 | 标题与编号来自上游，**索引为新增** |
| stop-slop Core Rules / Quick Checks / 打分表 | SKILL.md §5.3 | **原文照录**（仅调标题层级与参考路径） |
| lieflat X 级永不改清单 | SKILL.md §5.4 | **原文照录** |
| 冲突裁决表（10 项） | SKILL.md §6 | **新增**（这是本次合并最需要人来定的部分） |
| 命令与踩坑记录（UTF-8 环境变量、cp936 重定向、<500 字符门槛） | SKILL.md §4 B1 / §7 | **新增**（冒烟实测所得） |

被照录的段落均标注了出处文件与行号，原段落同时保留在归档中，可逐字对照。

## 四、冒烟验证（本次实际执行）

| 检查 | 命令 | 结果 |
|---|---|---|
| 归档一致性 | 逐文件 SHA-256 对比 | 56/56 一致（mismatch=0） |
| 检测脚本 | `detect.py <样本> --json` | 通过，输出 JSON |
| 语义层候选 | `detect.py <样本> --candidates` | 通过 |
| 对比报告 | `report.py --before --after` | 通过，生成 6444B Markdown |
| GBK 编码坑 | 未设 UTF-8 变量直接跑 | 复现 `UnicodeEncodeError: '\u2212'`；重定向文件按 cp936 写出后 `report.py` 报 `UnicodeDecodeError: 0xca` |
| 短文本门槛 | 499 字符样本 | exit=1，提示「汉字过少」 |
| 归档校验片段（文档内那段） | 按 SKILL.md §7 片段在技能根目录执行 | 输出 `checked: 56 mismatch: 0` |
| 宿主可移植性 | `luzzy-distill_skill` 的 `scripts/check_portability.py <技能目录>` | 首次 6 error / 2 warning（清单文件命名、Windows 绝对路径 3 处、断链 2 处、缺 README、缺前置条件节），逐项修复后 **0 error / 0 warning（static checks passed）** |
| 归档内辅助脚本 | 逐个 `--help` / 无参运行 | `validate-package.py` → `Humanizer package v4.0.0 is valid`；`check_structure.py <源> <改>` → JSON `passed: true`；三个语料级脚本需目录参数（已在 SKILL.md §7 按实测用法改写） |

样本路径：临时目录 `smoke/before.md`、`smoke/after.md`（随临时目录清理删除，可用任意中文文本重跑）。

## 五、未做（NOT_RUN）

- 未用真实长篇稿件评测改写效果，未做 A/B 盲测；
- 未验证任何 AI 检测器的通过率；
- 未在非 Windows 宿主运行脚本；未在 Claude Code / Copilot / Codex 等宿主实测加载；
- 未取得 lieflat 的商业授权；
- 未逐行人工校对归档内容（只做字节级一致性校验）。


---

## 六、第二批合并（Part II · 学术九源）

### 6.1 关系判定

**Mode G · EXTENSION（扩展合并，不是替代）。** 九源不是同一件事的九个版本，而是「一个学术生产流程的不同环节 + 不同学科的工具箱」：

- 与 Part I 的关系：正交。Part I 管「文本像不像人写的」，Part II 管「学术产出合不合规、全不全」；两部分共享同一份 `references/upstream/`，但互不改造。
- 九源内部：大量重叠（qinyan 与 scientific 有 123 组同名技能；nature 与 qinyan-nature 是同一方法的中英两版；ARS 的流水线与 nature 的单任务路由覆盖同一批写作动作）。**不做去重合并**（会违反「不可精简」），而是在 `SKILL.md` §14 用「首选 / 备选」索引 + §17 冲突裁决表来治理重叠。
- 因此**不设 canonical 源**：九个仓库各自完整保留，索引只回答「这一刻该打开哪一个」。

### 6.2 执行动作

1. 克隆九源到临时目录 `<临时目录>/paper-skill-merge/repos`（`git clone --depth 1 https://gh-proxy.com/https://github.com/<owner>/<repo>`；直连 github.com 失败，代理可用）。
2. 记录 commit：academic-research-skills 93d472e5、scientific-agent-skills ec59a29a、nature-skills c6701dbe、research-paper-writing-skills 77e7c2c1、qinyan-academic-skills df5a498a、cnki-skills 20d65f66、scholar-kit 8d866ed1、paper-qa c692d0df、thesis-skills e15ccc5b。
3. 用 `robocopy /E /XD .git` 复制到 `references/upstream/<repo>/`；`scientific-agent-skills/AGENTS.md` 改名 `AGENTS.upstream.md`，原 `AGENTS.upstream.md` 保留为 `AGENTS.upstream-2.md`（两者字节相同）。
4. 逐文件 SHA-256 + 字节数：**8667 文件，mismatch=0，missing=0**；生成 `references/02-manifest-academic.md`（路径相对技能根目录）。
5. 提取 405 个 `SKILL.md` 的 frontmatter（name + description + 路径），生成 `references/03-skill-inventory.md`（1309 行）；附录 A 列 123 组 qinyan↔scientific 同名技能，附录 B 说明 paper-qa / thesis-skills 无 SKILL.md。
6. 写 `references/04-adapters.md`：paper-qa 安装与 CLI、thesis-skills 46 模块与规则包、cnki-skills 的 MCP 前提与 10 技能顺序、ARS 脚本层、nature router、scientific/qinyan 依赖策略、环境落位建议。
7. 写 `SKILL.md` Part II（§12–§22）：九源总览、学术侧路由、写作类型分类索引（15 类 + 阶段/语言/学科三张副表）、三条端到端主线、中文合规与格式、重叠与冲突裁决、常用命令与两个自检脚本、文件地图、许可、维护、NOT_RUN。
8. 更新 frontmatter（version 2.0.0、description、upstream_commits、archive）与「两大部分怎么选」导览；重写 `README.md`、`notice-source.md`；在 `00-manifest.md` 顶部加第二批清单的指向。

### 6.3 整合层新增了什么（可审计）

| 内容 | 位置 | 是否来自上游 |
|---|---|---|
| 九源总览表、学术侧路由树 | SKILL.md §12–§13 | 由九源内容归纳，**文字为新增** |
| 写作类型分类索引（15 类产出物 + 阶段/语言/学科副表） | SKILL.md §14 | **新增**（按 405 个 SKILL.md 的 description 与正文目录逐条核对后编写） |
| 三条端到端主线（英文期刊 / 中文学位论文 / 系统综述） | SKILL.md §15 | **新增**（把散落在各 SKILL.md 的步骤串成流程） |
| 中文合规（GB/T 7714 三源、学位论文规则包、诚信边界） | SKILL.md §16 | **新增**（其中格式能力来自各技能原文） |
| 重叠与冲突裁决（12 项） | SKILL.md §17 | **新增**（本次合并最需要人来定的部分） |
| 常用命令与两个自检脚本 | SKILL.md §18 | 命令取自上游 README/SKILL.md；校验脚本**新增** |
| 文件地图、许可、维护、NOT_RUN | SKILL.md §19–§22 | **新增** |

上游正文没有被改写的段落；Part II 的每一句「能力描述」都能回到 `03-skill-inventory.md` 的原始 description 或对应 `SKILL.md` 正文核对。

### 6.4 验证（本次实际执行）

| 检查 | 命令 | 结果 |
|---|---|---|
| 归档一致性 | `verify_archive.py`（逐文件 SHA-256，对应 SKILL.md §18.5） | **checked: 8667 mismatch: 0 missing: 0** |
| 索引路径存在性 | `verify_index.py`（抽 SKILL.md 里全部 `UP/` 与 `references/upstream/` 路径，对应 §18.6） | **paths: 163 checked: 156 missing: 0**（7 条是含 `...` / `<name>` 的示意路径，脚本跳过） |
| thesis-skills 冒烟 | 复制归档到临时副本后：`python run_check_once.py --project-root examples/minimal-latex-project --ruleset university-generic --skip-compile` | **exit 0**；生成 12 份报告（run-summary.json、readiness-report.json、5 个 check 报告、citation-integrity 等） |
| 文件数一致性 | 各仓文件数与 `02-manifest-academic.md` 顶部表比对 | 9/9 一致（2881 / 2781 / 897 / 43 / 1424 / 17 / 53 / 184 / 387） |
| 源/归档逐仓比对 | 临时 clone 的源目录 vs `references/upstream/`（排除 .git）的文件数与总字节 | **9/9 完全一致**（如 scientific 2781 / 278.13 MB、nature 897 / 43.94 MB、qinyan 1424 / 17.17 MB） |
| Part I 复核 | 按 `00-manifest.md` 对 56 个文件重算 SHA-256 与字节 | **checked: 56 mismatch: 0 missing: 0** |
| 清单完整性 | 解析 `03-skill-inventory.md` 全部条目，逐个检查 `SKILL.md` 是否存在、是否重复 | **405 条 / 405 唯一 / missing 0 / duplicates 0**（5+177+24+1+187+10+1） |
| 同名技能统计 | 对比 scientific 177 与 qinyan 187 的技能名集合，并与附录 A 文本比对 | **交集 123 组，附录 A 列 123 组，完全一致** |
| SKILL.md 结构 | 标题层级与 § 编号检查 | Part I §0–§11 未动；Part II §12–§22 连续；`## Part II` 分隔在 §12 之前 |

### 6.5 未做（NOT_RUN）

- paper-qa 未安装、未跑（需要 Python 3.11+ 与 LLM key）；
- cnki-skills 未实测（需要 Chrome + 知网账号手动登录）；
- ARS 的数十个 Python 脚本未装依赖、未逐个运行；
- scientific-agent-skills / qinyan-academic-skills 的 364 个技能未逐个安装依赖；
- 未在 Claude Code / Codex 等宿主加载这 405 个技能；
- 未用真实研究数据跑完主线 A/B/C；
- 未做查重或 AIGC 检测（九源均无此能力）；
- 未做法律合规审查（ARS 的 CC BY-NC、cnki 的缺失 LICENSE、qinyan 的子目录许可需按实际用途判断）；
- thesis-skills 只跑了最小 LaTeX 示例的 check 入口，未跑 `run_fix_cycle.py`、未跑 Word 输入；
- `check_portability.py` 已对整库跑过：**0 error / 123 warning**（warning 全部是 `03-skill-inventory.md` 的 description 长行，属清单体例，不影响加载）。
