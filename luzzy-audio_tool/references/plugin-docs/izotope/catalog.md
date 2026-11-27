# iZotope 官方文档与知识目录

> 官方入口：
> - 产品与手册：https://www.izotope.com/
> - 帮助中心：https://help.izotope.com/（对自动化请求返回 403；浏览器可访问）
> - 学习中心：https://www.izotope.com/en/learn.html
> - 产品页通常提供“用户手册 / 下载手册”入口（如 Neutron、RX、Ozone）。
> 本目录：`references/plugin-docs/izotope/`。

## 1. 访问状态说明

| 入口 | 状态 | 本技能处理 |
|---|---|---|
| `www.izotope.com/en/learn.html` | 可抓取 | 已抓取文章正文（见 `articles/`） |
| `www.izotope.com/community/blog/<slug>` | 速率限制（429） | 已抓取部分正文；全部 482 篇标题/URL 见 `articles-index.md` |
| `help.izotope.com` | 403（自动化） | 保留官方链接；手册需在浏览器/插件内打开 |
| Native Instruments 产品页 | 429/可间歇访问 | 保留官方链接；手册入口以产品页为准 |

**重要**：iZotope 的被抓取内容用于学习与索引；具体参数、版本差异以官方手册/插件内文档为准。

## 2. 产品家族

### 2.1 混音

| 产品 | 角色 | 关键模块/能力 | 官方入口 |
|---|---|---|---|
| **Neutron 5** | 智能混音套件 | Mothership + EQ、Compressor、Exciter、Gate、Sculptor、Transient Shaper、Unmask、Density、Clipper、Phase；Mix Assistant；中/侧、瞬态/持续模式 | https://www.izotope.com/en/products/neutron.html |
| **Nectar 4** | 人声混音/处理 | 人声 EQ、压缩、去齿音、音高、和声、空间 | https://www.izotope.com/en/products/nectar.html |
| **VocalSynth 2** | 人声合成/调制 | 声码器、合唱、Talkbox、Ring Mod | https://www.izotope.com/en/products/vocalsynth.html |
| **Neoverb** | 智能混响 | 融合多个混响引擎、AI 辅助 | https://www.izotope.com/en/products/neoverb.html |
| **Relay** | 通道辅助 | 电平/声像/高通，配合 Neutron/Visual Mixer | https://www.izotope.com/en/products/relay.html |
| **Visual Mixer** | 可视化混音 | 空间化推子、与 Relay 联动 | 随 Neutron/MPS |
| **Tonal Balance Control 2** | 音色平衡 | 参考曲线、跨插件控制 | https://www.izotope.com/en/products/tonal-balance-control.html |
| **Audiolens** | 参考分析 | 捕获参考曲目的音色/响度 | https://www.izotope.com/en/products/audiolens.html |

### 2.2 母带

| 产品 | 角色 | 关键模块/能力 | 官方入口 |
|---|---|---|---|
| **Ozone 12** | 一体化母带 | 20 个模块；Master Assistant；IRC 5 Maximizer；Bass Control、Unlimiter、Stem EQ；中/侧、动态 EQ | https://www.izotope.com/en/products/ozone.html |
| **Ozone EQ** | 母带 EQ | 动态/中侧/瞬态持续模式 | 产品页 |
| **Ozone Imager** | 立体声成像 | 宽度/单声道兼容 | 产品页 |
| **Insight 2** | 计量 | 响度、频谱、相位、环绕 | https://www.izotope.com/en/products/insight.html |

### 2.3 修复/后期

| 产品 | 角色 | 关键模块/能力 | 官方入口 |
|---|---|---|---|
| **RX 12** | 音频修复 | Spectral Editor、Dialogue Isolate、Music Rebalance、Repair Assistant、De-click/clip/hum/ess/plosive、Loudness Optimize | https://www.izotope.com/en/products/rx.html |
| **RX Elements** | 轻量修复 | De-click、De-clip、De-hum、Voice De-noise | 产品页 |
| **Dialogue Match** | 对白匹配 | 混响/环境/EQ 匹配 | 产品页 |
| **Ambience Match** | 环境匹配 | 对白环境填充 | RX 模块 |
| **Dialogue Contour** | 对白音高/语调 | 前置/变异控制 | RX Advanced |

### 2.4 创意/效果

