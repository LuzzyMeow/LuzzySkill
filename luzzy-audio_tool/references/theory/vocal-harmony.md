# 人声和声（vocal harmony）

> 本页回答三类问题：**和声到底降几个半音**、**怎么做一条能用的和声线**、**为什么分轨分不出和声**。
> 覆盖音程选择、和声类型、三/四部写作规则、声学依据、混音参数、与分轨的关系。
> 规则逐条标来源；拿不到一手来源的标 `UNVERIFIED`，不许当结论用。

## 0 一句话结论

**「和声降 3 个半音」不是规则，只是「下方小三度」这一个音程。**
同一个调里，三度的半音数会随音级在 3 和 4 之间来回跳，
所以固定 −3 一定有一小半音级是错的。

正确做法是**按当前和弦选另一个和弦音**，不是按固定半音数移调。

## 1 为什么固定音程必然出错

### 1.1 三度的半音数按音级变化

自然大调里，三度在大三度（4 半音）与小三度（3 半音）之间交替：
`do–mi`、`fa–la`、`sol–ti` 是大三度；`re–fa`、`mi–sol`、`la–do`、`ti–re` 是小三度。
来源：[`intervals.md`](../upstream/openmusictheory/intervals.md) 的音程定义章。

由此推出的完整表（按音级逐个数，属于算术推导，不是引文）：

| 音级（C 大调） | 上方三度 | 下方三度 | 上方六度 | 下方六度 |
|---|:-:|:-:|:-:|:-:|
| do (C) | +4 | −3 | +9 | −8 |
| re (D) | +3 | −3 | +9 | −9 |
| mi (E) | +3 | −4 | +8 | −9 |
| fa (F) | +4 | −3 | +9 | −8 |
| sol (G) | +4 | −3 | +9 | −8 |
| la (A) | +3 | −4 | +8 | −9 |
| ti (B) | +3 | −4 | +8 | −9 |

两条恒等关系（可直接用来交叉验证上表）：

- **上方六度 = 12 − 下方三度**（往上数六度 = 往下数三度再升八度）
- **下方六度 = 12 − 上方三度**

自然小调的音级顺序是 `la ti do re mi fa sol`，模式只是整体移位：

| 音级（A 自然小调） | 上方三度 | 下方三度 | 上方六度 | 下方六度 |
|---|:-:|:-:|:-:|:-:|
| la (A) | +3 | −4 | +8 | −9 |
| ti (B) | +3 | −4 | +8 | −9 |
| do (C) | +4 | −3 | +9 | −8 |
| re (D) | +3 | −3 | +9 | −9 |
| mi (E) | +3 | −4 | +8 | −9 |
| fa (F) | +4 | −3 | +9 | −8 |
| sol (G) | +4 | −3 | +9 | −8 |

和声小调（升七级）会改动三个位置：`mi` 上方、`sol` 上方/下方、`ti` 下方。

| 音级（A 和声小调） | 上方三度 | 下方三度 |
|---|:-:|:-:|
| la (A) | +3 | −4 |
| ti (B) | +3 | **−3** |
| do (C) | +4 | −3 |
| re (D) | +3 | −3 |
| mi (E) | **+4** | **−4** |
| fa (F) | +4 | −3 |
| sol (G♯) | +3 | −4 |

### 1.2 「−3」在 C 大调只有 4 个音级成立

| 主唱音 | 正确下方三度 | 半音数 | 机械 −3 得到 | 结果 |
|---|:-:|:-:|---|:-:|
| C | A | 3 | A | ✅ |
| D | B | 3 | B | ✅ |
| E | C | 4 | C♯ | ❌ 调外音 |
| F | D | 3 | D | ✅ |
| G | E | 3 | E | ✅ |
| A | F | 4 | F♯ | ❌ 调外音 |
| B | G | 4 | G♯ | ❌ 调外音 + 撞导音 |

**4 对 3 错。** 它偶尔对，是因为那几个音级的下方三度恰好是小三度，并非因为 −3 是规则。

### 1.3 一个可复算的四小节反例

C 大调，进行 `I – V – vi – IV`，一小节一个和弦，主旋律落在各和弦的三音上：

| 小节 | 和弦 | 主旋律 | 正确下方三度 | 半音数 | 机械 −3 | 错在哪 |
|---|---|---|---|:-:|---|---|
| 1 | C (C-E-G) | G | E | 3 | E | — |
| 2 | G (G-B-D) | B | G | **4** | G♯ | G♯ 不是 G 和弦音，且与 G 撞小二度 |
| 3 | Am (A-C-E) | C | A | 3 | A | — |
| 4 | F (F-A-C) | A | F | **4** | F♯ | F♯ 不是 F 和弦音，与 F 撞小二度 |

正确的下方三度是 **3, 4, 3, 4**；上方三度则是 **4, 3, 4, 3**。
整首歌里这个数字一直在动，任何固定值都会在第 2、4 小节翻车。

### 1.4 固定音程还会撞上另外三件事

1. **和弦外音落在长音上**。重拍/长音/句尾是 anchor note，和声必须用和弦音；
   只有快速经过的 filler note 才可以只跟轮廓。来源：<https://splice.com/blog/how-to-create-vocal-harmonies/>
2. **导音被锁死**。`ti` 有强上行倾向，和声写成 `ti` 下方小三度会得到 `sol♯`，
   既撞低音又妨碍解决。倾向音规则见 [`tendencyTonesFunctionalDissonances.md`](../upstream/openmusictheory/tendencyTonesFunctionalDissonances.md):12。
3. **跨和弦不换音**。同一个旋律音在不同和弦上是不同角色（和弦音 / 经过音 / 挂留），
   和声必须跟着换。

## 2 正确流程：先定和弦，再定音

### 2.1 五步法

