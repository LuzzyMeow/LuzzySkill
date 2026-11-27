# 上游来源与更新索引

这个文件回答一个问题：**以后说“更新某个技能的上游”时，应该去哪里更新、以什么版本为基线。**

## 仓库策略

- 本合集的公开仓库只保存普通文件和快照，不使用 Git submodule，也不上传任何内层 `.git` 目录。
- 本地仍保留部分内层 `.git`，用于追踪差异；它们不属于公开仓库内容。
- 每个技能自己的 `notice-source.md`、`ACKNOWLEDGEMENTS.md`、`README.md` 是详细许可与改动记录。
- 更新时先读对应技能的来源文件，再拉取上游；不要直接把整个上游目录覆盖到技能上。
- 更新完成后至少记录：上游 URL、版本或 commit、抓取日期、许可、本地改动、验证结果。

## 快速索引

| Skill | 上游更新入口 | 主要上游 |
| --- | --- | --- |
| `luzzy-vrchat` | [`ACKNOWLEDGEMENTS.md`](luzzy-vrchat/ACKNOWLEDGEMENTS.md) | `URaux/vrchat-avatar-modding-skill`、`felixchaos/vrchat-avatar-modding-skill` |
| `luzzy-unity-mcp` | [`notice-source.md`](luzzy-unity-mcp/notice-source.md) | `CoplayDev/unity-mcp` |
| `luzzy-craft` | [`UPSTREAM-README.md`](luzzy-craft/UPSTREAM-README.md)、[`vendor/upstream/`](luzzy-craft/vendor/upstream/) | ArtCraft 团队七个源代码仓库 |
| `luzzy-audio_tool` | [`notice-source.md`](luzzy-audio_tool/notice-source.md)、[`references/09-upstream.md`](luzzy-audio_tool/references/09-upstream.md) | Smule Renaissance 与 10 个音频/乐理知识仓库 |
| `luzzy-comfyui-amd-moss` | [`notice-source.md`](luzzy-comfyui-amd-moss/notice-source.md) | ComfyUI、MOSS-Image、ComfyUI-Manager、自定义节点 |
| `luzzy-ai-write` | [`notice-source.md`](luzzy-ai-write/notice-source.md) | 13 个去 AI 味与学术写作上游 |
| `luzzy-anysearch` | [`README.md`](luzzy-anysearch/README.md)、[`vendor/README.md`](luzzy-anysearch/vendor/README.md) | `anysearch-ai/anysearch-skill`、Tabbit 随应用技能 |
| `luzzy-distill_skill` | [`notice-source.md`](luzzy-distill_skill/notice-source.md) | 7 个技能蒸馏/创建/合并上游 |
| `luzzy-sakura-frp` | [`notice-source.md`](luzzy-sakura-frp/notice-source.md) | SakuraFrp 官方文档/OpenAPI、Magpie |
| `luzzy-uu-remote` | [`notice-source.md`](luzzy-uu-remote/notice-source.md) | 网易 UU远程官方 CLI/终端帮助页 |
| `luzzy-windows-mcp` | [`notice-source.md`](luzzy-windows-mcp/notice-source.md) | `CursorTouch/Windows-MCP` |
| `luzzy-suan_gua` | [`notice-source.md`](luzzy-suan_gua/notice-source.md) | 中文维基文库与公有领域底本 |

---

## luzzy-craft

本地顶层 `luzzy-craft/.git` 没有公开 remote。七个上游源码仓库位于 `luzzy-craft/vendor/upstream/`，公开仓库只收录工作树文件，不收录它们的内层 `.git`。

