# FabFilter 官方文档目录（14 个产品）

> 官方帮助中心：https://www.fabfilter.com/help/
> 本目录 PDF 已归档到 `references/plugin-docs/fabfilter/pdfs/`；在线帮助页归档在 `fabfilter/help/`。
> 抓取日期：2026-11-13。全部 PDF 均来自 FabFilter 官方 `downloads/pdf/help/`。

## 1. 产品总表

| 产品 | 类型 | 在线手册 | PDF | 核心用途 |
|---|---|---|---|---|
| Pro-Q 4 | 动态/线性相位 EQ | https://www.fabfilter.com/help/pro-q | `ffproq4-manual.pdf` | 混音/母带 EQ、动态 EQ、频谱抓取 |
| Pro-C 3 | 压缩器 | https://www.fabfilter.com/help/pro-c | `ffproc3-manual.pdf` | 人声/鼓/总线压缩 |
| Pro-L 2 | 限制器 | https://www.fabfilter.com/help/pro-l | `ffprol2-manual.pdf` | 母带/总线峰值控制 |
| Pro-R 2 | 混响 | https://www.fabfilter.com/help/pro-r | `ffpror2-manual.pdf` | 空间/尾音 |
| Pro-MB | 多段压缩 | https://www.fabfilter.com/help/pro-mb | `ffpromb-manual.pdf` | 多段动态、去掩蔽 |
| Pro-DS | 去齿音 | https://www.fabfilter.com/help/pro-ds | `ffprods-manual.pdf` | 人声齿音 |
| Pro-G | 噪声门/扩展 | https://www.fabfilter.com/help/pro-g | `ffprog-manual.pdf` | 鼓、噪声、bleed |
| Saturn 2 | 多段饱和/失真 | https://www.fabfilter.com/help/saturn | `ffsaturn2-manual.pdf` | 染色、谐波、失真 |
| Timeless 3 | 延迟 | https://www.fabfilter.com/help/timeless | `fftimeless3-manual.pdf` | 节奏延迟、调制 |
| Volcano 3 | 滤波器 | https://www.fabfilter.com/help/volcano | `ffvolcano3-manual.pdf` | 滤波、调制 |
| Twin 3 | 合成器 | https://www.fabfilter.com/help/twin | `fftwin3-manual.pdf` | 合成器 |
| One | 通道条 | https://www.fabfilter.com/help/one | `ffone-manual.pdf` | EQ/压缩/门/混响一体 |
| Simplon | 滤波器 | https://www.fabfilter.com/help/simplon | `ffsimplon-manual.pdf` | 轻量滤波 |
| Micro | 迷你滤波器 | https://www.fabfilter.com/help/micro | `ffmicro-manual.pdf` | 快速滤波 |

## 2. 使用方式

1. 在 DAW 中用 `live_plugins` 确认插件名（如 `FabFilter Pro-Q 4`）。
2. 打开对应 PDF 或在线手册，查参数名、范围、默认值。
3. 通过 `live_set_plugin_param` 设置时，优先用显示文本；第三方插件参数名可能需要从手册/插件 UI 获取。
4. 需要 A/B 时用 `live_plugin_snapshot` 保存/恢复。

## 3. 典型工作流

### EQ（Pro-Q 4）
- 高通：去掉无用的低频；人声 80–120 Hz，吉他 100–200 Hz，pad 150–250 Hz（起点，非定律）。
- 动态 EQ：仅在冲突频段压缩，不要全频段压。
- 频谱抓取：用参考轨抓取曲线，但不要照抄；只在问题频段做 1–3 dB 调整。
- 中/侧：低频单声道，宽度留给高频。

### 压缩（Pro-C 3）
- 人声：3:1 左右，attack 10–30 ms，release 80–200 ms，2–4 dB GR。
- 鼓：4:1，attack 10–20 ms，release 50–100 ms。
- 总线：1.5:1–2:1，慢 attack，1–2 dB GR。

### 限制（Pro-L 2）
- 真峰值 ceiling：−1 dBTP（流媒体），−2 dBTP（低码率/重编码）。
- 增益衰减：平均不超过 3 dB；超过说明上游混音有问题。
- 过采样：至少 4×。

### 混响（Pro-R 2）
- 用 send 100% wet，不要直接插在干声上。
- 预延迟 10–40 ms；decay 按歌曲节奏/段落。
- 低切 200–400 Hz，高切 6–10 kHz，让混响退后。

### 去齿音（Pro-DS）
- 只处理 5–10 kHz 的齿音；不要压掉整个高频。
- 看 GR 表，1–3 dB 足够；过多会让声音发闷。

### 门/扩展（Pro-G）
- 鼓：range 不要过深，attack 快，release 跟节奏。
- 人声/房间：扩展比硬门更自然。

### 饱和（Saturn 2）
- 多段饱和：只给需要厚度的频段。
- 混音里 5–15% wet 通常足够；母带更少。

## 4. 参数命名注意

FabFilter 插件参数在 DAW 中通常暴露为可读名称（Frequency、Gain、Q、Ratio、Attack、Release、Threshold、Mix 等）。不同版本/格式（VST3/AU/AAX）命名可能略有差异。MCP 读不到时，按手册给用户“手动设置”的精确步骤。

## 5. 文件清单

```
fabfilter/
├── catalog.md
├── help/                 # 14 个在线帮助页 HTML
└── pdfs/                 # 14 个官方 PDF
    ├── ffproq4-manual.pdf
    ├── ffproc3-manual.pdf
    ├── ffprol2-manual.pdf
    ├── ffpror2-manual.pdf
    ├── ffpromb-manual.pdf
    ├── ffprods-manual.pdf
    ├── ffprog-manual.pdf
    ├── ffsaturn2-manual.pdf
    ├── fftimeless3-manual.pdf
    ├── ffvolcano3-manual.pdf
    ├── fftwin3-manual.pdf
    ├── ffone-manual.pdf
    ├── ffsimplon-manual.pdf
    └── ffmicro-manual.pdf
```
