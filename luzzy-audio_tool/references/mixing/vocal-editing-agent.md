# 人声调音与节奏修复：Agent 工作流

> 用途：给混音/DAW agent 的可执行决策流程，覆盖一般人声音准修复、Melodyne 音高编辑、一般人声节奏修复与 Melodyne 时值编辑。
> 依据：厂商文档、项目手册与专业教程的交叉整理；本文件是原创摘要，不复制上游原文。核验日期：2026-11-14。
> 限制：这是知识指导，不代表当前会话已安装 Melodyne、已连接 DAW 或已修改音频。无明确 GUI/API 控制能力时，只给用户可照做的步骤，不声称代为操作。

## 1. 路由与判断目标

- 泛问「怎么给人声调音/修节奏」：读本文件，再按软件到对应官方手册。
- 问 Melodyne 具体工具：读本文件第 4、6 节及相应 Celemony Help Center 页面；先核对 Melodyne 版本、edition、宿主、ARA/插件/独立模式。
- 问 REAPER、Logic、Ardour 或 Audacity：本文件讲通用方法，具体按钮和功能以对应版本手册为准。
- 先确定目标属于哪一种：自然修正、明显现代音高效果，或节奏/咬字编辑；不要默认“全音符吸附到网格”。
- 若问题来自演唱/编曲/录音本身，先判断换 take、重录、修编曲是否比强处理更合适。

## 2. 开始前的事实与安全门

1. 确认源文件、采样率、主唱/叠唱/和声、歌曲调性与速度图、参考节奏（鼓、伴奏、click 或用户指定目标）、意图和需保留的表达。
2. 调音前先保留原始轨/工程版本；comp 与编辑在可回退副本上进行。不要覆盖唯一原件。
3. 检查素材是否适合工具：Melodyne 的 Melodic 算法面向单声部/独唱；严重混响、延迟或重叠声可能被误识别为复音。尽可能用干声或不含时间变化效果的源；效果印入源后需告知风险。
4. 确认调性/和弦目标，特别是转调、借用和弦、蓝调音、滑音、装饰音、非十二平均律或非标准调弦。自动“识别 key”只是候选，不是目标音高的证明。
5. 用户未说明风格时，默认低强度、保留原演绎，不把音准或时间指标当作审美验收。自然修正、硬修正和创意变调要分开说明。
6. 先修 comp、明显剪辑/噪声、句间增益和 fades，再做时值与音准；主唱定稿后再编辑 doubles、叠唱和和声。若特定工程因 ARA/工作流需调整顺序，应保留 comp 和备份原则。

## 3. 一般人声音准修复

### 决策

- **单音、少量跑音、自然目标**：逐句/逐音手动修正；整体表现良好时只动明显破坏旋律或和弦的音。
- **大段偏差、需要速度**：自动/宏处理可作初稿，先确认音阶和参考和弦，再逐个回听错判、滑音、转音、句尾和弱起。
- **明确的机器人/强效果**：先问清目标音阶与速度/力度；强制吸附、短 retune 速度是创意选择，不应冒充透明修复。
- 若现有源只是立体声混音或多声部相互重叠，说明检测/分离限制；不要将单声部音高算法直接用于整首混音。

### 操作顺序

1. 在无混响/延迟的干声上听原版，记录哪些音真正影响旋律或和弦。单独听和伴奏中听都要检查；不要仅凭 blob/音高曲线做决定。
2. 验证音名、八度、调性、和弦与特殊音；确认分析器没有把辅音、气声、滑音起始或泛音误判成目标音。
3. 逐音调整稳定元音/感知音高中心。辅音、爆破音、气声、音头、句尾滑落和连接音不应一概拉到等音律中心。
4. 演唱中的快颤音、颤音深度变化、滑音、倚音和情绪性落音优先保留；慢速、无意的漂移才考虑减弱。避免把 pitch center、modulation 和 drift 一起清零。
5. 处理转音/连续滑音时先确认音符分段正确；必要时修正 note assignment/separation，再做 pitch edits，避免自动检测把一段音当成单音或反过来。
6. 每次批量处理后用短循环 A/B 原版与处理版，音量匹配；检查音准、共振/音色、瞬态、尾音、辅音、伪影和情绪。若修正版更准但听感更差，降低处理量或换 take。
7. 叠唱分别评估，不要为获得可视化整齐而让所有声部完全同音高轨迹；完整叠入混音后再检查拍频、相位感、音色变薄或声像漂移。

