# 07 · 乐理 / 作曲路由

> 知识层入口。原文在 `theory/`，上游完整仓库在 `upstream/music21/`、`upstream/openmusictheory/` 等。

## 1 路由表

| 问题 | 先读 | 再看 |
|---|---|---|
| 音高/音程/音阶/和弦/功能/对位/曲式 | `theory/00-principles.md` | 对应 Open Music Theory 章节 |
| 配人声和声 / 和声降几个半音 / 和声类型与混音 | `theory/vocal-harmony.md` | `upstream/openmusictheory/intervals.md` 等 |
| 要系统查教材章节 | `theory/open-music-theory.md` | `upstream/openmusictheory/`（129 篇 md） |
| 用 Python 分析/MIDI/集合论 | `theory/music21.md` | `upstream/music21/`（48 notebook + 121 模块参考） |
| 写和弦进行/声部/贝斯 | `theory/music-theory-skill.md` | `upstream/music-theory-skill/`（`mc.py`） |
| 教学/练习/TAB/技术反馈 | `theory/music-mentor.md` | `upstream/music-mentor/` |

## 2 工作流

```
写和弦：定调/调式/情绪 → 选功能进行（T–S–D–T、ii–V–I、循环）
        → 用 mc.py 生成声部（不要手算 MIDI）→ 检查声部进行/音域 → 给 2–3 个替代

配和声：标和弦 → 分 anchor/filler → 在 anchor 上选另一个和弦音
        → 三项体检（半音碰撞 / 平行五八度 / 倾向音）→ 超音域用八度折叠

分析：  调/中心 → 罗马数字/功能 → 终止/非调内和弦 → 动机/节奏/曲式 → music21 验证

教学：  诊断水平/乐器/目标 → 一次一个概念 → 可测量 BPM/里程碑 → 练习 10/30/40/10/10
```

**禁止**回答「和声就降 3 个半音」：三度在 3 与 4 半音之间随音级变化，
固定值在 C 大调 7 个音级里错 3 个。依据与反例见 `theory/vocal-harmony.md` §1。

## 3 原则

- 先听/唱，再命名；理论是描述，不是规则书。
- MIDI 音高用工具验证，不手算。
- Open Music Theory 为 CC BY-SA 4.0：署名 + 相同方式共享。

## 4 边界

乐理知识回答不等于生成音频。要真的出声音，走 `04-audio-cli.md` 的 `concat`/`cut`（仅文件级操作），
或自行在 DAW/制谱软件里做 —— 本技能不含 DAW 控制。
