# 09 · 上游仓库名录

> 10 个只读快照，位于 `references/upstream/<repo>/`。**原文逐字保留**，不做改写、不精简。
> 版本/许可/SHA 的权威登记在根目录 `notice-source.md`。

## 1 已收录（10 个）

| 仓库 | 星 | 许可 | 文件 | 体积 | 主要用途 | 在哪读 |
|---|---:|---|---:|---:|---|---|
| `cuthbertLab/music21` | 2,625 | BSD-3-Clause | 223 | 24.2 MB | 计算音乐学：解析/分析/MIDI | `theory/music21.md` |
| `OpenMusicTheory/openmusictheory.github.io` | 398 | 未标（教材内容 CC BY-SA 4.0） | 145 | 1.5 MB | 乐理教材 129 篇 | `theory/open-music-theory.md` |
| `JefroB/Electronic-Music-Genre-Skills` | 1 | 未标 | 230 | 3.7 MB | 28 组电子乐流派 | `mixing/genre-catalog.md` |
| `arrrnmp/motion-design` | 1 | AGPL-3.0 | 94 | 11.4 MB | 视频/短片混音与母带规则 | `mixing/motion-design.md` |
| `rashee1997/music-generator` | 0 | AGPL-3.0 | 418 | 7.0 MB | 生成→混音→母带管线 | `mixing/music-generator.md` |
| `ibrokhimel/claude-music-skills` | 0 | 未标 | 59 | 1.8 MB | FL Studio 混音/编曲 7 个 skill | `mixing/claude-music-skills.md` |
| `vezril/claude-toolkit` | 1 | MIT | 9 | 0.2 MB | Cubase 13 + 游戏音频（仅音乐相关） | `mixing/cubase-13.md` |
| `popstas/reaper-daw-agent` | 0 | MIT | 39 | 0.3 MB | REAPER 人声+吉他实战 | `mixing/reaper-daw-agent.md` |
| `jamcgrath/music-theory-skill` | 3 | MIT | 31 | 0.4 MB | 和弦/声部生成（`mc.py`） | `theory/music-theory-skill.md` |
| `BugCreator404/music-mentor` | 1 | 未标 | 10 | 0.1 MB | 教学/练习/TAB | `theory/music-mentor.md` |

星数为 2026-11-16 实测（`api.github.com/repos/...`）。**8/10 个 star ≤ 3**：这些是个人工作流，不是权威教材，引用时按「某人的做法」而不是「行业标准」。

## 2 未收录（按需求排除）

以下 3 个属于 DAW/MCP 控制面，**按要求不导入**（连同 `mcp/`、`references/daw-mcp/` 与相关文本一起排除）：

| 仓库 | 原用途 | 为什么排除 |
|---|---|---|
| `NeanderthalMan/studio-one-mcp` | Studio One 的 stdio MCP | 用户明确不导入 Studio One MCP |
| `b4blue/fender-studio-mcp` | Fender Studio Pro 的 fork | 同上 |
| `CSources/Studio-Pro-Scripting-API-Reference` | Studio Pro 脚本 API 文档 | 属 DAW 控制面文本 |

后果：本技能**没有 DAW 控制能力**。混音建议只能给参数与判断；离线 CLI 只处理独立文件。
需要 DAW 自动化请另建技能，不要把本技能的混音知识当成「已经能改工程」。

## 3 已去重的整合层文件

4 篇整合文档与上游原文逐字节相同，已改为指针（正文只保留一份）：

| 指针 | 正文 |
|---|---|
| `mixing/motion-design-mixing.md` | `upstream/motion-design/references/mixing-and-mastering.md` |
| `mixing/music-generator-agents.md` | `upstream/music-generator/AGENTS.upstream.md` |
| `mixing/claude-music-mix-master.md` | `upstream/claude-music-skills/skills/music-mix-master/SKILL.md` |
| `mixing/cubase-13-mixing.md` | `upstream/claude-toolkit/skills/cubase-13/references/mixing-and-mastering.md` |

## 4 命名改动

`upstream/music-generator/AGENTS.md` → `AGENTS.upstream.md`。

原因：`AGENTS.md` 会被 Agent 宿主当作**指令作用域**自动加载，上游的「音乐生成工作规则」会影响本技能的运行行为。
改名后不再被自动注入，但仍可正常阅读；该仓库内 3 处链接已同步修正，其余文本（含目录树注释）保持原文。

## 5 已知未完整收录

| 内容 | 原因 |
|---|---|
| 上游示例/测试/CI/网站/图片 | 体积大、非知识主体（保留在各自仓库的 `assets/`、`tests/` 里视原状） |
| music21 语料音频 | 体积/版权 |
| Open Music Theory 图片/PDF | 体积（正文 md 完整） |
| iZotope 官方 PDF 手册 | help.izotope.com 403；`catalog.md` 保留官方入口 |

## 6 许可速查

| 类型 | 仓库 | 注意 |
|---|---|---|
| AGPL-3.0 | motion-design、music-generator | 分发（尤其作为网络服务）需提供源码 |
| CC BY-SA 4.0 | OpenMusicTheory 内容 | 署名 + 相同方式共享 |
| BSD-3-Clause | music21 | 保留版权声明 |
| MIT | claude-toolkit、reaper-daw-agent、music-theory-skill | 保留 LICENSE |
| 未标许可 | claude-music-skills、genre-skills、music-mentor、OMT 仓库本身 | 商用以外的再分发前需确认作者授权 |