## 4. Melodyne 音准修复

### 预检

1. 选 Melodyne 与宿主兼容的 ARA/插件/独立工作方式；确认音频已正确载入/transfer，DAW 播放位置和调性上下文可核对。
2. 选对算法。Melodic 通常适合独唱/单声部；相邻和弦、混响尾巴或叠唱造成复音时先判断素材，而不是盲目接受自动分析。
3. 尽早决定算法并先看检测结果。Celemony 文档提示，切换算法会重新解释素材，已有编辑可能丢失；先复制/保存，再试其他算法。
4. 逐段检查音符识别、音高曲线、音符分离与齿音标记。用 Note Assignment/分离工具修错判；切分应服务于演唱音符/转音，不为追求图形整洁而过度切碎。

### 修音

1. 先校对 Scale/Chord/Reference pitch。确认不是把自然音、蓝调音、经过音或和弦外表达音误吸到最近音阶音。
2. Correct Pitch Macro 可作为初步建议：小段选择、降低强度试听，然后手工复核；宏处理过的音符仍可进一步编辑。没有选中音符时，工具可能对所有音生效，操作前检查选择范围。
3. Pitch Tool 改的是 note pitch center；可自由拖动，也可设半音、音阶或和弦吸附。先以听感确定正确音，再调整偏差，不能只看偏差数值或 blob 中心。
4. Pitch Modulation 表示较快、常有意的波动（如 vibrato/trill）；Pitch Drift 表示较慢、往往无意的音高漂移。分别听再处理。减至 0 会拉直曲线；双击可在原始与无变化之间切换。自然人声不应自动把二者都清零。
5. 软分离保留相邻音之间的连接/过渡，硬分离使音符独立但可能出现空隙、重叠或失去连贯过渡。按目标选分离类型，修完听边界与连接音。
6. Melodyne 对 Melodic 算法识别的 sibilants 会特殊处理；仍需试听 s、sh、t、k、吸气等边界是否被切断、挪位或听感异常。
7. Formant、音量和音高是不同维度。音色变化明显时先 A/B；不要把移调当作 pitch-center 修正，也不要未经要求改变歌者音色。

## 5. 一般人声节奏修复

### 先判断哪里需要改

- 明确 BPM、拍号、是否变速/自由速度、主唱所依附的 groove，以及需要对齐的对象。鼓和量化网格不是唯一正确的时间参考。
- 分三层听：**乐句/段落**（整句早晚、呼吸、停顿）、**音节/音符**（词首、重音、时值）、**音符内部**（辅音到元音、滑音、音头速度）。优先修影响清晰度、groove 或歌词可懂度的错误。
- 先修明显整句/comp 边界，再细修音节；不可把每个波形瞬态当成演唱起点。弱拍提前/滞后、辅音先于元音、呼吸余量可能是表演的一部分。

### 一般流程

1. 以主唱的意图为准，确定参考轨。先修整句的相对早晚，再处理个别词/音节；整句微移常比逐字量化更自然。
2. 观察词首辅音与元音核心、重音、连读、呼吸和尾音。比较同一句的音乐关系，不只看 waveform 对齐。
3. 只修明显失误，保留自然 groove；有网格时从部分量化/少量移动开始，逐句试听，不设通用的 100% 吸附值。
4. 对剪辑移动/拉伸后检查词间衔接、辅音、气口、尾音、click/pop 与背景噪声；在合适的词间空隙用 fades/crossfades。
5. 对 doubles/和声可参考 lead，但需单独保留辅音、尾音和演唱差异；只在合成后确有散乱时再修，避免完全重叠导致 phasing/梳状感。
6. 在干声和全混中分别 A/B，低音量检查清晰度与情绪；修复后若听到口吃、拖尾、相位、爆音、变速/变调、音节断裂，撤回或换 take。

## 6. Melodyne 节奏修复