| 工具 | 上游仓库 | 本地快照 commit |
| --- | --- | --- |
| PhotoCraft | <https://github.com/storytold/photocraft> | `089ce879e03752530150e3281f027f49189538f7` |
| PdfCraft | <https://github.com/storytold/pdfcraft> | `6e910675c68dd5092e889065cfe8d0274c1b2742` |
| FilmCraft | <https://github.com/storytold/filmcraft> | `ba6fe10529c7bf5d2a9283f9de2e35c0ccff926c` |
| SoundCraft | <https://github.com/storytold/soundcraft> | `40dfd311d26ac7217bff417719d768dab555408e` |
| WordCraft | <https://github.com/storytold/wordcraft> | `805fb543fab5b3f4e364c22dee7859057816244f` |
| GridCraft | <https://github.com/storytold/gridcraft> | `1b92ec071e407895f4245b238bf4063ef1efdb68` |
| DeckCraft | <https://github.com/storytold/deckcraft> | `9db2fa0ca994ad8ae8d9cc5032d860ae985477d5` |

当前便携版版本记录在 [`luzzy-craft/SKILL.md`](luzzy-craft/SKILL.md) 的 frontmatter：PhotoCraft 0.23.1、PdfCraft 0.21.1、FilmCraft 0.20.1、SoundCraft 0.20.1、WordCraft 0.18.1、GridCraft 0.19.1、DeckCraft 0.18.1。

## luzzy-vrchat

独立在线仓库 `LuzzyMeow/luzzy-vrchat` 已合并进本合集，不再作为单独仓库维护。本合集中的技能目录继续保留完整内容。

| 上游 | 仓库 | 在技能中的位置 |
| --- | --- | --- |
| URaux | <https://github.com/URaux/vrchat-avatar-modding-skill> | `references/00-基底/` 原文与框架 |
| Felix | <https://github.com/felixchaos/vrchat-avatar-modding-skill> | 工作资产、编辑器自动化、参数/烘焙/上传等整合改写 |

详细来源、教程与许可证见 [`luzzy-vrchat/ACKNOWLEDGEMENTS.md`](luzzy-vrchat/ACKNOWLEDGEMENTS.md)。

## luzzy-ai-write

所有上游按原样归档在 `luzzy-ai-write/references/upstream/`。完整 SHA-256 清单在 `references/00-manifest.md` 与 `references/02-manifest-academic.md`。

| 上游 | 仓库 | 快照 commit | 本地目录 |
| --- | --- | --- | --- |
| blader/humanizer | <https://github.com/blader/humanizer> | `a32f244` | `humanizer/` |
| hardikpandya/stop-slop | <https://github.com/hardikpandya/stop-slop> | `8da1f03` | `stop-slop/` |
| op7418/Humanizer-zh | <https://github.com/op7418/Humanizer-zh> | `f4518a8` | `humanizer-zh/` |
| larashero3-dotcom/lieflat-less-ai-tone | <https://github.com/larashero3-dotcom/lieflat-less-ai-tone> | `fe77df0` | `lieflat-less-ai-tone/` |
| Imbad0202/academic-research-skills | <https://github.com/Imbad0202/academic-research-skills> | `93d472e5` | `academic-research-skills/` |
| K-Dense-AI/scientific-agent-skills | <https://github.com/K-Dense-AI/scientific-agent-skills> | `ec59a29a` | `scientific-agent-skills/` |
| Yuan1z0825/nature-skills | <https://github.com/Yuan1z0825/nature-skills> | `c6701dbe` | `nature-skills/` |
| Master-cai/Research-Paper-Writing-Skills | <https://github.com/Master-cai/Research-Paper-Writing-Skills> | `77e7c2c1` | `research-paper-writing-skills/` |
| LeonChaoX/qinyan-academic-skills | <https://github.com/LeonChaoX/qinyan-academic-skills> | `df5a498a` | `qinyan-academic-skills/` |
| cookjohn/cnki-skills | <https://github.com/cookjohn/cnki-skills> | `20d65f66` | `cnki-skills/` |
| lottshin/scholar-kit | <https://github.com/lottshin/scholar-kit> | `8d866ed1` | `scholar-kit/` |
| Future-House/paper-qa | <https://github.com/Future-House/paper-qa> | `c692d0df` | `paper-qa/` |
| quzhiii/thesis-skills | <https://github.com/quzhiii/thesis-skills> | `e15ccc5b` | `thesis-skills/` |

