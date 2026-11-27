# 05 · 混音 / 母带 / 流派路由

> 知识层入口。全部原文在 `mixing/`，完整来源见 `notice-source.md` 第 5 节。
> 本页只做「问题 → 先读哪篇」的分发，不重复正文。

## 1 路由表

| 问题 | 先读 | 再看 |
|---|---|---|
| 混音从哪下手、顺序是什么 | `mixing/00-principles.md` | 起手值见 `SKILL.md` §3 |
| 卡在「闷 / 刺 / 低频糊 / 人声被埋」 | `mixing/00-principles.md` | 诊断顺序：平衡→低频→mud→掩蔽→动态→空间→响度 |
| 母带、响度目标、真峰 | `mixing/00-principles.md` | 目标值：Spotify/YouTube −14 LUFS，Apple −16，TP ≤ −1 dBTP |
| 人声 comping / 音准 / 节奏修复 | `mixing/vocal-editing-agent.md` | Melodyne Pitch/Timing 工作流与 A/B 门禁 |
| 给短视频/广告配乐混音 | `mixing/motion-design.md` | `→ mixing/motion-design-mixing.md`（去重指针，正文在 `upstream/motion-design/references/mixing-and-mastering.md`） |
| 生成式音乐管线（生成→混音→母带→门禁） | `mixing/music-generator.md` | `→ music-generator-readme.md`、`music-generator-agents.md` |
| FL Studio 混音/母带 | `mixing/claude-music-skills.md` | `→ claude-music-mix-master.md`（指针：`upstream/claude-music-skills/skills/music-mix-master/SKILL.md`） |
| Cubase 13 混音台/路由/导出 | `mixing/cubase-13.md` | `→ cubase-13-mixing.md`（指针：`upstream/claude-toolkit/skills/cubase-13/references/mixing-and-mastering.md`） |
| REAPER 人声+吉他实战 | `mixing/reaper-daw-agent.md` | 上游 `upstream/reaper-daw-agent/` |
| 某个电子乐流派怎么做 | `mixing/genre-catalog.md` | 28 组流派，各自 `SKILL.md` + 7 篇 references |

## 2 四篇指针文件说明

以下 4 篇与上游原文**逐字节相同**，已改为指针以消除重复维护：

| 指针文件 | 正文位置 |
|---|---|
| `mixing/motion-design-mixing.md` | `upstream/motion-design/references/mixing-and-mastering.md` |
| `mixing/music-generator-agents.md` | `upstream/music-generator/AGENTS.upstream.md` |
| `mixing/claude-music-mix-master.md` | `upstream/claude-music-skills/skills/music-mix-master/SKILL.md` |
| `mixing/cubase-13-mixing.md` | `upstream/claude-toolkit/skills/cubase-13/references/mixing-and-mastering.md` |

## 3 起手值（来自 `00-principles.md`，不是定律）

| 项 | 起手值 |
|---|---|
| 增益分级 | 插件输入 −18 dBFS 平均，峰值 −12…−6；总线 −6 |
| 人声压缩 | 3:1，attack 10–30 ms，release 80–200 ms，GR 2–4 dB |
| Kick/Bass 侧链 | 3–6 dB，attack 1–5 ms，release 80–150 ms |
| 混响 | plate 1–2 s，预延迟 20–40 ms，send 100% wet |
| 母带限制器 | ceiling −1 dBTP，平均 GR ≤ 3 dB |

## 4 质量门

- 总线峰值约 −6 dBFS（母带前）；< 120 Hz 单声道；非低频都高通。
- 混响/延迟在 send，返回滤波；单声道/低音量/手机各听一遍。
- 母带：输入 ≤ −6 dBFS、校正 EQ ≤ 2 dB、胶水压缩 ≤ 2 dB GR、最终文件重测。

## 5 边界

- 本技能**没有** DAW 控制能力（Studio One / Fender MCP 部分已按要求排除），混音建议只能给到参数与判断，不能代替在 DAW 里点。
- 离线 CLI **不做**多轨混音、母带处理、人声分离。要拆轨请自行用 Demucs/UVR，再把干声交给 `restore.bat`。
