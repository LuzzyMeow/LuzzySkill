# 10 · 分轨路由（按任务自动选模型）

> 你只需要说「把这歌的人声分出来」，不用管用哪个模型。
> 路由表在 `scripts/sep/models.json`，执行器是 `scripts/sep/separate.py`。

## 1 用法（Agent 调用这一个入口）

```bat
python scripts\sep\separate.py --list-tasks        :: 有哪些任务
python scripts\sep\separate.py --state             :: 环境/模型就绪情况
python scripts\sep\separate.py --task vocals     --input song.wav
python scripts\sep\separate.py --task four_stems --input song.wav
python scripts\sep\separate.py --task backing_vocals --input song.flac --output-dir D:\out\bv
```

stdout 恰好一条 JSON，含 `engine / model / device / realtime_x / peak_vram_mb / stems[]`。

**必须用带 ROCm torch 的解释器**；本机具体路径登记在 `references/00-environment.md`。
用系统 python 会因为 torch 是 CPU 版而慢 20 倍以上。

## 2 任务 → 模型（路由表）

| 任务 | 默认模型 | 引擎 | 说明 |
|---|---|---|---|
| `vocals` | BS-RoFormer (viperx ep_317) | roformer | 人声最强档 |
| `instrumental` | 同上 | roformer | 伴奏是互补轨 |
| `karaoke` | Mel-RoFormer Karaoke (gabox) | roformer | 去人声/卡拉OK |
| `backing_vocals` | BS-RoFormer → Karaoke (两遍) | roformer_two_pass | 先提人声再拆主唱/和声 |
| `four_stems` | htdemucs | demucs | 鼓/贝斯/其他/人声 |
| `six_stems` | htdemucs_6s | demucs | +钢琴 +吉他（钢琴不可用） |

`--engine fast` 可强制走 demucs（快），`--engine quality` 争取最高档。

## 3 本机实测（RX 6800 XT 16 GiB / ROCm 10.1，30 s 立体声）

| 任务 | 引擎 | 耗时 | 实时倍率 | 峰值显存 |
|---|---|---:|---:|---:|
| `four_stems` | demucs htdemucs | 3.15 s | **9.51×** | 695 MB |
| `vocals` | BS-RoFormer | 17.59 s | **1.71×** | 4,179 MB |
| `backing_vocals` | 两遍串联（202 s 素材） | 264.66 s | **0.76×** | 7,522 MB |

换算到 3 分钟的歌：四轨约 **19 秒**，RoFormer 人声约 **1 分 45 秒**。

同一台机器上 BS-RoFormer 若走 CPU 是 **0.07×**（30 s 需 450 s），
所以「用对解释器」这件事比选模型更影响体感。

## 4 为什么不是 SCNet（虽然它分最高）

SCNet XL IHF 是 MUSDB 4 轨最高分（10.08 vs demucs 9.16），已下载权重（214 MB），
但在本机 ROCm 上**跑不起来**：MIOpen 在 gfx1030 上对 batchnorm 的 solver 直接崩溃
（`run_cooperative@HIPOCKernelInvoke`）。换成 NORMAL 搜索模式仍崩。

结论：**这是库层缺陷，不是配置问题**，不在本技能内做规避。
可用的最高档因此是 BS-RoFormer（人声 SDR 11.77，实测 GPU 可用）。

若将来 AMD 修好 MIOpen，`models.json` 里 `four_stems.quality` 一项可以直接启用。

## 5 三个必须知道的限制

**一、和声可以二次提取，但和声轨不纯。**

没有「一次直接吐 lead/backing 两轨」的权重，但**两遍串联是成立的**：

```
整曲 --(BS-RoFormer)--> 人声(主唱+和声) --(Karaoke 模型)--> lead + backing
```

关键洞察：karaoke 模型的语义是「只留主唱」。所以它的 `Vocals` 输出 = 主唱，
`Instrumental` 输出 = 去掉主唱后剩下的部分。**在第二遍里，输入已经没有人声以外的音乐，
于是这个 "Instrumental" 就是和声，不是伴奏。**

