# Cubase 13 混音/母带知识（claude-toolkit）

> 完整原文：`references/mixing/cubase-13-mixing.md`；上游：`references/upstream/claude-toolkit/skills/cubase-13/`。

## 1. 混音位置

- **MixConsole**（F3；Alt/Opt-F3 在项目窗口内打开）：完整混音台；左侧控制可见通道、mix history、MixConsole snapshots。
- **Channel tab**（13 新增）：项目窗口左侧的紧凑单通道混音。
- **Channel Settings**（“e”按钮）：单通道完整条、插入、发送。

## 2. 路由

| 工具 | 用途 |
|---|---|
| Group channels | 汇总轨道（鼓、和声）一起处理 |
| FX channels | 共享 send 效果（混响、延迟） |
| VCA faders | 一起控制多个通道电平，不汇总音频 |
| Side-chains | 把一路送入插件侧链（ducking、keyed gate） |
| Direct Routing | 一个通道送到多个输出并切换（stems/不同版本） |
| Control Room | 独立监听路径（cue、音箱切换、talkback） |

13 起音频/组/FX 轨可在创建后切换 mono/stereo。

## 3. 13 的 stock 插件

- **VocalChain**：清理、染色、常见人声效果一体。
- **VoxComp**：自适应人声压缩。
- **Black Valve**：电子管压缩。
- **EQ-P1A**：复古电子管 EQ（架/高峰）。
- **EQ-M5**：复古电子管中频 EQ。
- **Vocoder**（回归）、**Frequency 2**（可调增益范围）。
- 长期主力：Frequency 2、Channel Strip、Squasher、MultibandCompressor、Imager、REVERence、REVelation、SuperVision。

## 4. 计量/响度

- 主表：多通道 true-peak。
- Loudness meter：EBU R 128（integrated/short-term/momentary/LRA）。
- 表尺：Digital、DIN、EBU、British、Nordic、K-20/14/12。
- 目标：广播 −23 LUFS；流媒体约 −14 LUFS；true peak 约 −1 dBTP。

## 5. 导出

`File > Export > Audio Mixdown`：

- Channel Selection：Single / Multiple（stems）。
- 文件位置/命名（可用通道名属性）、格式/采样率/位深、范围（locators/cycle markers）、Realtime Export、导出时禁用外部 MIDI 输入。
- Export Queue：不同设置排队一次导出。

## 6. 省 CPU

- **Freeze**：渲染乐器/插入到临时文件并卸载。
- **Render in Place**：打印轨道/范围到新音频轨；可选 Dry/Channel Settings/Complete Signal Path/Complete + Master FX；设置 tail 与源轨处理（keep/mute/disable/remove）。

## 7. 母带链

1. 校正 EQ（Frequency 2，必要时线性相位）。
2. 轻胶水压缩或多段控制。
3. 立体声（Imager，少量）。
4. True-peak limiter（ceiling 自定）。
5. 看整首 integrated loudness，不只看副歌。
6. 项目采样率导出 24-bit/32-bit float；MP3/16-bit+dither 作为单独队列任务。

## 8. 与 Studio One 的迁移

- 路由概念对应：Group→Bus、FX→FX Channel、VCA→VCA、Side-chain→侧链、Direct Routing→多输出。
- 响度目标相同；Cubase 的 loudness meter 可直接对照。
- 母带链顺序可平移到 Studio One 的 Pro EQ/Compressor/Limiter。
