# 乐理核心知识（综合）

> 来源：Open Music Theory（CC BY-SA 4.0）、music21 用户指南、Music Mentor、Music Theory Skill。
> 完整原文：`references/upstream/openmusictheory/`、`references/upstream/music21/documentation-source/`、`references/upstream/music-mentor/`、`references/upstream/music-theory-skill/`。

## 1. 音高与记谱

### 1.1 音名与八度

- 音名：C D E F G A B（德/英）；唱名：do re mi fa sol la si。
- 八度编号：科学音高 C4 = 中央 C（MIDI 60）；Ableton 常用 C3 = MIDI 60。**写 MIDI 时必须声明约定**。
- 变化音：升 ♯、降 ♭、重升 𝄪、重降 𝄫、还原 ♮。
- 等音：C♯ = D♭、F♯ = G♭、B = C♭、E = F♭。

### 1.2 谱号

| 谱号 | 用途 | 中央 C 位置 |
|---|---|---|
| 高音谱号（G） | 人声/吉他/键盘右手 | 下加一线 |
| 低音谱号（F） | 贝斯/钢琴左手 | 上加一线 |
| 中音谱号（C） | 中提琴 | 第三线 |
| 次中音谱号（C） | 大提琴/长号 | 第四线 |

### 1.3 节奏与拍号

- 音符时值：全音符 4 拍、二分 2、四分 1、八分 1/2、十六分 1/4；附点 ×1.5；三连音 ÷3。
- 拍号：4/4、3/4、2/4、6/8、9/8、12/8、5/4、7/8。
- 单拍子 vs 复拍子：6/8 是两个三连八分的大拍；12/8 是四个。
- 切分：重音落在弱拍/弱位；syncopation。
- 速度：BPM = 每分钟四分音符数（复拍子可能以附点四分计）。

## 2. 音程

| 音程 | 半音 | 性质 |
|---|---|---|
| 纯一度 | 0 | P1 |
| 小二度 | 1 | m2 |
| 大二度 | 2 | M2 |
| 小三度 | 3 | m3 |
| 大三度 | 4 | M3 |
| 纯四度 | 5 | P4 |
| 三全音 | 6 | TT（增四/减五） |
| 纯五度 | 7 | P5 |
| 小六度 | 8 | m6 |
| 大六度 | 9 | M6 |
| 小七度 | 10 | m7 |
| 大七度 | 11 | M7 |
| 纯八度 | 12 | P8 |

- 转位：大↔小、增↔减、纯→纯；音程相加 = 9（度数）。
- 协和：纯一/八/五/四、大小三/六；不协和：二/七/三全音。
- 音程听感：大三明亮、小三暗、纯五开放、三全音紧张。

## 3. 音阶与调式

### 3.1 大调/小调

- 大调：全全半全全全半（W W H W W W H）。
- 自然小调：全半全全半全全。
- 和声小调：自然小调 + 第七级升（leading tone）。
- 旋律小调：上行六/七升，下行还原（古典）。
- 关系大小调：共享调号（C 大 / A 小）。

### 3.2 调号

升号顺序：F C G D A E B；降号顺序：B E A D G C F。
大调主音 = 最后一个升号上方小二度 / 最后一个降号下方纯四度（或倒数第二降号）。

### 3.3 教会调式

| 调式 | 相对大调 | 特征 |
|---|---|---|
| Ionian | 1 | 大调 |
| Dorian | 2 | 小七，♮6，爵士/民谣 |
| Phrygian | 3 | ♭2，西班牙/金属 |
| Lydian | 4 | ♯4，明亮/漂浮 |
| Mixolydian | 5 | ♭7，布鲁斯/摇滚 |
| Aeolian | 6 | 自然小调 |
| Locrian | 7 | ♭2♭5，不稳定 |

### 3.4 五声/布鲁斯

- 大五声：1 2 3 5 6；小五声：1 ♭3 4 5 ♭7。
- 布鲁斯：1 ♭3 4 ♭5 5 ♭7；蓝调音 ♭5。
- 和声大调：♭6；旋律大调下行 ♭6♭7。

## 4. 和弦

### 4.1 三和弦

| 类型 | 结构 | 标记 |
|---|---|---|
| 大三 | 根+大三+纯五 | C |
| 小三 | 根+小三+纯五 | Cm |
| 减三 | 根+小三+减五 | C° |
| 增三 | 根+大三+增五 | C+ |

### 4.2 七和弦

| 类型 | 结构 | 标记 |
|---|---|---|
| 大七 | 大三+大七 | Cmaj7 / CΔ7 |
| 小七 | 小三+小七 | Cm7 / C-7 |
| 属七 | 大三+小七 | C7 |
| 半减七 | 减三+小七 | Cm7♭5 / Cø |
| 减七 | 减三+减七 | C°7 |
| 小大七 | 小三+大七 | Cm(maj7) |
| 增七 | 增三+小七 | C+7 |

### 4.3 引申/变化

