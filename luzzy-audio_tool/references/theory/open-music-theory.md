# Open Music Theory 知识地图

> 官方站点：https://openmusictheory.github.io/
> 完整原文：`references/upstream/openmusictheory/`（129 个 Markdown + 图片/配置，CC BY-SA 4.0）。
> 这是大学级别的开放乐理教材，最适合系统查章节。

## 1. 章节结构

### Fundamentals
- Basic notation
- Meter
- Protonotation
- Rhythmic values
- Beams and borrowed divisions
- Pitches
- Scales and scale degrees
- Key signatures
- Intervals
- Triads and seventh chords
- Types of motion

### Voice-leading and model composition
- Strict voice-leading intro
- Species counterpoint：cantus firmus、1st–4th species
- Thoroughbass / basso continuo：figured bass、Roman numerals、style/tendency、tendency tones
- Melodic keyboard style、schemata、embellishing tones

### Harmony
- Musical functions、harmonic functions
- Harmonic syntax：idealized phrase、prolongation
- Harmonic analysis
- Cadence types
- Chromatically altered subdominant chords
- Applied chords
- Modal mixture
- Modulation
- Handouts：lead-sheet/figured-bass symbols、harmonies by bass scale degree

### Form
- Classical theme types：sentence、period、hybrids、compound period/sentence、small ternary/binary
- Phrase rhythm：external/internal expansions
- Sonata theory：exposition types、structural points of arrival、thematic modules、recapitulation、development、framing modules
- Rondo：five-part、sonata rondo
- Minuet form
- Galant schemata：opens/closes、continuation、summary、improvisation

### Post-tonal
- Pitch class、interval class、mod-12 arithmetic
- Collections/scales、symmetry/centricity
- Set theory：normal order、transposition、inversion、set class/prime form、complements、common tones
- Twelve-tone：basics、operations、intervallic structure、derivation、invariance
- Analysis：post-tonal from scratch、atonal、12-tone、atonal glossary

### Pop/rock
- Syncopation
- Harmony：doo-wop、singer/songwriter、Puff、blues、lament、circle-of-fifths、plagal
- Form：overview、terms、containers、functions、notation

### Text/technology
- Analyzing poetry
- Using Trinket

## 2. 怎么用

- 查概念：先看 `contents.md` 找章节 → 读对应 `.md`。
- 做分析：Harmony → Form → Post-tonal/Pop 的顺序。
- 教学：每章都有定义、例子、练习；可配合 Trinket 交互。
- 引用：CC BY-SA 4.0，需署名/相同方式共享。

## 3. 关键文件

| 文件 | 内容 |
|---|---|
| `contents.md` | 完整目录 |
| `basicNotation.md` | 记谱基础 |
| `meter.md` | 拍子 |
| `scales.md` | 音阶/调式 |
| `intervals.md` | 音程 |
| `triads.md` | 三和弦/七和弦 |
| `harmonicFunctions.md` | 功能和声 |
| `harmonicSyntax1/2.md` | 乐句/延长 |
| `cadenceTypes.md` | 终止 |
| `appliedChords.md` | 次级属 |
| `modalMixture.md` | 借和弦 |
| `Modulation.md` | 转调 |
| `sentence.md` / `period.md` | 主题类型 |
| `SonataTheory-*.md` | 奏鸣曲式 |
| `popRockHarmony*.md` | 流行和声 |
| `postTonalAnalysis.md` | 后调性分析 |

## 4. 与 music21 的对应

| 理论概念 | music21 模块 |
|---|---|
| 音高/音程 | `pitch`、`interval` |
| 音阶/调 | `scale`、`key` |
| 和弦 | `chord`、`harmony` |
| 罗马数字 | `roman` |
| 节奏/拍号 | `meter`、`duration` |
| 流/结构 | `stream` |
| 分析 | `analysis` |
| 语料 | `corpus` |