```
1 标注和弦      每小节/每半小节写出和弦与转位
2 分 anchor/filler  重拍、长音、句尾 = anchor；快速经过 = filler
3 anchor 选音   在该和弦音里挑一个，优先与主旋律成三度/六度
4 filler 走轮廓  跟着旋律方向级进，允许落在和弦外
5 三项体检      与主旋律的半音碰撞 / 平行五八度 / 导音与七音解决
```

anchor / filler 的划分与「Let It Be」逐音示例：
<https://splice.com/blog/how-to-create-vocal-harmonies/>

### 2.2 音程优先级

| 优先级 | 音程 | 理由 |
|---|---|---|
| 1 | 三度（上/下） | 融合度最高，最「像和声」，流行/摇滚/R&B/敬拜主力 |
| 2 | 六度（上/下） | 三度的转位，更开阔、两声部不挤，适合两人对唱 |
| 3 | 五度 | 只加厚不加色彩，适合 anthem / gang / 空五度 |
| 4 | 八度 | 只加重量，适合最后副歌提亮或男女对唱补音域 |
| 慎用 | 四度 | 严格写作里 P4 属和声不协和（见下），需和弦支撑 |
| 避免 | 二度/七度/三全音 | 与主旋律直接摩擦 |

**P4 的地位**：Open Music Theory 把和声协和音程限定为三度、六度、以及除四度外的完全音程；
纯四度被列入和声不协和（[`intervals.md`](../upstream/openmusictheory/intervals.md):134、:141）。
所以四度只当挂留/经过用，不要当常驻和声层。

### 2.3 上三度还是下三度

| | 上三度 | 下三度 |
|---|---|---|
| 听感 | 更亮、更独立 | 更厚、更融 |
| 音域压力 | 容易顶到换声区/高音上限 | 容易掉进低音浑浊区 |
| 声部关系 | 不易越过主旋律 | 更易与主旋律交叉/重叠 |
| 常见用法 | 副歌提亮、女声和声在高男声之上 | 主歌垫底、男声和声在女声之下 |

上方三度更「分得开」，下方三度更「糊在一起」。两者都可用，但下三度对音域和排列更敏感。

### 2.4 超出音域怎么办

音程性质在八度移位下不变（三度还是三度、五度还是五度），所以可以把和声整体上/下移一个八度：

- 音域不够高 → 下移八度，三度变十度，性质不变
- 音域不够低 → 上移八度
- **不要**为了就音域把三度改成四度或二度，那会改变和声性质

低八度折叠的代价是浑浊，见 §7。

## 3 和声类型：八种，各有各的用法

| 类型 | 定义 | 用途 | 听感 | 主要风险 |
|---|---|---|---|---|
| **Unison / thickening** | 同旋律、同音高，多条真实演唱叠加 | 加厚主唱、gang、副歌爆发 | 「一个人变大」，音高信息不变 | 复制同一轨只是变响；真实多轨有梳状 |
| **Double（叠录）** | 同旋律再唱一遍，通常左右分开 | 加宽、加存在感 | 宽、厚、有合唱味 | 太宽会脱离主唱；过度修正失去人味 |
| **三度和声** | 上/下三度，按调与和弦调整大小三度 | 最通用的和声线 | 甜、融合 | 不看和弦 → 撞和弦（§1） |
| **五度和声** | 上/下纯五度 | anthem、空五度、gang、摇滚 | 空、强，像「一个更粗的嗓音」 | 两声部融成一条；平行五度；撞七/九音 |
| **Octave double** | 同旋律高/低八度 | 最后副歌提亮、加重量、男女对唱 | 亮（上）/ 沉（下），不加色彩 | 太平行；低八度易糊 |
| **Call-and-response** | 主唱「问」、伴唱「答」，不重叠 | 留白、推进叙事 | 有戏剧性、像对话 | 抢拍、歌词听不清 |
| **Ad-lib** | 正式歌词外的语气词、短句 | 强调词、记忆点 | 有人味、有标签感 | 过量会脏、抢注意力 |
| **Gospel / SATB stack** | 3–4 个不同音高组成完整和弦 | 大副歌、结尾、桥段 | 厚、宽、有合唱团规模 | 声部拥挤、低音糊、平行五八度、咬字变差 |

来源：

- unison 与 double 的区别（「double 让声音更大，harmony 让它更丰富」）：<https://www.antarestech.com/blog/double-tracking-vs-harmony-layers>
- 分层与八度用法：<https://blog.landr.com/vocal-layering/>
- call-and-response 定义（Middleton，Bloomsbury Encyclopedia of Popular Music of the World）：<https://doi.org/10.5040/9781501329234-online-003>
- ad-lib 在 Hip-Hop/Rap/Funk/R&B 里的用法：<https://audient.com/tutorial/producing-vocal-layers-ad-libs-and-backing-vocals/>
- barbershop 四部角色（tenor 在和声上方、bass 最低、baritone 补和弦）：<https://en.wikipedia.org/wiki/Vocal_harmony>

### 3.1 三条常用配方

| 场景 | 配方 |
|---|---|
| 主歌，只要「有点和声」 | 一条下方三度，−6 dB，离中心 10% |
| 副歌，要「变大」 | 上三度 + 下三度 + 主唱同度 double（5–7 cents 微差） |
| 最后副歌/结尾，要「变宽变高」 | 上三度 + 上六度 + 上八度，成对 100L/100R |
| 桥段/预副歌，要「留白」 | call-and-response，伴唱只在主唱句尾接 |

### 3.2 什么时候进和声（编曲时机）

和声是**对比资源**，不是全程底噪。全程铺满会让副歌不再「变大」。

