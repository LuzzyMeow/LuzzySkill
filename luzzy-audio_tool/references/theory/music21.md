# music21 知识地图

> 官方文档：https://www.music21.org/music21docs/
> 完整文档：`references/upstream/music21/documentation-source/`（用户指南 48 个 notebook + 模块参考 121 个 rst）。
> 许可证：BSD 3-clause（代码/文档）；语料有各自版权。

## 1. 是什么

music21 是 MIT 的计算机辅助音乐分析/计算音乐学工具包：
- 解析 MusicXML、MIDI、ABC、Humdrum、MEI 等。
- 音符/音程/和弦/音阶/调/罗马数字/节奏/流结构。
- 语料库、搜索、图论、绘图、序列/十二音。
- Python 3.12+。

## 2. 核心对象

| 对象 | 作用 |
|---|---|
| `note.Note` | 音高 + 时值 |
| `chord.Chord` | 和弦（多个音） |
| `stream.Stream` | 容器（Score/Part/Measure） |
| `stream.Part` / `Score` | 声部/总谱 |
| `meter.TimeSignature` | 拍号 |
| `key.Key` / `KeySignature` | 调/调号 |
| `interval.Interval` | 音程 |
| `scale.Scale` | 音阶 |
| `roman.RomanNumeral` | 罗马数字和弦 |
| `harmony.ChordSymbol` | 和弦符号 |
| `duration.Duration` | 时值 |
| `pitch.Pitch` | 音高 |
| `tempo.MetronomeMark` | 速度 |
| `dynamics.Dynamic` | 力度 |
| `articulations.*` | 奏法 |
| `layout.*` | 排版 |
| `analysis.*` | 分析（调性、离散等） |

## 3. 模块地图

```
music21/
├── note.py chord/ pitch.py interval.py
├── stream/ (base, core, makeNotation)
├── meter/ key.py scale/ roman.py harmony.py
├── duration.py tempo.py dynamics.py articulations.py
├── analysis/ (discrete, NeoRiemannian, reductions, patel, etc.)
├── converter/ (musicxml, midi, abc, humdrum, mei, lily, musedata)
├── corpus/ (chorales, etc.)
├── graph/ (plotting, axis, scale)
├── serial.py (twelve-tone)
├── search/ (lyrics, segments)
├── features/ (jSymbolic-style)
├── figuredBass/ romanText/
├── braille/ lily/ musicxml/ midi/
├── abcFormat/ humdrum/ mei/ musedata/ capella/ noteworthy/
├── omr/ audioSearch/
└── environment.py configure.py
```

## 4. 用户指南章节（48 个 notebook）

| 章 | 主题 |
|---|---|
| 1 | 安装与开始 |
| 2 | Note |
| 3 | Pitches、Durations、Notes |
| 4 | Lists、Streams I、输出 |
| 5 | Lists of Lists、函数、递归 |
| 6 | Streams II：层级、递归、flatten |
| 7 | Chords |
| 8 | MusicXML 读取/文件格式 |
| 9 | Chordify |
| 10 | Examples 1 |
| 11 | Corpus searching |
| 12 | Music21Object 基础 |
| 13 | Music21Object 属性 |
| 14 | 拍号与拍 |
| 15 | Key/KeySignature |
| 16 | TinyNotation |
| 17 | Derivations |
| 18 | Intervals |
| 19 | 高级时值（complex/tuplets） |
| 20 | Examples 2 |
| 21 | Stream 排序 |
| 22 | Graphing/plotting |
| 23 | Roman numerals |
| 24 | Environment settings |
| 25 | Post-tonal tools 1 |
| 26 | Stream iteration/filtering |
| 27 | Grace notes |
| 28 | Lyric searching |
| 29 | Spanners（slurs） |
| 30 | Examples 3 |
| 31 | Clefs、ties、beams |
| 32 | Articulations |
| 44 | Advanced graphing |
| 53 | Advanced corpus/metadata |
| 54 | Extending converter |
| 55 | Advanced meter |
| 58 | Sites/contexts |
| 61 | TimespanTrees/verticalities |
| 99 | Table of contents |

## 5. 常用代码

### 5.1 音高/音程/音阶

```python
from music21 import pitch, interval, scale
p = pitch.Pitch('C4')
i = interval.Interval('P5')
print(p.transpose(i))          # G4
s = scale.MajorScale('C')
print([str(n) for n in s.getPitches('C4', 'C5')])
```

### 5.2 和弦/罗马数字

```python
from music21 import chord, roman
c = chord.Chord(['C4', 'E4', 'G4'])
print(c.commonName)            # major triad
rn = roman.RomanNumeral('V7', 'C')
print(rn.pitches)
```

### 5.3 解析/分析

```python
from music21 import converter, corpus
s = converter.parse('score.musicxml')
print(s.analyze('key'))
for n in s.recurse().notes:
    print(n.offset, n.nameWithOctave, n.duration.quarterLength)
```

### 5.4 语料库

```python
from music21 import corpus
bwv = corpus.parse('bach/bwv66.6')
print(bwv.analyze('key'))
```

### 5.5 十二音

```python
from music21 import serial
row = serial.TwelveToneRow([0,1,4,5,8,9,2,3,6,7,10,11])
print(row.matrix())
```

## 6. 分析工作流

1. 解析（MusicXML/MIDI）。
2. 提取 `recurse().notes` / `chords`。
3. 调性 `analyze('key')`；和弦 `chordify()`。
4. 罗马数字/功能分析。
5. 动机/音程/集合分析。
6. 可视化（`graph.plot`）。
7. 结果导出（DataFrame/CSV/图）。

## 7. 注意

- 语料库有单独版权；不要整体再分发。
- 解析质量依赖源文件；扫描谱先 OMR。
- `analyze('key')` 是启发式，不是绝对真理。
- 版本/模块会变；以当前文档为准。
- 复杂节拍/连音用 `duration`/`meter` 的高级 API。
