# Claude Music Skills（7 个技能）

> 完整原文：`references/upstream/claude-music-skills/skills/`；研究笔记：`references/upstream/claude-music-skills/research/notes/`。
> 来源：ibrokhimel/claude-music-skills。面向 FL Studio 21 + `fl-studio-mcp`，非 FL 内容可用于任意 DAW。

## 1. 技能总表

| 技能 | 作用 | 触发 |
|---|---|---|
| `music-theory-core` | 枢纽：理论表、约 40 个流派卡、FL 交付流程 | 任何 beat 制作请求 |
| `music-chords-voicing` | 25 个进行 + MIDI 声部 + 情绪→进行 | 和弦、进行、声部 |
| `music-melody-hooks` | 旋律形状、动机发展、hook、实例 | 旋律、hook、副歌 |
| `music-drums-groove` | 鼓角色、力度、swing、约 28 流派 step grid | 鼓、groove、节奏 |
| `music-bass-808` | 低音选音、808 调音、滑音、FL Mono/Porta | 808、bass、低频 |
| `music-arrangement` | 乐器角色、频段、曲式、build/drop | 编曲、结构 |
| `music-mix-master` | 增益分级、EQ、压缩/侧链、声像、混响时间、响度 | 混音、母带、平衡 |

## 2. `music-mix-master` 核心（完整原文见 `claude-music-mix-master.md`）

### 2.1 七条原则

1. **先增益分级**：模拟插件期望 −18 到 −12 dBFS；每插入平均 −18，峰值 −12 到 −6；总线约 −6。
2. **先推子/声像，后处理**：静态平衡暴露真正需要 EQ/压缩的地方。
3. **每个元素一条 lane**：高通、Kick/808 谁拥有 sub、先切后提。
4. **Sub 单声道居中**：Kick/808/Snare/Lead 居中；宽度在 100–150 Hz 以上。
5. **空间来自 send，按 tempo 定时**：`60000/BPM`；混响/延迟 100% wet。
6. **响度是交付设置**：Spotify/YouTube −14，Apple −16；不要用响度当质量。
7. **先测量再相信耳朵**：FL 表是 sample peak，API 不能读 LUFS。

### 2.2 默认轨道映射

| Insert | 名称 | Pan | 路由 |
|---|---|---|---|
| 1 | Kick | 0 | Drums bus |
| 2 | 808 | 0 | Master（不进 drum bus） |
| 3 | Snare/Clap | 0 | Drums bus |
| 4 | Hats | −0.15 | Drums bus |
| 5 | Open hat/Ride | +0.25 | Drums bus |
| 6 | Perc | ±0.30 | Drums bus |
| 7 | Lead/Melody | 0 | Music bus |
| 8 | Chords/Pad | 0 | Music bus |
| 9 | Counter/Arp | ±0.30 | Music bus |
| 10 | Vocal | 0 | Vocal bus |
| 20-22 | Drums/Music/Vocal bus | 0 | Master |
| 23-25 | Verb Short/Long、Delay | 0 | Master |

### 2.3 静态平衡起手

Kick/808（互相让位）→ Snare/Clap → Lead/Vocal → 音乐床 → Hats/Perc/FX。

| 元素 | 插入峰值 |
|---|---|
| Kick（锚） | −10 到 −8 |
| 808/Bass | −10 到 −8 |
| Snare/Clap | −12 到 −10 |
| Lead/Vocal | −14 到 −10 |
| Chords/Pads | −18 到 −14 |
| Hats | −20 到 −14 |
| Perc/FX | −22 到 −16 |
| Master（未处理） | 约 −6 |

### 2.4 EQ 起手

| 元素 | 高通 | 典型动作 |
|---|---|---|
| Kick | 无/25–30 Hz | 60–100 punch；切 200–500 box；2–5 kHz click |
| 808 | 无/25–30 Hz | 拥有 40–60；不侧链时在 kick 基频 2–4 dB notch |
| Snare/Clap | 80–100 Hz | 150–250 body；400–700 窄切 ring；2–4 kHz crack |
| Hats | 200–400 Hz | 3–7 kHz 轻压 |
| Lead/Keys/Pads | 100–200 Hz | pad 在 1–4 kHz 给 lead 让 2–4 dB |
| Vocal | 80–150 Hz | 500–1.2k 鼻音切；5–8k 刺切；10k+ air |
| Reverb/Delay | 200–400 Hz | 低通 6–10 kHz |

### 2.5 压缩/侧链

| 用途 | 设置 |
|---|---|
| Kick | 4:1（6–8:1），attack 10–20 ms，release 50–100 ms，2–4 dB GR |
| Snare | 3–4:1，attack 20–30 ms，fast release |
| Drum bus glue | 2:1，attack 10–30 ms，release 100–200 ms，2–3 dB GR |
| Parallel drums | 6–10:1，fast，8–12 dB GR，混在干声下 |
| Kick→808 | 2.5:1 起，attack 0–1 ms，release 50–150 ms，3–6 dB GR |
| Pad pumping | 6–10:1，release 1/8 note |

### 2.6 空间时间表

| BPM | 1/4 | 1/8 | 附点 1/8 | 1/16 |
|---|---|---|---|---|
| 70 | 857 | 429 | 643 | 214 |
| 90 | 667 | 333 | 500 | 167 |
| 120 | 500 | 250 | 375 | 125 |
| 140 | 429 | 214 | 321 | 107 |
| 160 | 375 | 188 | 281 | 94 |

混响：鼓 room 0.3–0.8 s；snare/vocal plate 1–2 s + 20–40 ms 预延迟；pad hall 2–4 s。

### 2.7 响度

| 目的地 | Integrated | True peak |
|---|---|---|
| Spotify | −14 LUFS | ≤ −1 dBTP |
| YouTube | −14 LUFS | ≤ −1 dBTP |
| Apple Music | −16 LUFS | ≤ −1 dBTP |
| AES TD1008 | −16 LUFS | ≤ −1 dBTP |
| Beat lease | −8 到 −10 LUFS | ≤ −1 dBTP |

## 3. 其他技能要点

### music-theory-core
- 流派参数卡、tempo math、FL 交付流程。
- 先把“要什么情绪/场景”转成 BPM、调式、节奏密度、音色。

### music-chords-voicing
- 25 个进行；根音省略（有 bass 时）；声部进行；情绪→进行映射。
- 输出要带 MIDI 音高，不只和弦名。

### music-melody-hooks
- 动机（节奏/音程/轮廓）→ 重复 → 变化 → 回落。
- Hook 要能在 5 秒内识别；副歌最高点/最长音。

### music-drums-groove
- 鼓角色：kick 锚、snare 回答、hats 时间感、perc 纹理。
- Velocity/swing 按流派；约 28 个 step grid。

### music-bass-808
- 808 调音到调；滑音/porta；Mono 处理；与 kick 分 lane。
- 低频饱和层给手机/小音箱。

### music-arrangement
- 频率/音域 slotting；能量曲线；build/drop；每段角色。
- 编曲解决掩蔽比 EQ 更便宜。

## 4. 安装

```bash
cp -r skills/music-* ~/.claude/skills/
```

FL 部分假设 `fl-studio-mcp`；非 FL 内容可用于 Studio One/Reaper/Cubase。

## 5. 注意

- 该仓库未标许可证；商用/再分发前确认授权。
- FL 21 不暴露 mixer EQ API、插件旋钮不可靠设置；所以它把“API 能做的”和“用户手动做的”分开。
- Studio One 的 MCP 可做更多通道/插件参数操作，但仍受第三方插件参数枚举限制。