| 段落 | 常见处理 | 目的 |
|---|---|---|
| 主歌 | 0 或 1 条，压得很低 | 把空间留给歌词，保住副歌的动态差 |
| 预副歌 | 1 条，逐渐进入 | 制造「要来了」的抬升 |
| 副歌 | 2–3 条 + double | 全开，形成 stack |
| 桥段 | 减到 1 条或全撤 | 留白，让最后一次副歌更大 |
| 最后副歌 | 加八度/上六度，或转调后再进 | 提亮、加宽 |
| 结尾 / outro | call-and-response 或 ad-lib | 收尾不空 |

这张表是编曲惯例（非实验结论），具体 dB 见 §9.1。
分层策略参考：<https://blog.landr.com/vocal-layering/>、
<https://www.izotope.com/community/blog/background-vocals>

### 3.3 风格差异

| 风格 | 编制 | 特征 | 依据 |
|---|---|---|---|
| Doo-wop（50s） | 人声为主，少乐器 | `I–vi–IV–V` 循环；三度/六度为主 | [`popRockHarmony-dooWop.md`](../upstream/openmusictheory/popRockHarmony-dooWop.md):6 |
| Barbershop | 4 声部：tenor / lead / baritone / bass | close harmony；tenor 在和声上方，lead 唱旋律，baritone 补和弦 | <https://en.wikipedia.org/wiki/Vocal_harmony> |
| Gospel | SATB 或更多 | stacked harmony + call-and-response + ad-lib | <https://www.schoolofcomposition.com/beginners-guide-to-4-part-harmony/> |
| A cappella | 全人声 | 人声打击替代鼓；和声承担全部和声信息 | 风格定义，`UNVERIFIED` 无单一权威来源 |
| 现代流行 | 1 主唱 + 2–4 和声 | 三度/六度为主，副歌叠八度 | <https://blog.landr.com/vocal-layering/> |

**Barbershop 的关键差别**：它的「tenor」不是主唱，而是唱在 lead **上方**的和声声部；
最低是 bass，中间的 baritone 负责补和弦音。直接把 SATB 的 soprano 当主唱会配错。

## 4 三声部与四声部怎么排

### 4.1 三声部（最常见的流行配置）

| 配置 | 音程结构 | 适用 |
|---|---|---|
| 主旋律 + 下三 + 下五 | 根部堆叠，最厚 | 男声、低音区、摇滚 |
| 主旋律 + 上三 + 上五 | 开放，最亮 | 女声、副歌、anthem |
| 主旋律 + 上三 + 下三 | 包住主旋律 | 最「和声化」，但中间易挤 |
| 主旋律 + 上三 + 上六 | 最宽，不挤 | 两人对唱、需要「第二个歌手」 |

### 4.2 四声部 SATB 参考音域

| 声部 | 常用音域 | MIDI 近似 |
|---|---|---|
| Soprano | C4–G5 | 60–79 |
| Alto | G3–D5 | 55–74 |
| Tenor（记谱高八度） | C3–G4 | 48–67 |
| Bass | E2–C4 | 40–60 |

MIDI 数值由音名换算得出（C4 = 60），不是教材原始表述。
教材口径的音域见 <https://www.schoolofcomposition.com/beginners-guide-to-4-part-harmony/>。

### 4.3 间距

经验规则：**上密下疏**（模仿泛音列）。

| 相邻声部 | 上限 |
|---|---|
| S–A | 一个八度（12 半音） |
| A–T | 一个八度（12 半音） |
| T–B | 可超过一个八度；常见口径为「不超过十二度」，宽的写法可到两个八度 |

男低音共鸣足，允许拉得更开；中声部拉开会出现空洞。
来源：<https://intmus.github.io/inttheory19-20/06-intro-harmonic/c1-voiceleadingerrors.html>

**口径差异**：T–B 的上限各家不一（十二度 vs 两个八度），本条只要求「明显宽于中声部」，
不把某个数字当硬规则。

## 5 声部进行规则（古典硬规则，附原文行号）

### 5.1 平行五度 / 平行八度

> "*Never, ever, ever* use two perfect consonances of the same size in a row: **P5–P5** or **P8–P8**.
> This includes both simple and compound intervals. For example, **P5–P12** is considered the same as **P5–P5**."
> —— [`firstSpecies.md`](../upstream/openmusictheory/firstSpecies.md):45

三个要点：

1. **复合音程同样算**：P5→P12 仍是平行五度。
2. **换声部对不算**：只有同一对声部连续纯音程才违规。
3. **反向五/八度也算错**：用八度位移「修补」平行，听感上仍是连续纯音程。

### 5.2 声部交叉与声部超越

> Avoid *voice crossing*, where the upper voice is temporarily lower than the lower voice, and *vice versa*.
> Voice crossings diminish the independence of the lines and make them more difficult to distinguish by ear.
> —— [`firstSpecies.md`](../upstream/openmusictheory/firstSpecies.md):32

> Avoid *voice overlap*, where one voice leaps past the previous note of the other voice.
> For example, if the upper part sings an E4, the lower part cannot sing an F4 in the following bar.
> —— [`firstSpecies.md`](../upstream/openmusictheory/firstSpecies.md):34

区别：**交叉**看同一个和弦内的上下关系；**超越**看跨和弦（新音越过对方上一个音）。

### 5.3 重复音

