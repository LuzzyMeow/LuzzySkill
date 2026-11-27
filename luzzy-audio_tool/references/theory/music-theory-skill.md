# Music Theory Skill（music-composer）

> 上游：`references/upstream/music-theory-skill/`；完整 SKILL.md：`references/upstream/music-theory-skill/music-composer/SKILL.md`。
> 这是 jamcgrath 的爵士/电子乐和声与作曲技能，带确定性 Python 工具 `mc.py`。

## 1. 它做什么

- 和弦拼写、MIDI 音高、声部进行、和弦识别、调式/音阶查询、罗马数字分析、MIDI 读写。
- 面向“知道想要的声音但不知道理论名字/怎么弹”的制作人。
- 不替用户做创意决定；给可弹的声部与理由。

## 2. 原则

- 用户的想法优先：保留原和弦/声部/音域，只改被要求的部分。
- 复杂 ≠ 更好：密集 DnB 里三和弦/双音往往正确。
- 选项要改变“音乐效果”（保持调式/增加属功能/更暗），不是装饰。
- 先 1–3 行“为什么”，需要时再深入。
- 每个和弦建议都给音名+八度+MIDI 数字。
- 任何 MIDI 音高必须由 `mc.py` 生成/检查。

## 3. 约定

- **MIDI 数字是事实标准**；默认 Ableton 八度：C3 = 60；科学音高 C4=60 需 `--spn`。
- 和弦身份 ≠ 声部：`Fm9` 定义音级；voicing 是选哪些音/哪个八度。
- 有贝斯时默认 rootless；没有贝斯时脚本自动加根音（`--no-bass`）。
- 工作文件放临时目录；交付 `.mid` 放用户指定位置。
- 和弦语法：`Cmaj7 CΔ7 Cm9 C-7 Cm7b5 Cø C°7 C7alt C13#11 C7(b9,#11) C9sus4 C6/9 Cm(maj7) Cadd9 Dm9/G`。
- 进行：空格或 `|` 分隔；`Chord:beats` 指定时值；`%` 重复。

## 4. 工作流

1. 取上下文：调/材料、tempo/流派、乐器、小节数、是否有贝斯。
2. 音乐决策：和弦、色彩、节奏、音域。
3. 用脚本渲染/验证：`voice`、`check`、`validate`。
4. 按格式输出。
5. 交付：Ableton MCP、`.mid`、或音符表。

## 5. 脚本速查

```bash
python3 scripts/mc.py spell Fm9 "Bb7(b9,#11)"
python3 scripts/mc.py identify F1 Ab2 C3 Eb3 G3
python3 scripts/mc.py check Cm9 51 55 58 62 --bass 36
python3 scripts/mc.py voice "Fm9 Bbm9 Eb13 Abmaj9" --style rhodes --bpm 172 --out clip.json --mid idea.mid
python3 scripts/mc.py analyze "Cmaj7 A7 Dm7 G7" --key "C major"
python3 scripts/mc.py scale D dorian
python3 scripts/mc.py diatonic "F minor" --size 5
python3 scripts/mc.py fit F Ab Bb C Eb
python3 scripts/mc.py bass-options D --key "F major"
python3 scripts/mc.py notes clip.json
python3 scripts/mc.py validate part.json --chords "..." --role chords|bass|melody
python3 scripts/mc.py voice "..." --bass-file bass.json
python3 scripts/mc.py midi-read in.mid --out clip.json
python3 scripts/mc.py midi-write clip.json out.mid --split
```

风格：

| 风格 | 声部数 | 音域/特点 |
|---|---|---|
| rhodes | 3–4 | 3 on plain 7th；D2–G4 |
| piano | 5 | 两手 |
| pad | 4 | 开放/宽 |
| stab | 3 | 紧凑、中音 |
| organ | 4 | 密集、含根音 |
| pluck | 3 | 偏高 |
| bass | 默认 E0–G1（MIDI 28–43） | `--bass-range` 可改 |

## 6. 输出格式

```
A — "Minor drift" (Fm9 Bbm9 Eb13 Abmaj9), Rhodes, 1 bar each — Ableton octaves, C3 = 60
| Bar | Chord | Rhodes (low→high) | MIDI | Bass |
| 1 | Fm9 | Ab2 C3 Eb3 G3 | 56 60 63 67 | F0 (29) |
...
Why it works: ...
```

## 7. 读现有材料

- 用户给音符/MIDI 文件 → `notes` → 推理。
- Ableton MCP 读 clip → 存 JSON → `notes`。
- `identify`/`analyze` 不确定时给两个最可能解释，并说明用什么决定（贝斯音/哪个和弦像家）。

## 8. 参考地图

| 主题 | 文件 |
|---|---|
| 和弦、扩展、功能/调式和声、进行手法 | `references/harmony.md` |
| 重配和声、替代、更暗/更有灵魂/更不可预测 | `references/reharmonization.md` |
| 声部进行、平滑、音域、贝斯 | `references/voice-leading.md` |
| 乐器声部（Rhodes/钢琴/pad/stab/organ/pluck/bass） | `references/instrument-voicings.md` |
| 旋律、动机、call & response | `references/melody.md` |
| 贝斯线/sub | `references/basslines.md` |
| 节奏、syncopation、和弦节奏、groove | `references/rhythm.md` |
| 段落、过渡、变化 | `references/arrangement.md` |
| 教学/基础 | `references/teaching.md`、`fundamentals.md` |
| 流派 | `genres/jazzy-dnb.md`、`dnb.md`、`jazzy-downtempo.md`、`downtempo.md`、`acid-jazz.md`、`house.md` |
| Ableton | `integrations/ableton-mcp.md` |

## 9. 安全

- 先检查 MCP 实际工具，不假设名称。
- 不要覆盖已有音乐材料；写到空 clip/新轨，命名并告知位置。
- 没有 MCP 时交付 `.mid` + 音符表。