1. **确认速度映射**：先在 DAW 设置正确 BPM/拍号/tempo map；变速歌曲不要以固定网格盲修。确认 Melodyne 与 DAW 同步，必要时按对应版本的官方流程处理 tempo detection。
2. **校正识别**：显示 intended notes/beat 并试听。Melodyne 的目标拍是分析建议，可能落到前/后一个拍点；错了先改分配/参考，再执行量化。
3. **批量初修**：Quantize Time Macro 选择正确网格和 Groove Reference（Auto 使用分析出的目标；Track 用参考轨/实例，具体 edition 可能不同）。Intensity 决定朝目标移动的比例；从小幅度开始，逐句检查，不假设“100% = 最好”。
4. **人工微调**：Timing Tool 可改音符位置、开头与长度；按住 Alt 临时绕过网格。双击音符会对齐 Melodyne 估算的 intended note，不等同于固定 1/8 或 1/16 网格。
5. **理解软/硬分离**：Melodic 算法的软分离会联动相邻时值以避免空隙/重叠；中点拖动有时只伸缩音符前沿，不是移动整音。需要独立移动时，确认是否要硬分离，并回听分离处的连接、空隙、重叠与过渡。
6. **修相邻字**：官方训练材料的“+1 规则”：若要移动一个 blob，通常同时选择它和后一个 blob，再从第一个 blob 中间拖动，使后续音符保持位置并调整相邻长度。编辑前后试听完整词组；不要把规则机械用于不符合的分段/韵律。
7. **音符内部节奏**：Time Handles 用于改变音符内部某一阶段快慢而整体长度不变；Attack Speed 改早期音头发展速度、其余部分相应变化，不移动感知起点/结尾。只有 phrasing/音头确有问题时才动，并按版本、算法确认工具可用。
8. **特殊音节复核**：Melodic 算法会尝试分辨齿音/气声与有音高部分，量化以 musical starting point 为目标。仍须检查爆破音、词首辅音、气口是否被误推，以及元音是否准时。
9. **多轨参考**：如用 lead 作 doubles/和声参考，先完成并批准 lead；引用目标要符合发声意图，不必让每个辅音和尾音完全重合。跨轨量化能力按 edition/DAW 模式核对。

## 7. 交付检查与报告

- **原版可恢复**：原始媒体和未编辑 comp 保留；交付轨/打印版名称、编辑范围和工具版本明确。
- **主观听检**：逐句原版/处理版 A/B，独奏及混音语境；重点听音准、音色/共振、音头/辅音、呼吸、滑音/颤音、连接、节奏 groove 与伪影。未实际听就标 `NOT_RUN`，不要声称听感通过。
- **技术检查**：检查裁切/淡化/交叉淡化、边界 click/pop、相位、声道/文件时长/采样率；若渲染了文件，按本技能通用文件工作流 probe 并回读结果。
- **agent 报告**：列出目标（自然/效果）、参考调性/节奏、修复范围、使用算法/主要处理、保留的表演细节、回退点、版本限制与未验证项；把建议、实际操作和回读证据分开写。
- **停止条件**：歌词或表达变了、辅音失真、音色变薄、相位明显、节奏变僵、修改难以稳定回退，或来源/目标尚未确认时停止并说明，不要继续批量处理。

## 8. 资料与版本边界

### 官方文档与教程