| 产品 | 角色 |
|---|---|
| **Vinyl** | 黑胶噪声/染色 |
| **Trash** | 多段失真/破坏 |
| **Stutter Edit 2** | 缓冲/切片表演效果 |
| **Iris 2** | 光谱合成器 |
| **BreakTweaker** | 节拍/切片鼓机 |
| **Photon** | AI 分轨/降噪 |
| **Catalyst 系列** | 快速创意处理（Plasma 等） |

### 2.5 套装

| 套装 | 内容 |
|---|---|
| Music Production Suite | Ozone、Neutron、RX、Nectar、Guitar Rig 等 |
| Everything Bundle | 全部 iZotope 产品 |
| Mix & Master Bundle | Neutron + Ozone + Nectar 等 |

## 3. 混音知识主线（来自 iZotope Learn）

以下是 iZotope 文章反复出现的核心原则，完整文章见 `articles/` 与 `articles-index.md`。

### 3.1 增益分级（Gain Staging）

- 模拟建模插件期望 **−18 到 −12 dBFS** 的输入；接近 0 dBFS 会失真。
- 每个插入目标：平均约 −18 dBFS，峰值 −12 到 −6 dBFS。
- 混音总线在母带前留 **约 −6 dBFS** 余量。
- 32-bit float 不会在总线内部硬削波，但插件仍按电平反应。

### 3.2 静态平衡优先

- 先用推子和声像做静态平衡，再上 EQ/压缩。
- 大多数“混音问题”是电平问题。
- 独奏判断会骗人；在完整混音里判断。

### 3.3 EQ

- 高通一切不需要低频的元素。
- 200–500 Hz 是 mud 战区；2–5 kHz 是存在感/刺耳战区。
- 先切后提；窄切共振，宽切 mud；提升用宽 Q、1–3 dB。
- 动态 EQ 只在冲突发生时压，不要全时压。

### 3.4 压缩

- 人声 3:1 左右、attack 10–30 ms、release 80–200 ms、2–4 dB GR。
- 鼓 4:1、attack 10–20 ms、release 50–100 ms。
- 总线 1.5:1–2:1、慢 attack、1–2 dB GR。
- 侧链：kick→bass 3–6 dB，attack 1–5 ms，release 80–150 ms。

### 3.5 空间

- 混响/延迟放 send，100% wet；不要插在干声或总线。
- 预延迟 10–40 ms；低切 200–400 Hz、高切 6–10 kHz。
- 延迟时间从 BPM 算：`60000/BPM` 为四分音符。

### 3.6 母带与响度

- 流媒体：Spotify/YouTube ≈ −14 LUFS，Apple ≈ −16 LUFS；true peak ≤ −1 dBTP。
- 限制器平均 GR ≤ 3 dB；超过说明混音问题。
- PLR（true peak − integrated LUFS）低于 8–9 dB 说明压得太狠。
- 交付前重测最终文件，不信插件报告。

### 3.7 常见错误

- 总线削波/没有余量；用总线推子做余量。
- 低频宽/不在中心；kick 与 bass 抢同一频段。
- 没有高通导致 200–500 Hz 堆积。
- 混响插在干声上；bus 上加混响。
- 只在大耳机上判断；不匹配响度比较参考。

## 4. 文章索引

- `articles-index.md`：482 篇文章的 slug/URL 索引。
- `articles/`：已抓取正文的 Markdown（含标题、日期、作者、来源）。
- 抓取脚本：`scripts/fetch_izotope_articles.py`（本技能根目录）。

## 5. 在本技能内怎么用（无 DAW 控制）

本技能已按要求移除 DAW/MCP 控制面，因此这里只保留**不依赖 DAW** 的用法：

- 参数名与范围：查本目录的 `catalog.md` 与官方帮助页；插件不同版本会改名，回答时标版本。
- 插件实际值：由用户在插件界面读取；本技能无法枚举或回读第三方参数。
- 响度分析：用本地 CLI `python scripts/audio/audio_cli.py loudness <file>`（BS.1770-4 口径），
  或 ffmpeg `ebur128`/`loudnorm`。两者都不需要 DAW。
- 处理前后对照：`python scripts/audio/audio_cli.py loudness` 跑两次，比较 integrated LUFS 与真峰。
- 主观 A/B：必须由人耳判断；未听就写 `NOT_RUN`。