> - If the figure is 6/4, 5/3, or other chord of the fifth, double the bass pitch class.
> - If the figure is 6/3 and the bass is a *fixed scale degree* (*do*, *re*, *fa*, or *sol*), double the bass pitch class.
> - If the figure is 6/3 and the bass is a *variable scale degree* (*mi*/*me*, *la*/*le*, or *ti*/*te*)
>   or a chromatically altered pitch, double one of the upper voices at the octave or unison.
> - Generally, do not double a variable scale degree or a chromatically altered pitch.
> —— [`bassoContinuo.md`](../upstream/openmusictheory/bassoContinuo.md):18–21

落到人声和声上：

- **三音不重复**（古典规则：三音在 S 功能里属功能不协和，重复后解决易造平行八度）
- **导音绝不重复**
- **七音不重复**（爵士里可作持续/经过音，属例外）

注意：三音在 S 功能里确实是功能不协和（见 §5.5 的 `3`），但在流行/爵士里重复三音很常见，
属风格选择；真正不能碰的只有导音。

### 5.4 倾向音的解决

> The most prominent tendency tones in Western tonal styles are *ti* (not *te*) and *le* (not *la*).
> —— [`tendencyTonesFunctionalDissonances.md`](../upstream/openmusictheory/tendencyTonesFunctionalDissonances.md):12

> Likewise, when *le* appears, it tends to be followed by *sol* in the same voice.
> —— 同上 :16

两条硬规则：

1. **`ti` → `do`**（上行半音）
2. **`le` → `sol`**（下行半音）

唯一常见的放宽叫**受挫导音**（frustrated leading tone）：`ti` 在内声部时允许下行到 `sol`，
前提是这样做能让其他声部更顺、和弦更完整。
—— 同上 :21

### 5.5 功能不协和音必须下行级进解决

> | function | dissonances |
> | -: | :-: |
> | T or Tx | 7, 5 when 6 is also present |
> | S | 3, 1 when 2 is also present |
> | D | 4, 6 |
> —— [`tendencyTonesFunctionalDissonances.md`](../upstream/openmusictheory/tendencyTonesFunctionalDissonances.md):34–36

> When one of these scale degrees is present in a chord with the corresponding function,
> the dissonant scale degree has a strong tendency to *resolve down by step over the next change in function*.
> —— 同上 :42

> Once a functional dissonance is introduced, it must be resolved down by step in the same voice when the function changes.
> —— 同上 :46

注意这条比「不协和音程」更宽：它说的是**音级**。即使听起来协和（比如大六度），
只要那个音级在该功能里是「功能不协和」，就必须下行级进解决。

### 5.6 六四和弦

> The second type of compound cadence adds a *mi/me* to *re* voice (6–5) to the above 4–3 suspension.
> In a four-voice texture, the bass is doubled. The typical thoroughbass figure is 6/4–5/3,
> leading to the common name for this progression: the *cadential six-four*.
> —— [`cadenceTypes.md`](../upstream/openmusictheory/cadenceTypes.md):31

四类合法六四：**终止、经过、持续（pedal/neighbor）、琶音**。
终止六四必须：强拍、重复低音、`6→5` 与 `4→3` 干净下行、后面接 `V`。

把 `I⁶⁄₄` 当独立主和弦用、或放在弱拍，都不成立。

## 6 古典禁忌在流行里哪些能破

### 6.1 可以无视

| 古典禁忌 | 流行处理 | 依据 |
|---|---|---|
| 平行五度 | 刻意使用：power chord、双主音、调层平移 | <https://en.wikipedia.org/wiki/Consecutive_fifths>（明写「无独立声部意图时不适用」） |
| 平行八度 | 齐奏/八度加倍是常规音色手段 | 同上 |
| 声部交叉/超越 | 常态；声部让位给 groove | <https://en.wikipedia.org/wiki/Voice_crossing> |
| 声部间距 | 女声双声部拉十度、十二度很常见 | <https://intmus.github.io/inttheory19-20/06-intro-harmonic/c1-voiceleadingerrors.html> |
| 隐伏五/八度 | 基本不管 | <https://en.wikipedia.org/wiki/Consecutive_fifths> |
| 和声必须功能进行 | 流行以块状和弦 + 叠旋律为主 | [`popRockHarmony.md`](../upstream/openmusictheory/popRockHarmony.md):8 |

`popRockHarmony.md` 第 8 行的原话是：流行/摇滚的和弦**几乎永远是原位三和弦或七和弦**，
这直接改变了和声语法的「规则」。

### 6.2 跨风格仍然要守

| 规则 | 为什么 |
|---|---|
| 避免与旋律撞小二度/小九度 | 半音摩擦最刺耳，爵士编曲称之为 avoid note |
| 导音至少在终止处解决 | 导音→主音是最强的调性指向 |
| 不重复导音 | 与风格无关，重复必然八度 |
| 低音区不堆密集三度 | 泛音密集，必然浑浊（§7） |
| 不省略三音 | 省了三音就失去大小调性 |
| 三全音跳进要解决 | 最难听的旋律音程 |
| 和声线穿过主旋律时避免同音 | 两声部同音会造成电平跳升（振幅相加）<https://www.soundonsound.com/techniques/crafting-perfect-pop-backing-vocals> |

### 6.3 「能破」≠「无代价」

Kenny Wheeler《Opening》的分析给出了关键判据：连续平行五度出现在**最低一对声部、
且是暴露的众赞歌织体**时，**仍然会削弱独立声部感** —— 只是被和声与旋律逻辑掩盖了。
而小九度若前置声部进行足够顺滑、或下方声部是延留音并随即离开，就可以「让不协和消失」。
来源：<https://ethaniverson.com/guest-posts/introduction-to-a-particular-song-by-darcy-james-argue/>

**结论**：平行五度在 power chord / 齐奏里零代价，在暴露的合唱织体里依然塌。

## 7 声学依据：为什么低音区的三度会糊

### 7.1 两套「协和」不是一回事

| 体系 | 判据 | 结论 |
|---|---|---|
| 古典比率协和 | 频率比越简单越协和 | 3:2、4:3、5:4、6:5 都协和 |
| 现代粗糙度协和 | 部分音是否落在同一临界带内 | 由拍频决定，与比值无直接关系 |

关键实验事实：对**纯正弦音**，Plomp–Levelt 的实测曲线里**没有**四度、五度、八度的局部极小点——
"the musically consonant intervals are undistinguished"。
只有两个音都是**谐波复合音**（人声、弦、管）时，部分音才会在简单比值处重合，才「长出」那些凹谷。
来源：<https://sethares.engr.wisc.edu/consemi.html>

谐波音色下的实测排序：**同度 > 八度 > 纯五度 > 纯四度 > 大三度 > 大六度 > 小三度**。
注意两处反直觉：小三度排最后（低于大六度），四度排在大三度之前。
来源同上。

### 7.2 临界带与粗糙度

两个部分音落在同一临界带（critical band）内时，基底膜无法分辨，产生粗糙度；
最大粗糙度出现在间隔约 **0.24 × CB** 处，间隔 ≥ 1 × CB 时基本归零。

| 频率 | 临界带宽 | 相对宽度 |
|---|---|---|
| 100 Hz | ≈95 Hz | 95% |
| 200 Hz | ≈104 Hz | 52% |
| 400 Hz | ≈106 Hz | 27% |
| 800 Hz | ≈145 Hz | 18% |

经验公式：500 Hz 以下 CB ≈ 100 Hz；500 Hz 以上 CB ≈ 中心频率的 20%。
ERB(f) = 0.108·f + 24.7（Hz）。
来源：<https://ccrma.stanford.edu/~jos/bbt/Equivalent_Rectangular_Bandwidth.html>、
<https://link.springer.com/article/10.3758/s13423-021-02033-5>

把公式套到音程上（Δf / CB，越接近 0.24 越粗糙，≥ 1 基本干净）：

| 音程 | 低音 100 Hz | 低音 200 Hz | 低音 400 Hz | 低音 800 Hz |
|---|:-:|:-:|:-:|:-:|
| 大三度（Δf≈0.26f） | 0.27（峰值附近） | 0.50 | 0.98 | 1.43（干净） |
| 小三度（Δf≈0.19f） | 0.20（峰值附近） | 0.37 | 0.72 | 1.05（干净） |
| 纯五度（Δf≈0.50f） | 0.53 | 0.96 | 1.86 | — |

**这就是「低音区浑、高音区没事」的完整解释**：同一个音程，低音区 Δf/CB 落在峰值附近，
高音区因为 CB 随频率增长而把比值推到 1 以上。

### 7.3 音区效应的实测

Eerola & Lahdelma 2022（4 音和弦、7 个音区、55 人）：

- 最低两个音区均值 **2.91**，其余音区 **5.58**，t = 36.33，p < .0001
- 回归：roughness β = −7.52，单独解释 **R² = .726**
- 原文直接引用配器学共识：close position 在低音区「sound muddy」

来源：<https://link.springer.com/article/10.3758/s13423-021-02033-5>

### 7.4 可操作阈值

| 最低声部所在音区 | 三度密贴 | 建议 |
|---|---|---|
| < C3（131 Hz） | 禁用 | 改用八度或五度+八度开放排列 |
| C3–C4（131–262 Hz） | 可用，仍带粗糙度 | 不要整块挤在八度内，拉开间距 |
| > C4（262 Hz） | 基本无粗糙度问题 | 女声/高男声和声最安全的区域 |

据此，**男声和声线低于 C3 时不要写三度密贴**；此时连纯五度的 Δf/CB 都到 0.67，会明显发浑。

### 7.5 协和偏好是文化的，粗糙度厌恶不是

McDermott 2016（Nature 535:547–550）：玻利维亚 Tsimane' 人群对协和与不协和和弦、
人声和声的**愉悦度评分相同**；城镇/城市居民有显著协和偏好但弱于美国人。
作者推论协和偏好「不太可能反映先天偏好或对谐波自然声的暴露」。
来源：<https://www.nature.com/articles/nature18635>

三个常被转述错的点：

1. **他们不是听不出差别**。同一批人在失谐/谐波辨别任务上 d′ ≈ 2.0，接近表现较差的西方被试。
2. **他们对声学粗糙度仍有西方式厌恶**。摘要明确写 "Western-like aesthetic responses to
   familiar sounds and *acoustic roughness*"。即：**粗糙度厌恶存在，协和偏好不存在**。
3. **失歌症研究给出同样结论**：对有无拍频反应正常，但无协和偏好。
   <https://doi.org/10.1073/pnas.1207989109>

反方意见（应一并记住）：Savage & Currie 认为 n = 5 个群体不足以支撑「非先天」。
<https://doi.org/10.31235/osf.io/964ut>

**对人声和声的意义**：不要指望「三度一定好听」——那是文化训练的结果；
但「半音摩擦刺耳」有跨文化的感官基础，所以 §6.2 那几条才跨风格成立。

## 8 人声特有的物理问题

### 8.1 颤音让两条人声永远在互相扫频

| 指标 | 数值 |
|---|---|
| 最佳古典唱法颤音率 | 5.0–5.16 Hz（女高 5.42 / 女中 4.62 / 男高 4.91 / 男中 5.11） |
| 独唱颤音幅度 | < 100 cents 峰峰 |
| 合唱时压到的幅度 | < 10 cents |

来源：<https://www.voicescience.org/lexicon/vibrato-rate/>、<https://www.voicescience.org/lexicon/vibrato-extent/>

含义：两个歌手各以 5–6 Hz、±50 cents 摆动，且**相位互不锁定**，
两轨之间的频率差在 0 到 ±100 cents 之间持续扫动 → 干涉图样不断移动。
这就是「合唱感 / 相位感」的来源。固定音高乐器（钢琴）没有这个机制。

### 8.2 共振峰重合

同一元音的两个声音，F1/F2 落在完全相同的频段（中性元音约 500/1500/2500 Hz；
/i/ 约 300/2100；/u/ 约 300/800），该频段被双方同时加强 → 该频段拍频最重。

### 8.3 谐波密度

人声谐波延伸到 4–5 kHz 且被共振峰强化，落在同一临界带内的部分音对远多于正弦类乐器
→ 粗糙度累积更快。

### 8.4 起音抖动

辅音、气口、portamento 让每个音的起始相位随机 → 同音叠加时相位关系不可控。

**推论**：人声和声比器乐和声更依赖「真实不同的演唱」，而不是「同一条轨复制+移调」。

## 9 制作实现：参数与工具

### 9.1 电平

| 效果档位 | 相对主唱 | 出处 |
|---|---|---|
| 听得见的和声 | −3 ～ −5 dB | Antares |
| 垫底但仍清晰 | −6 dB 起调（区间 −6～−10） | 厂商口径 |
| 明显在下面 | −6 ～ −12 dB | MasteringBOX |
| 只感觉到，听不清 | −12 ～ −20 dB | Music Guy Mixing |

来源：<https://www.antarestech.com/blog/how-to-build-backing-vocals-and-harmonies-that-actually-sit-in-the-mix>、
<https://www.masteringbox.com/learn/vocal-harmonies>、
<https://www.musicguymixing.com/panning-backing-vocals/>

**注意口径冲突**：Antares 两篇文章分别给「低 3–5 dB」和「低约 6 dB」，本文并列保留，
不做平均。这类数值只能当起点，按歌试。

### 9.2 声像

| 对象 | 摆位 |
|---|---|
| 单条和声 | 离中心约 10% |
| 成对和声 | 100L / 100R |
| doubles 主歌 | 20–40% L/R |
| doubles 副歌 | 50–70% L/R |
| pad 式 ooh/aah | 对称「钟面」铺开 |

**硬陷阱**：要硬 L/R 还想要宽度，每个声部**至少要录 4 次**（每侧 2 次）。
一条轨复制到左右只会变响，仍在中间。
来源：<https://www.soundonsound.com/techniques/crafting-perfect-pop-backing-vocals?page=2>、
<https://www.waves.com/double-tracking-vocals-different-approaches-for-a-richer-mix>

### 9.3 时间对齐

权威来源一致要求**对齐起音**，没有「整轨提前/滞后 X ms」的量化依据。
让和声退后的正确工具是电平、混响、短 delay，而不是把整条推后
——precedence effect 决定「先到的那一版决定定位」。
来源：<https://www.izotope.com/community/blog/background-vocals>、
<https://www.audient.com/tutorial/producing-vocal-layers-ad-libs-and-backing-vocals/>

### 9.4 梳状滤波与 detune

先说一个常见误传：

- **两条独立录制的 0 cents 同音轨不会梳状**——两次演唱的相位随机，是非相干相加，
  得到约 +3 dB 和自然厚度。
- **真正会梳状的是「同一条轨的拷贝」**：完全对齐等于 +6 dB，一旦有时间偏移 τ，
  就在 f = (2k+1)/(2τ) 处出现陷波。τ = 1 ms → 第一个陷波 500 Hz；τ = 10 ms → 50 Hz。
- **pitch-shifter 即使设 0 cents 也不等于无处理**：它有自己的分析窗和延迟，
  等效引入 τ 与相位旋转，拷贝路径天然带梳状。

工程规则（DPA）：

| 延迟 | 要求 |
|---|---|
| < 15 ms | 衰减 15 dB |
| < 20 ms | 衰减 20 dB |
| < 25 ms 且电平差 < 10 dB | 最明显的「染色区」 |

来源：<https://www.dpamicrophones.com/mic-university/audio-production/the-basics-about-comb-filtering-and-how-to-avoid-it/>

detune 数值：

- 行业口径 **±5–10 cents**（左右各一轨）
- 上限 10 cents 有实测支撑：专业听觉对旋律音准的容忍阈值约 **10 cents**，
  非音乐人约 **29 cents**（Larrouy-Maestri）
- 专业演奏者平均音准偏差实测 **4.9 cents**（SD 6.5，Kopiez 2003）

来源：<https://orbi.uliege.be/handle/2268/186233>、<https://doi.org/10.1525/mp.2003.20.4.383>

**cents 是非线性的**：同样 10 cents，在 200 Hz 是约 1.15 Hz 的拍频（缓慢流动），
在 1000 Hz 是约 5.8 Hz（快速颤动）。所以**低频声部可以给更大的 cents，高频声部要给更小的**。

### 9.5 formant

| 用途 | formant |
|---|---|
| 做和声（另一个歌手唱这个音高） | 保留随音高自然上移的校正 |
| 做 double（一点点错位） | 0.3–0.7 半音 |
| 感知阈值 | ±1 半音已「显著」 |

不保留 formant 的移调会「随音高带着共振峰走」：向上变薄变紧（chipmunk），向下变得「不合身地巨大」。
来源：<https://www.antarestech.com/blog/what-is-formant-shifting-the-hidden-vocal-effect-producers-use>

**移调超过约 5–7 个半音**时，即使 formant 校正也会开始像「同一个人被拉大/缩小」
——这时应改由真人补录或换八度。此阈值属经验值，`UNVERIFIED`。

### 9.6 EQ 与压缩

| 环节 | 起手 | 性质 |
|---|---|---|
| 低切（BV 专用） | ~150 Hz 低架/高通 | 厂商（SoS） |
| 低切（通用人声参考） | 90 Hz / 48 dB·oct | 厂商示范值（iZotope） |
| 2–5 kHz | 人耳最敏感 + 语音清晰度核心 | 厂商（iZotope） |
| 2–4 kHz 具体削减量（−2～−4 dB） | 方向正确，**无权威数值** | `UNVERIFIED` |
| 压缩位置 | 单轨轻、BV 总线重压 | 厂商（SoS / iZotope） |
| 侧链闪避 | 主唱做 key，主唱一唱 BV 降 **3 dB** | 厂商（SoS，明确数值） |
| 高频低通 | ~14 kHz 把和声推后 | 厂商（Audient） |

核心思路是 SoS 的 "bracket"：**强低切 + 略削顶 + 重压缩**，
用频段隔离而不是音量压低来解决主唱/和声争抢。

### 9.7 空间

- 所有和声层**共用一套 reverb bus**，否则不像同一房间
- 和声的 reverb 可以更大/更暗，把它推远；主唱用短亮 plate
- delay 返回不要放正中间，会堵住主唱
- reverb pre-delay 常见 30–40 ms 起
- 主歌短空间、副歌长空间；delay 用 1/8 或附点 1/8 作起点

来源：<https://www.soundonsound.com/techniques/vocal-production>、
<https://www.audio-issues.com/music-mixing/blending-backing-vocals/>

### 9.8 造和声的工具选型

| 工具 | 定位 | formant | 实时 |
|---|---|---|---|
| Melodyne | 离线、按音符编辑**已有录音** | 逐音符，精度最高 | ✗ |
| Auto-Tune Pro | 实时修音 + 逐音符 formant | 逐音符 | ✓ |
| Antares Harmony Engine | 从单轨**生成** 4 个和声声部 | 逐声部自动 | ✓ |
| Waves Harmony | 单轨生成最多 8 个声部 | 有 | ✓ |

选型一句话：修真实录音 → Melodyne；自然实时修音 → Auto-Tune（20–40 ms）；
「一个人的四部和声」→ Harmony Engine；更多声部/更宽 stack → Waves Harmony。

### 9.9 移调造和声的精度

Yüksel 2021 用 6 款插件在 ±1 半音、formant 校正开/关下测 12 名受试者的持续 /ɑ/：
最好的插件达到 **1 cent 音高精度**、formant 保持、可忽略的强度差。
来源：<https://doi.org/10.1044/2021_jslhr-21-00440>

这是**目前唯一有实测支撑的「透明移调」区间**。±3–5 半音可用、±7 半音开始像被拉大，
都属行业经验，`UNVERIFIED`。

## 10 和声与分轨：为什么「和声轨」分不出来

### 10.1 两遍法的原理

分轨模型学的是「人声 vs 伴奏」。当输入里已经没有伴奏时，
karaoke 模型的 `Instrumental` 输出就会退化成「主唱之外的人声」——也就是和声。
这条路由与实测见 [`../10-separation-routing.md`](../10-separation-routing.md)。

实测代价：主唱保真 73%、和声回收仅 24%。**主唱轨可用，和声轨只能当参考。**

### 10.2 本机实测：分离出来的「和声」可能根本不是和声

对《还是你的笑容最可爱》的 `人声.flac` 跑 karaoke 模型，得到的 backing 轨：

| 指标 | 结果 | 含义 |
|---|---|---|
| 两轨音程中位数 | **−0.04 半音** | 同一音高，不是三度/五度 |
| backing 的 side/mid | **0.430** | 极宽，像双声道叠录 |
| 逐段能量比（16–32 s / 144–160 s） | 0.12 / 64.8 | 两轨在不同段落轮流占优 |

**结论：这是三位歌手接力唱，没有并行的和声层。**
karaoke 模型把「换人唱的段落」判成了 backing，因为音色变了。

这条实测很重要：

1. **「分离出和声」和「这首有和声」是两件事**，模型不会告诉你素材里本来没有。
2. 判定依据不能只看「有没有第二轨」，要看**音程分布**和**能量是否交替**。
3. 用户想要的「降几个半音做和声」在这个素材上属于**合成**，不是分离。

### 10.3 判定素材里到底有没有和声

| 检查 | 有并行和声 | 接力唱 |
|---|---|---|
| 两轨音程中位数 | 稳定在 3/4/7/8/9 半音附近 | 集中在 0 附近 |
| 音程标准差 | 小（跟和弦走） | 大（换人时跳） |
| 两轨能量 | 同时存在，比例稳定 | 交替，某段接近 0 |
| side/mid | 中等 | 异常高（换人导致声像跳变） |

## 11 决策流程

```
要加和声
├─ 素材里已有多条并行人声？
│   ├─ 是 → 先分轨（vocals → karaoke backing），再判断是主唱/和声还是接力唱（§10.3）
│   └─ 否 → 需要合成或重录
├─ 要几条？
│   ├─ 1 条 → 按 §2 五步法选三度/六度
│   ├─ 3 条 → §4.1 选配置
│   └─ 4 条 → SATB 排布 + §5 规则体检
├─ 用固定音程还是按和弦？
│   └─ 永远按和弦（§1）
├─ 音域够不够？
│   └─ 不够 → 八度折叠（§2.4），不要改音程性质
└─ 混音 → §9 参数
```

## 12 写完一段和声后的自查清单

按「先硬后软」排序，前 6 条是硬错误。

1. **平行五/八度**：逐对声部扫相邻和弦，同一对声部是否连续 P5 / P8 / P1（含十二度、十五度）？
2. **反向五/八度**：是否用八度位移「修补」了平行？
3. **不等五度**：低声部是否出现 d5→P5？（P5→d5 允许）
4. **隐伏五/八度**：外声部同向、终点为 P5/P8、且高音部跳进三度以上——四条同时满足才算错。
5. **声部超越**：某声部的新音是否越过对位声部的**前一个**音？
6. **声部交叉**：同一和弦内低音部是否高于高音部？
7. **与主旋律的半音碰撞**：有没有小二度/小九度？和声线穿过主旋律时有没有同音？
8. **音域**：是否落在各声部常用音域内？Tenor 记谱是否漏了 8vb？
9. **间距**：S−A ≤ 12、A−T ≤ 12 半音；T−B 明显更宽但不离谱（口径见 §4.3）。
10. **重复音**：三音/导音/七音是否被重复？
11. **倾向音**：`ti` 在外声部是否上行到 `do`？内声部是否只做 `ti→sol` 的受挫解决？
12. **功能不协和**：T/Tx 的 7、5（有 6 时）；S 的 3、1（有 2 时）；D 的 4、6 —— 是否下行级进解决？
13. **六四合法性**：每个 6/4 能否归入终止/经过/持续/琶音四类？
14. **低音区**：最低声部低于 C3 时是否还在用三度密贴？
15. **混音**：电平/声像/低切/侧链是否按 §9 落地？

## 13 未验证与边界

| 项 | 状态 | 原因 |
|---|---|---|
| 「和声轨减 2–4 kHz」的具体衰减量 | `UNVERIFIED` | 无权威数值，只有方向 |
| pitch-shift 在 ±N 半音内不失真的 N | `UNVERIFIED` | 只有 ±1 半音有实测 |
| 「和声比主唱提前/滞后 X ms」 | `UNVERIFIED` | 权威来源只要求「对齐」 |
| 压缩比/增益衰减的统一标准 | `UNVERIFIED` | 厂商只写「可以很狠」 |
| 「±5–7 半音后开始像被拉大」 | `UNVERIFIED` | 行业经验，无实验 |
| 本页任何和声参数的**听感验收** | `NOT_RUN` | 未在 DAW 里实听 |
| 本机对真实和声素材的分离效果 | `NOT_RUN` | 手头素材是接力唱，无并行和声层 |

**边界**：

- 本技能不做 DAW 控制，也不生成音频。要真出声音走 `scripts/sep/separate.py`（分轨）
  或 `scripts/audio/audio_cli.py`（文件级切/拼），和声本身要在 DAW 或插件里做。
- 本页的 dB / 声像 / HPF 数值都是**起点值**，不同来源差异很大，必须按歌试。

## 14 来源

### 14.1 本地原文（行号为当前副本）

| 内容 | 文件 | 行 |
|---|---|---|
| 和声协和/不协和，P4 属不协和 | [`intervals.md`](../upstream/openmusictheory/intervals.md) | 125–141 |
| 倾向音 `ti`/`le`、受挫导音 | [`tendencyTonesFunctionalDissonances.md`](../upstream/openmusictheory/tendencyTonesFunctionalDissonances.md) | 12、16、21 |
| 功能不协和表 + 必须下行级进 | 同上 | 34–36、42、46 |
| 平行五/八度（含复合） | [`firstSpecies.md`](../upstream/openmusictheory/firstSpecies.md) | 45 |
| 声部交叉 / 超越 | 同上 | 32、34 |
| 重复音规则 | [`bassoContinuo.md`](../upstream/openmusictheory/bassoContinuo.md) | 18–21 |
| 终止六四（6/4–5/3、双倍低音） | [`cadenceTypes.md`](../upstream/openmusictheory/cadenceTypes.md) | 31 |
| 流行和弦几乎全为原位 | [`popRockHarmony.md`](../upstream/openmusictheory/popRockHarmony.md) | 8 |
| 功能分组 T/S/D | [`harmonicFunctions.md`](../upstream/openmusictheory/harmonicFunctions.md) | 全文 |

### 14.2 外部来源

- Splice，人声和声的 anchor/filler 流程与逐音示例：<https://splice.com/blog/how-to-create-vocal-harmonies/>
- Recording Magazine，平行三度不看和弦的问题：<https://www.recordingmag.com/resources/recording-info/mics-miking/recording-background-vocals/>
- School of Composition，四部写作与平行五度：<https://www.schoolofcomposition.com/beginners-guide-to-4-part-harmony/>、<https://www.schoolofcomposition.com/whats-wrong-with-parallel-fifths/>
- Puget Sound，平行五/八度与重复音规则：<https://musictheory.pugetsound.edu/mt21c/ObjectionableParallels.html>、<https://musictheory.pugetsound.edu/mt21c/SummaryOfDoublingRules.html>
- IntMus，声部进行错误与「下宽上窄」：<https://intmus.github.io/inttheory19-20/06-intro-harmonic/c1-voiceleadingerrors.html>
- Berklee，声部进行四条原则：<https://online.berklee.edu/takenote/voice-leading-paradigms-for-harmony-in-music-composition/>
- Sethares，协和与粗糙度模型：<https://sethares.engr.wisc.edu/consemi.html>
- McDermott 2016，Nature：<https://www.nature.com/articles/nature18635>
- Eerola & Lahdelma 2022，音区对协和度的影响：<https://link.springer.com/article/10.3758/s13423-021-02033-5>
- Nix 2016 / Sundberg，颤音率与幅度：<https://www.voicescience.org/lexicon/vibrato-rate/>、<https://www.voicescience.org/lexicon/vibrato-extent/>
- Sound on Sound，BV 的 bracket EQ、侧链 3 dB、硬 L/R 需 4 次录音：<https://www.soundonsound.com/techniques/crafting-perfect-pop-backing-vocals>
- iZotope，和声 EQ/压缩/摆位：<https://www.izotope.com/community/blog/tips-for-mixing-vocal-harmonies>
- Antares，和声电平、formant、工具对比：<https://www.antarestech.com/blog/how-to-build-backing-vocals-and-harmonies-that-actually-sit-in-the-mix>、<https://www.antarestech.com/blog/double-tracking-vs-harmony-layers>
- DPA，梳状滤波工程规则：<https://www.dpamicrophones.com/mic-university/audio-production/the-basics-about-comb-filtering-and-how-to-avoid-it/>
- Waves，double tracking 与假双轨：<https://www.waves.com/double-tracking-vocals-different-approaches-for-a-richer-mix>
- Yüksel 2021，移调精度实测：<https://doi.org/10.1044/2021_jslhr-21-00440>
- Larrouy-Maestri，音准容忍阈值：<https://orbi.uliege.be/handle/2268/186233>