证据来自它自己的评分结构（同一张表内可比）：

| 模型 | vocals SDR | instrumental SDR |
|---|---:|---:|
| MelBand Roformer Karaoke (Gabox) | 8.69 | **16.37** |
| Mel-Roformer Karaoke (Aufr33-Viperx) | 8.45 | **14.65** |
| 普通 2 轨模型（对照） | ~11 | ~7 |

instrumental 异常高、vocals 偏低，正是「主唱/非主唱」而非「人声/伴奏」的语义特征。

**实测质量**（合成对照：干净人声 + 人工 +4 半音和声，和声能量为主唱 33%）：

| 指标 | 值 | 含义 |
|---|---:|---|
| 主唱保真 r² | **73%** | 主唱轨基本干净 |
| 和声回收 r² | **24%** | 和声只捞回约四分之一 |
| 和声漏进主唱 corr | **+0.049** | 几乎不漏 → 主唱轨可用 |
| 主唱漏进和声 corr | **+0.591** | 和声轨混有大量主唱 → 只能当参考 |

这与业界口径一致（MVSep karaoke 榜：lead 11.08 / backing 7.14，差约 4 dB）。

**实际用法建议**：要「干净主唱」→ 直接用 `vocals` 任务（一次，1.57×）。
要「和声参考轨」→ 用 `backing_vocals` 任务，但预期它混有主唱残留。

运行代价：两遍串联，耗时约 **2×**，显存峰值 **7.5 GB**（两个模型先后加载）。

**二、钢琴轨基本不可用。**
`htdemucs_6s` 官方 README 原文：piano 源「a lot of bleeding and artifacts」。第三方基准 2.23 dB SDR，
人声是 11.77。本机实测钢琴轨 RMS 只有人声的 1.5%。**能用 ≠ 能交付。**

**三、SDR 不可跨榜比较。**
`vocals 11.77` 来自 audio-separator 的 `models-scores.json`（UVR 侧口径）；
`four_stems 9.16` 来自 msst 的 Multisong 口径。两者不是同一评测集，**不能直接比大小**。

## 6 依赖布局（为什么有两个环境）

| 组件 | 位置 | 为什么要单独放 |
|---|---|---|
| ROCm torch 2.13 | 宿主 venv，见 `00-environment.md` | 全机唯一能跑 GPU 的 torch |
| audio-separator 0.48.0 | 独立 venv，见 `00-environment.md` | 自带 cpu torch，通过 `sys.path.append` 借用宿主 torch |
| demucs 4.1.0 源码 | `vendor/pysep/` | 从 Temp 固化了，不再依赖会被清理的临时目录 |
| msst 源码 | `vendor/msst/` | 仅收录，SCNet 在本机不可运行 |
| 权重 | `models/`（可用 `LUZZY_SEP_MODELS` 覆盖） | RoFormer 610 MB，可按需下载 |

关键实现细节：**必须 `sys.path.append` 而不是 `insert(0)`**。
两个 site-packages 里都有 torch，插入到最前会让 cpu 版覆盖 ROCm 版，静默退回 CPU。

## 7 验证状态

| 项 | 状态 |
|---|---|
| `four_stems` 端到端 | `MEASURED`（9.51×、695 MB、4 轨输出） |
| `vocals`（RoFormer）端到端 | `MEASURED`（1.71×、4,179 MB、2 轨输出） |
| `six_stems` 六源输出 | `MEASURED`（六轨都能出） |
| `six_stems` 钢琴/吉他质量 | `NOT_RUN`（未人耳验收；已知客观分数极低） |
| `backing_vocals` 端到端 | `MEASURED`（lead.wav + backing.wav 已产出，0.76×、7.5 GB） |
| `backing_vocals` 和声纯度 | `NOT_RUN`（客观指标已测：回收 24%、含主唱残留；未人耳验收） |
| `four_stems --engine quality`（SCNet） | `NOT_RUN`（MIOpen 崩溃） |
| `karaoke` 任务端到端 | `NOT_RUN`（权重未下载） |
| 全部听感 A/B | `NOT_RUN` |