许可并不统一：其中 `academic-research-skills` 为 CC BY-NC 4.0，`lieflat-less-ai-tone` 为 NOASSERTION，其余以技能内 `notice-source.md` 为准。

> `qinyan-academic-skills` 的 `timesfm-forecasting` 示例目录原有 4 个 Git LFS 指针，但上游对象已失效。公开版本从 [`synthetic-sciences/openscience`](https://github.com/synthetic-sciences/openscience) 的同一技能镜像恢复，4 个文件的 SHA-256 与上游指针完全一致。

## luzzy-distill_skill

| 上游 | 仓库 | 快照 commit | 本地位置 |
| --- | --- | --- | --- |
| book-to-skill | <https://github.com/virgiliojr94/book-to-skill> | `e7bb659d3261491c8b28793dcb9102fa64a46c22` | `references/upstream/book-to-skill/` |
| nuwa-skill | <https://github.com/alchaincyf/nuwa-skill> | `73b6f2d048c4b06aafd45fc16026c01b7277fd78` | `references/upstream/nuwa-skill/` |
| cangjie-skill | <https://github.com/kangarooking/cangjie-skill> | `a28de55ba881b9928956a55048f743f7a9e3b23e` | `references/upstream/cangjie-skill/` |
| Graphify | <https://github.com/Graphify-Labs/graphify> | `d4a5b323ef8501518b82c58a05fe21b35ce24992` | `vendor/graphify/` |
| superpowers | <https://github.com/obra/superpowers> | `22f0b463e7a5e579904dd6211a520321035526f7` | `references/upstream/superpowers/` |
| hermes-field-kit | <https://github.com/asimons81/hermes-field-kit> | `367f8a35ff4703cec722b0678ad853814032ba7f` | `references/upstream/hermes-field-kit/` |
| skill-creator | 本地随附件，无公开 Git 快照 | `not a git snapshot` | `references/upstream/skill-creator/` |

完整许可与去重说明见 [`luzzy-distill_skill/notice-source.md`](luzzy-distill_skill/notice-source.md)。

## luzzy-audio_tool

主修复模型与代码：

| 上游 | 地址 | 本地位置 |
| --- | --- | --- |
| smulelabs/smule-renaissance | <https://github.com/smulelabs/smule-renaissance> | `vendor/smule-renaissance/` |
| Smule Renaissance Small 权重 | <https://huggingface.co/smulelabs/Smule-Renaissance-Small> | `vendor/smule-renaissance/weights/` |

知识与分轨参考还包括 10 个只读仓库快照，完整名录见 [`references/09-upstream.md`](luzzy-audio_tool/references/09-upstream.md)：`music21`、`openmusictheory.github.io`、`Electronic-Music-Genre-Skills`、`motion-design`、`music-generator`、`claude-music-skills`、`claude-toolkit`、`reaper-daw-agent`、`music-theory-skill`、`music-mentor`。

分轨权重与插件文档的来源、许可和校验值见 [`notice-source.md`](luzzy-audio_tool/notice-source.md)。

## luzzy-comfyui-amd-moss

主要上游：

| 上游 | 地址 | 用途 |
| --- | --- | --- |
| ComfyUI | <https://github.com/comfyanonymous/ComfyUI> | 核心程序与节点 |
| MOSS-Image | <https://github.com/OpenMOSS/MOSS-Image> | 模型与原生 ComfyUI 支持 |
| Comfy-Org/MOSS-Image | <https://huggingface.co/Comfy-Org/MOSS-Image> | 权重与模型卡 |
| ComfyUI-Manager | <https://github.com/Comfy-Org/ComfyUI-Manager> | 自定义节点管理 |
| KJNodes | <https://github.com/kijai/ComfyUI-KJNodes> | 本地工作流节点 |
| rgthree-comfy | <https://github.com/rgthree/rgthree-comfy> | 本地工作流节点 |
| ComfyRoll Custom Nodes | <https://github.com/Suzie1/ComfyUI_Comfyroll_CustomNodes> | 本地工作流节点 |
| LC123 Nodes | <https://github.com/lonecatone23/ComfyUI_LC123_nodes> | 本地工作流节点 |

完整版本、许可、AMD 文档与可选节点矩阵见 [`luzzy-comfyui-amd-moss/notice-source.md`](luzzy-comfyui-amd-moss/notice-source.md)。

## luzzy-anysearch

| 上游 | 地址 | 说明 |
| --- | --- | --- |
| AnySearch Skill | <https://github.com/anysearch-ai/anysearch-skill> | AnySearch CLI、MCP 与参考文档 |
| Tabbit 应用技能 | Tabbit 安装目录随附 | 已原样归档到 `vendor/tabbit/` |
| B站视频工具 | 本技能内自建 | `scripts/bili.mjs`、`scripts/get-cookie.mjs` 等 |

更新 AnySearch 时以官方 release/tag 为准，当前技能版本为 3.1.1。Tabbit 需要随官方应用更新后重新取用。

## luzzy-unity-mcp

主上游：<https://github.com/CoplayDev/unity-mcp>

本地 vendor 是 `10.3.1-beta.7` 内容基线的普通文件快照，无内层 `.git`；记录中的短 commit 为 `41f6671`。上游 stable/beta 的核对方式与完整版本表见 [`luzzy-unity-mcp/notice-source.md`](luzzy-unity-mcp/notice-source.md)。

## luzzy-windows-mcp

主上游：<https://github.com/CursorTouch/Windows-MCP>

文档基线为 Windows-MCP 0.8.5，官方最新核对到 0.9.0。版本、工具数量和本机验证边界见 [`luzzy-windows-mcp/notice-source.md`](luzzy-windows-mcp/notice-source.md)。

## luzzy-sakura-frp

| 上游 | 地址 | 说明 |
| --- | --- | --- |
| SakuraFrp 文档 | <https://doc.natfrp.com/> | frpc、启动器、隧道与访问认证 |
| SakuraFrp OpenAPI | <https://api.natfrp.com/docs/openapi.yaml> | OpenAPI 3.0.3 / API 4.1.0 |
| Magpie | <https://github.com/yetone/magpie> | 本地 LLM 网关与公网 API 示例 |
| Magpie 文档 | <https://usemagpie.ai/docs/integrate> | 集成说明 |

许可、快照日期与本地改动见 [`luzzy-sakura-frp/notice-source.md`](luzzy-sakura-frp/notice-source.md)。公开仓库不包含两份带实际 gateway 值的本地示例文档。

## luzzy-uu-remote

| 上游 | 地址 |
| --- | --- |
| UU远程 CLI 帮助 | <https://uuyc.163.com/help/cli.html> |
| UU远程终端帮助 | <https://uuyc.163.com/help/20260509/40220_1299599.html> |
| UU远程终端博客 | <https://uuyc.163.com/blog/20260519-zd.html> |
| UU远程 CLI 旧版博客 | <https://uuyc.163.com/blog/20260625-cli.html> |

官方资料版权归网易所有，技能只作离线引用。版本与实测记录见 [`luzzy-uu-remote/notice-source.md`](luzzy-uu-remote/notice-source.md)。

## luzzy-suan_gua

| 上游 | 地址 | 说明 |
| --- | --- | --- |
| 中文维基文库 | <https://zh.wikisource.org> | 周易、梅花易数、六爻等原文底本 |
| 文渊阁四库全书本 | 公有领域影印 | 筮仪、考变占等补充底本 |

逐项来源、校订范围和 CC BY-SA 4.0 义务见 [`luzzy-suan_gua/notice-source.md`](luzzy-suan_gua/notice-source.md)。

---

## 更新执行顺序

1. 在快速索引中定位技能，打开对应来源文件。
2. 核对上游 URL、当前版本/commit、许可和本地改动。
3. 拉取上游到临时目录，不做原地覆盖。
4. 比较差异，只合并与该技能目标一致的变化。
5. 运行该技能已有的自检、示例或 NOT_RUN 清单。
6. 更新来源文件中的版本、commit、日期、许可和验证状态。
7. 最后更新本页的索引与快照 commit。
