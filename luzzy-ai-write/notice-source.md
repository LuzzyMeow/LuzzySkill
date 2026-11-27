# 来源与许可声明（notice-source）

本技能 `luzzy-ai-write` 是**整合层**：新增的是编排、索引、流程与冲突裁决；13 个上游（Part I 4 个 + Part II 9 个）的正文一律**原样归档**，未作任何改写、缩写或删节。

## 一、上游来源

### Part I · 去 AI 味（4 源）

| 上游 | 地址 | 归档 commit | 许可 | 正文位置 |
|---|---|---|---|---|
| blader/humanizer v4.0.0 | https://github.com/blader/humanizer | a32f244 | MIT | `references/upstream/humanizer/`（15 文件） |
| hardikpandya/stop-slop | https://github.com/hardikpandya/stop-slop | 8da1f03 | MIT | `references/upstream/stop-slop/`（7 文件） |
| op7418/Humanizer-zh v2 | https://github.com/op7418/Humanizer-zh | f4518a8 | MIT | `references/upstream/humanizer-zh/`（9 文件） |
| larashero3-dotcom/lieflat-less-ai-tone v2 | https://github.com/larashero3-dotcom/lieflat-less-ai-tone | fe77df0 | NOASSERTION | `references/upstream/lieflat-less-ai-tone/`（25 文件） |

### Part II · 学术写作与科研工作流（9 源）

| 上游 | 地址 | 归档 commit | 许可 | 正文位置（文件数） |
|---|---|---|---|---|
| Imbad0202/academic-research-skills | https://github.com/Imbad0202/academic-research-skills | 93d472e5 | **CC BY-NC 4.0（禁止商用）** | `references/upstream/academic-research-skills/`（2881） |
| K-Dense-AI/scientific-agent-skills | https://github.com/K-Dense-AI/scientific-agent-skills | ec59a29a | MIT | `references/upstream/scientific-agent-skills/`（2781） |
| Yuan1z0825/nature-skills | https://github.com/Yuan1z0825/nature-skills | c6701dbe | Apache-2.0 | `references/upstream/nature-skills/`（897） |
| Master-cai/Research-Paper-Writing-Skills | https://github.com/Master-cai/Research-Paper-Writing-Skills | 77e7c2c1 | MIT | `references/upstream/research-paper-writing-skills/`（43） |
| LeonChaoX/qinyan-academic-skills | https://github.com/LeonChaoX/qinyan-academic-skills | df5a498a | MIT（子目录另有第三方许可） | `references/upstream/qinyan-academic-skills/`（1424） |
| cookjohn/cnki-skills | https://github.com/cookjohn/cnki-skills | 20d65f66 | MIT（仅 README 声明，无 LICENSE 文件） | `references/upstream/cnki-skills/`（17） |
| lottshin/scholar-kit | https://github.com/lottshin/scholar-kit | 8d866ed1 | MIT | `references/upstream/scholar-kit/`（53） |
| Future-House/paper-qa | https://github.com/Future-House/paper-qa | c692d0df | Apache-2.0 | `references/upstream/paper-qa/`（184） |
| quzhiii/thesis-skills | https://github.com/quzhiii/thesis-skills | e15ccc5b | MIT | `references/upstream/thesis-skills/`（387） |

两批合计 **8723** 个文件（56 + 8667）。第一批的逐文件 SHA-256 在 `references/00-manifest.md`，第二批在 `references/02-manifest-academic.md`。

## 二、我们对上游做了什么（改动声明）

### Part I

| 动作 | 对象 | 说明 |
|---|---|---|
| 复制（零改动） | 全部 56 个文件 | 逐字节一致，mismatch=0；只排除 `.git` 目录 |
| 改名 | `humanizer/AGENTS.md` → `humanizer/AGENTS.upstream.md` | 避免与本机/宿主的 AGENTS.md 语义冲突；**内容未改一字** |
| 删除 | 无 | 未发现字节完全相同的重复文件，因此没有删除任何文件 |
| 新增 | `SKILL.md`、`README.md`、`notice-source.md`、`references/00-manifest.md`、`references/01-merge-record.md` | 均为整合层新增，非上游内容 |

### Part II