- 9/11/13：在七和弦上加 9、11、13。
- sus2/sus4：三音换成二/四。
- add9：加九音不替三音。
- 6/9：加六和九。
- alt：♭9/♯9/♭5/♯5/♯11 组合。
- 斜杠和弦：C/E、Dm9/G。

### 4.4 转位与声部

- 三和弦转位：原位 5/3、第一转位 6、第二转位 6/4。
- 七和弦：7、6/5、4/3、4/2。
- 开放/关闭排列；rootless（有贝斯时省略根音）。
- 声部进行：共同音保持、其他声部级进、避免平行五/八度、避免声部超越。

## 5. 功能和声

### 5.1 功能

| 功能 | 和弦 | 作用 |
|---|---|---|
| Tonic（T） | I, iii, vi | 稳定/家 |
| Subdominant（S） | IV, ii | 离开/准备 |
| Dominant（D） | V, vii° | 张力/回归 |

### 5.2 进行

- T–S–D–T（I–IV–V–I）最基础。
- ii–V–I 爵士核心。
- I–vi–IV–V（50 年代）。
- I–V–vi–IV（流行）。
- vi–IV–I–V（流行变体）。
- 12 小节布鲁斯：I I I I / IV IV I I / V IV I V。

### 5.3 终止

| 终止 | 进行 | 感觉 |
|---|---|---|
| 正格 | V–I | 强收束 |
| 半终止 | 任何–V | 暂停 |
| 变格 | IV–I | 柔和/阿门 |
| 欺骗 | V–vi | 意外 |
| 完满/不完满 | V–I 根位/转位 | 强弱不同 |

### 5.4 和弦外音

- 经过音、辅助音、邻音、 Escape tone、 appoggiatura、 suspension、 retardation、 anticipation、 pedal。
- 分类：强/弱拍、级进/跳进、解决方式。

### 5.5 半音和声

- 借和弦（modal mixture）：从并行小调借 ♭VI、♭VII、iv、♭III。
- 次级属：V/V、V/ii、V/vi；ii–V 连锁。
- 那不勒斯（♭II）、增六（It/Fr/Ger）。
- 转调：共同和弦、 pivot、 突然转调、 模进。

## 6. 对位与声部进行

### 6.1 严格对位（species）

1. 一音对一音：协和、级进、开始/结束纯音程。
2. 二音对一音：经过音、弱拍协和/不协和。
3. 四音对一音：更自由，仍守规则。
4. 切分： suspension 准备–挂留–解决。
5. 混合：综合。

### 6.2 四声部

- SATB：女高/女低/男高/男低。
- 音域：S C4–G5、A G3–D5、T C3–G4、B E2–C4（近似）。
- 规则：避免平行五/八度、声部超越/重叠、隐伏五/八度（外声部）；导音解决；七音下行。
- 键盘风格：更自由，常省略五音/重复根音。

> 人声和声的完整版（三/六度半音表、按和弦配音、声学依据、混音参数）见 `vocal-harmony.md`。

## 7. 曲式

### 7.1 古典主题

- **Sentence**：presentation（basic idea + exact/sequential repetition）→ continuation（fragmentation、harmonic acceleration）→ cadence。
- **Period**：antecedent（→半终止）+ consequent（→正格终止）。
- **Hybrid**：sentence 头 + period 尾等。
- **Small ternary**：A–B–A'。
- **Small binary**：A–B。

### 7.2 奏鸣曲式

- Exposition：主题群 1（主调）→ transition → 主题群 2（属/相对调）→ closing。
- Development：动机发展、转调、不稳定。
- Recapitulation：主题群 1 + 2 回主调。
- Intro/Coda 是 framing modules。

### 7.3 回旋/其他

- Five-part rondo：A–B–A–C–A。
- Sonata rondo：A–B–A–C–A–development–A。
- Minuet/scherzo：A–B–A（带 trio）。

### 7.4 流行/摇滚

- 基本模块：intro、verse、pre-chorus、chorus、bridge、solo、outro。
- 形式：strophic、verse-chorus、AABA、through-composed。
- 50 年代 doo-wop：I–vi–IV–V；Singer/Songwriter：I–V–vi–IV；Puff：I–IV–V；lament：i–♭VII–♭VI–V；circle-of-fifths；plagal。

## 8. 后调性

### 8.1 音级集合

- 音级（pitch class）0–11；音程级（interval class）0–6。
- 标准序（normal order）、原型（prime form）、集合类（set class）。
- 移位 Tn、倒影 In、复合。
- 补集、共同音、Z 关系。

### 8.2 十二音

- 音列（row）、原型 P、倒影 I、逆行 R、逆行倒影 RI。
- 矩阵；不变性；派生。

### 8.3 分析

- 先找中心/对称/集合；再找动机/音列；最后解释结构。

## 9. 实践建议

- 先唱/听，再命名；理论是描述，不是规则书。
- 分析时先调性/中心，再功能，再动机/节奏。
- 写作时先定情绪/场景，再选调式/速度/密度。
- 用 MIDI 验证：不要手算音高；用 `music21` 或 `mc.py`。