- [Celemony Melodyne 5：Audio characteristics and algorithms](https://helpcenter.celemony.com/M5/doc/melodyneEssential5/en/M5tour_AudioAlgorithms?env=standAlone) — 检测、Melodic 算法、单声部及干声条件。
- [Celemony Melodyne 5：Correct Pitch Macro](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_MacroPitch?env=standAlone) — 音高中心、音阶/和弦吸附、批量宏。
- [Celemony Melodyne 5：Pitch Tool](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_ToolPitch_2?env=standAlone) — note center、网格、音符过渡和手工编辑。
- [Celemony Melodyne 5：Pitch modulation and drift](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_ToolModulationDrift_2?env=standAlone) — 快速调制与慢速漂移的工具语义及重置。
- [Celemony Melodyne 5：Note separation tools](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_ToolSeparations_2?env=standAlone) — 软/硬分离与连接。
- [Celemony Melodyne 5：Timing Tool](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_ToolTiming_2?env=standAlone) — 音符位置、长度、网格与 intended note。
- [Celemony Melodyne 5：Quantize Time Macro](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_MacroTiming?env=standAlone) — groove reference、目标拍与强度。
- [Celemony Melodyne 5：Time Handles and Attack Speed](https://helpcenter.celemony.com/M5/doc/melodyneStudio5/en/M5tour_ToolTimeHandlesAttackSpeed_2?env=standAlone) — 内部时间发展与音头速度。
- [Celemony training：Timing, the beginning of words](https://helpcenter.celemony.com/M5/doc/melodyneStudio5Training/en/HC2-Training_R3T7_Timing_Wortanfaenge_M5?env=standAlone) — 主唱词首细调与“+1 规则”。
- [Celemony training：Pitch Drift](https://helpcenter.celemony.com/M5/doc/melodyneStudio5Training/en/HC2-Training_R3T4_Pitch_Drift_M5?env=standAlone) — 漂移处理演示。
- [Celemony Melodyne 5 editions](https://www.celemony.com/en/melodyne/melodyne-5-editions) — edition 能力差异入口；不得把 Studio 功能外推到 Essential/Assistant。
- [iZotope: Vocal Editing 101](https://www.izotope.com/community/blog/vocal-editing-101) — comp、增益、时间与 phrasing、fades、consolidate、调音、de-ess 的编辑顺序。
- [iZotope: The fundamentals of vocal pitch correction](https://www.izotope.com/community/blog/the-fundamentals-of-vocal-pitch-correction) — 自动/逐音、自然修复与创意用途。
- [iZotope: 3 ways to use pitch correction for vocals](https://www.izotope.com/community/blog/ways-to-use-pitch-correction-for-vocals) — Nectar/VocalSynth/Melodyne 工作方式对比。

### 专业教程、Wiki 与开源 DAW 文档

- [Sound On Sound: Pitch-Correcting Vocals With Melodyne](https://www.soundonsound.com/techniques/pitch-correcting-vocals-melodyne) — 逐音判断、曲线/转音、自然度、时值和分层检查；为 2013 年教程，工具界面可能已变。
- [REAPER Accessibility Wiki: ReaEffects guide](https://reaperaccessibility.com/wiki/ReaEffects_guide) — 社区整理的 REAPER 插件指南，含 ReaTune 手动/自动模式；具体参数以当前 REAPER 版本与随附文档为准。
- [Ardour Manual: Stretching](https://manual.ardour.org/editing/editing-regions-and-selections/stretching/) — 开源 DAW 的区域级时间伸缩及音频类型/算法选择；不是逐音音高编辑教程。
- [Audacity Manual: Change Speed and Pitch](https://manual.audacityteam.org/man/change_speed.html) — Audacity 的速度/音高及 tempo/stretch 区别；不等同于带旋律音符检测的 Melodyne 工作流。
- [Logic Pro User Guide: Edit pitch and timing with Flex Pitch](https://support.apple.com/en-kg/guide/logicpro/lgcpc53e6bef/mac) — Logic Pro 版本专属功能入口；细节以对应版本在线手册为准。
- [Research: Toward Expressive Singing Voice Correction](https://arxiv.org/abs/2010.12196) — 研究指出客观音高指标不必然等同主观感知质量；用于支持“听检不可省略”，不作为插件操作手册。

### 使用边界

- Celemony 链接对应 Melodyne 5 Help Center；不同版本、edition、ARA/standalone/插件宿主的界面、算法与可用工具可能不同。先读实际版本与官方对应页面。
- iZotope 两篇音准文章介绍 Nectar/VocalSynth/Melodyne 的不同处理范式；不要把自动 tuner 的 speed/strength 控件映射成 Melodyne 参数。
- REAPER Accessibility Wiki 是社区文档，不是 Cockos 当前正式手册；Audacity/Ardour/Logic 文档只用于对应 DAW 的功能边界和替代工作流。
- 不把任何来源的百分比当作跨风格硬指标；强度需结合目标、演唱方式与试听决定。
