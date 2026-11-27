# 乐理知识层总览

> 覆盖：Open Music Theory、music21、Music Theory Skill、Music Mentor。
> 完整原文：`references/upstream/`。

## 1. 文件地图

| 文件 | 内容 | 适合 |
|---|---|---|
| `00-principles.md` | 跨来源乐理核心：音高/音程/音阶/和弦/功能/对位/曲式/后调性 | 先读 |
| `vocal-harmony.md` | 人声和声专章：三/六度半音表、按和弦配音、SATB 规则、声学依据、混音参数、与分轨的关系 | 配和声 / 答「降几个半音」 |
| `open-music-theory.md` | 教材章节地图 + 参考文件 | 系统查章节 |
| `music21.md` | 计算音乐学工具包、模块、代码 | 用 Python 分析/MIDI |
| `music-theory-skill.md` | 爵士/电子和声、声部、`mc.py` | 写和弦/进行/贝斯 |
| `music-mentor.md` | 教学、TAB/谱、技术反馈、练习计划 | 教学/练习/分析 |

## 2. 学习/查询路径

```
概念不懂 → 00-principles.md → open-music-theory.md 对应章
要写和弦/进行 → music-theory-skill.md → mc.py
要配人声和声 → vocal-harmony.md（先定和弦，再定音）
要分析作品 → music21.md → 解析/调性/罗马数字/集合
要教学/练习 → music-mentor.md → 对应 reference
```

## 2.1 和声问题的固定答法

被问「和声降几个半音」时，**不要给固定数字**：

- 三度的半音数随音级在 3 与 4 之间跳（`vocal-harmony.md` §1）。
- 正确流程是「先标和弦 → 分 anchor/filler → 在 anchor 上选另一个和弦音」。
- 超出音域用八度折叠，不要改音程性质。

完整表、反例与自查清单见 `vocal-harmony.md`。

## 3. 关键原则

- 先听/唱，再命名；理论是描述，不是规则书。
- 分析先调性/中心，再功能，再动机/节奏。
- 写作先情绪/场景，再调式/速度/密度。
- MIDI 音高用工具验证，不手算。
- 引用 Open Music Theory 遵守 CC BY-SA 4.0。