| 动作 | 对象 | 说明 |
|---|---|---|
| 复制（零改动） | 全部 8667 个文件 | 逐字节一致（`02-manifest-academic.md`：checked 8667 / mismatch 0 / missing 0）；只排除 `.git` |
| 改名 | `scientific-agent-skills/AGENTS.md` → `scientific-agent-skills/AGENTS.upstream.md` | 按本库约定改名，内容未改；该仓库根目录原本还有一个字节完全相同的 `AGENTS.upstream.md`，第二份保留为 `AGENTS.upstream-2.md`（两份 sha256 均为 `0d29c5ce3d40…`） |
| 删除 | 无 | 同名文件不做合并、不做去重；9 个仓库各自独立保存 |
| 新增 | `references/02-manifest-academic.md`、`references/03-skill-inventory.md`、`references/04-adapters.md`，以及 `SKILL.md` 的 Part II（§12–§22） | 均为整合层新增，非上游内容 |

**没有做的事：** 没有改写任何上游正文；没有把 405 个 `SKILL.md` 合成一个；没有删掉上游的示例、数据、图片、脚本、许可证或测试；没有把多个仓库的同名技能合并成一个目录。

## 三、许可与使用限制

### Part I

- **blader/humanizer、hardikpandya/stop-slop、op7418/Humanizer-zh**：MIT，可商用、可再分发，需保留各自 `LICENSE` 与版权声明（已原样保留在归档内）。
- **larashero3-dotcom/lieflat-less-ai-tone**：仓库 license 为 **NOASSERTION**（GitHub 无法识别为 OSI 许可），其 README 指向付费页 lieflat.work，**商业用途需单独取得作者授权**。`LICENSE` 原文件已随归档保留。未取得授权前：本技能只在内部使用其脚本与判据，不对外分发其正文与脚本产物。
- **本整合层新增文字**（`SKILL.md`、`notice-source.md`、`references/01-merge-record.md`）：MIT。

### Part II

- **academic-research-skills**：**CC BY-NC 4.0**，仅限非商业使用；用于商业产品、付费服务、收费培训等场景必须另行取得原作者授权。该仓库另带 `LICENSE` 原文件，以它为准。
- **scientific-agent-skills、research-paper-writing-skills、scholar-kit、thesis-skills**：MIT，保留版权声明与许可全文。
- **nature-skills、paper-qa**：Apache-2.0，保留 `NOTICE`；修改过的文件需注明。
- **qinyan-academic-skills**：仓库根为 MIT；其 `docx` / `pdf` / `pptx` / `xlsx` 等目录带各自的第三方 `LICENSE`，以子目录为准。
- **cnki-skills**：仓库**没有 LICENSE 文件**，只有 README 中的 MIT 声明；严格合规使用前建议向作者确认。
- **本整合层新增文字**（Part II 的 `02-manifest-academic.md`、`03-skill-inventory.md`、`04-adapters.md` 与 `SKILL.md` §12–§22）：MIT。

## 四、引用与致谢

- Part I：humanizer 的模式清单源自 Wikipedia《Signs of AI writing》（WikiProject AI Cleanup 维护），humanizer 的 `Source` 节对此有说明；lieflat 的所有实测结论与 X 级清单源自其 `RESEARCH.md` 中记录的配对复测（含被推翻的旧预设）。转述这些结论时应同时引用原仓库，不要把研究结论记成是本技能的新发现。
- Part II：9 个仓库的作者与贡献者见各自仓库的 `README` / `AUTHORS` / `CITATION`；引用这些技能的方法或数据时，按各仓库给出的引用格式注明。`nature-skills` 与 `academic-research-skills` 的部分内容基于公开的期刊写作规范与社区实践，具体出处见其原文。

## 五、署名

- Part I 原作者：blader（humanizer）、Hardik Pandya（stop-slop）、op7418（Humanizer-zh）、larashero3-dotcom（lieflat-less-ai-tone）。
- Part II 原作者：Imbad0202、K-Dense-AI、Yuan1z0825、Master-cai、LeonChaoX、cookjohn、lottshin、Future-House、quzhiii 及各自仓库的贡献者。
- 整合与编排：luzzy-ai-write（2026-11-23），合并规则见 `references/01-merge-record.md`。
