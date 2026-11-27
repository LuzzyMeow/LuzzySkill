# Motion Design 混音/母带知识

> 完整原文：`references/mixing/motion-design-mixing.md`；上游仓库：`references/upstream/motion-design/`。
> 适用：视频/动效/短片音频；也可作为“可测量混音”的通用方法。

## 1. 核心思想

- **你听不到，所以混音是一组可测量的决策。** 每条规则尽量落到可计算的数字。
- 每个声音拥有四件事：电平、频率归属、立体声位置、时间位置。
- 重叠=掩蔽；先用频率/时间解决，再用电平。
- 混音平衡分轨；母带处理成品立体声。不要用母带限制器修平衡。

## 2. 工作流

1. 每个角色导出独立 stem，同采样率/起点/长度。
2. 32-bit float / 48 kHz 工作；持续声按 LUFS 归一，打击声按峰值归一。
3. 按角色表设平衡：主角 → 低频 → 其他。
4. 频率归位 → 立体声 → 空间（共享 send）→ 分组/胶水。
5. 用 `mix_report.py` 测量；最多 5 轮；母带后 `check_delivery.py`。
6. 混音总线峰值约 −6 dBFS 或更低。

## 3. 电平预算（相对主角 0 dB）

| 角色 | 频率归属 | 相对主角 | 立体声 |
|---|---|---|---|
| Lead/Vocal/Hook | 200 Hz–5 kHz | 0 | 中 |
| Kick | 40–100 Hz + 2–5 kHz | −3 到 0 | 中 |
| Bass | 40–250 Hz | −3 到 −1 | 中；<120 Hz 单声道 |
| Snare/Clap | 150–250 Hz + 2–5 kHz | −4 到 −1 | 中；混响宽 |
| Chords/Keys/Guitar | 150 Hz–4 kHz | −8 到 −4 | 中等 |
| Arp/Pluck | 500 Hz–6 kHz | −8 到 −5 | 左右 |
| Pads/Strings | 200 Hz–8 kHz | −14 到 −8 | 宽 |
| Hats/Top | 6–16 kHz | −14 到 −8 | ±20–50% |
| SFX/Riser | 宽带 | 峰值 −10 到 −4 | 跟随画面 |
| Reverb/Delay | 跟随 send | 尾音可感不抢 | 宽 |

语音是主角时，音乐床低于语音 12–18 LU。

## 4. 频率/立体声/时间

- 一个频段同一时刻只有一个主人；200–500 Hz 与 2–4 kHz 是战场。
- 高通起点：人声/lead 80–120 Hz；吉他/和弦 100–200 Hz；pad 150–250 Hz；hats 300–500 Hz。
- Kick/Bass：不同分工 + 侧链 3–6 dB（attack 1–5 ms，release 80–150 ms）。
- 先切后提；宽切 2–4 dB；窄切只对共振。
- <120 Hz correlation >0.9；单声道折叠损失 ≤4 dB。
- 安排“不演奏”的时间；3–4 个持续声部以上先考虑静音一个。

## 5. 段落响度

- short-term LUFS 在目标 ±1.5 LU；intro/outro/breakdown 可 ±3 LU。
- 段落变化 >2 LU 除非设计。
- LRA 音乐 3–6 LU。
- 密度导致的响度变化，在分轨/段落用 trim 修，不要总线硬压。

## 6. 语音下音乐

- 语音在平台目标；音乐床低于语音 12–18 LU。
- duck 6–10 dB，attack 50–150 ms，release 300–800 ms。
- 1–4 kHz 做 2–4 dB 宽 dip。

## 7. 母带

1. 输入峰值 ≤ −6 dBFS、左右平衡、单声道安全、无削波/DC。
2. 校正 EQ：20–30 Hz 高通；≤2 dB 宽调整。
3. 胶水压缩：1.5–2:1，慢 attack，≤2 dB GR。
4. 真峰值限制：−1 dBTP（低码率 −2），4× 过采样。
5. 响度：ffmpeg `loudnorm` 两遍 + `linear=true`。
6. 检查 GR >3 dB、PLR <8–9 dB、最终文件重测。

## 8. 工具

- `pedalboard`：EQ/压缩/限制/滤波/混响，可脚本化。
- `ffmpeg ebur128/loudnorm/astats`：测量。
- `pyloudnorm`、`librosa`：分析。
- `matchering`：参考匹配（第二意见）。
- `mix_report.py`：需要 ffmpeg/numpy/scipy。
- `check_delivery.py`：最终视频交付检查。

## 9. 报告

说明：每段主角是谁、发现哪些冲突、如何解决、哪些测了但无法靠耳朵判断。
