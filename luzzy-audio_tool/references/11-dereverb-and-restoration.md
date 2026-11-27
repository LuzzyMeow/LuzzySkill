# 11 · 去混响 / 去延迟 / 音质修复

> 这三件事经常被混为一谈，但需要不同模型。本页记录**已实测**与**已核实**的结论。
> 权重登记见 `notice-source.md`；路由见 `scripts/sep/models.json`。

## 1 三者不是一回事

| 任务 | 学名 | 处理对象 | 典型素材 |
|---|---|---|---|
| 去混响 | dereverb | 扩散的混响尾（房间/插件 Reverb） | 房间录音、加了 Hall 的人声 |
| 去延迟 | de-echo / de-delay | **整数毫秒的离散回声抽头** + feedback | slapback、1/4 音符 delay |
| 音质修复 | restoration / BWE | 带宽缺失、有损压缩、发闷 | 128k MP3、闷录音 |

**关键区别**：去混响模型学的是「抹掉扩散尾」，物理上不具备「找拍点抽头再减掉」的能力。
能同时处理延迟的只有训练里真的注入了 delay 的那一族。

## 2 本机已落地的权重

| 文件 | 体积 | 能力 | 位置 |
|---|---:|---|---|
| `dereverb_bs_roformer_anvuew_sdr_22.5050.ckpt` | 204.5 MB | 纯去混响（立体声原生） | `models/roformer/` |
| `dereverb-echo_mel_band_roformer_sdr_13.4843_v2.ckpt` | 455.9 MB | **混响 + 离散 delay** | `models/roformer/` |
| `dereverb_mel_band_roformer_anvuew_sdr_19.1729.ckpt` | 913.1 MB | 纯去混响（旧版，有训练 bug） | `models/roformer/` |

对应 config：`config_dereverb_bs_roformer_anvuew.yaml`、
`config_dereverb-echo_mel_band_roformer_sdr_13.4843_v2.yaml`、
`dereverb_mel_band_roformer_anvuew.yaml`。

## 3 分数必须按口径读（重要）

各模型的 SDR 来自各自验证集，**不能横向比较**：

| 模型 | 自报 SDR | MVSEP 独立测试（仅人声 / 混音中人声） |
|---|---:|---|
| anvuew BS 22.5050 | 22.5050 | **4.37 / 5.35** ← 公开权重里最好 |
| anvuew Mel 19.1729 | 19.1729 | 2.31 / 2.30 |
| Sucial DeRev-Echo V2 | 13.4843 | 0.21 / 0.73 |
| 不做处理（Reference） | — | −3.38 / 4.01 |

**为什么 19.17 比 13.48 高还更差**：anvuew 那版训练时混响与人声**未对齐**（作者自曝 bug），
等于模型在偷做「抽居中单声道人声」，任务更简单，分数被系统性抬高；
Sucial 那版要求模型判「什么算 other」，还要同时去混响和 delay，任务更难。

## 4 本机实测记录

### 4.1 BS-RoFormer 22.5 能跑，但需要 msst 驱动

它**不在** audio-separator 的 169 条内置清单里，必须用 msst 直跑：

```
python inference.py --model_type bs_roformer \
  --config_path <...>/config_dereverb_bs_roformer_anvuew.yaml \
  --start_check_point <...>/dereverb_bs_roformer_anvuew_sdr_22.5050.ckpt \
  --input_folder <人声目录> --store_dir <输出目录>
```

实测（20 s 人声，ROCm）：模型加载 0.92 s，推理 11.06 s，输出 `noreverb.wav`。
**通路 `MEASURED`。**

### 4.2 但「有效果」这件事本机没能证明

对同一段素材做前后对比：

| 指标 | 结果 |
|---|---|
| 输出与输入差异 | 仅 **0.18%** 的信号能量 |
| 相关系数 | **0.999999** |
| 各频段变化 | 全部在 ±0.11% 以内 |

**结论：模型几乎原样输出。** 两种可能，尚不能区分：

1. 该素材混响本来就少（BS-RoFormer 分出的人声已经比较干），模型判定「无需处理」；
2. 我用的客观指标（onset 尾音比、gap 能量比）对**连续演唱**不敏感，测不出变化。

**状态：`NOT_RUN`（效果未验证）**。要判定必须做人工 A/B 试听，或用一段明确重混响的素材。

### 4.3 合成混响测试的教训（不要重复）

我先用「卷积 RIR + 220 ms delay」人工造湿信号，两个模型都只去掉 8.2%，
且 reverb 轨 rms 仅 0.0002（几乎空）。

**这不是模型失败，而是我的测试设计错了**：人工 RIR 与它们的训练分布（插件混响 / 真实房间）
差异过大，模型把这种信号当成「不认识的失真」而不是「混响」。
**要评估必须用真实带混响的素材。**

## 5 音质修复：不要换 Smule，要补 Apollo

### 5.1 Smule 的两条硬约束（已读源码确认）

`vendor/smule-renaissance/main.py` **L12**：

```python
waveform = torch.mean(waveform, dim=0, keepdim=True)
print(f"Converted to mono from {waveform.shape[0]} channels")
```

即**强制单声道**，外加 60 Hz 高通。所以：

- 处理**人声干声**：合适，且是它的设计域（本机实测 16–18 kHz +10.9 dB）。
- 处理**整曲/立体声混音**：会毁掉声像，属降级，不要用。

### 5.2 Apollo 是唯一对症「有损压缩」的

| 项 | 事实 |
|---|---|
| 训练码率档 | 24k/32k/48k/64k/96k/**128k** bps —— 上限刚好 128k |
| 采样率 | **硬性要求 44.1 kHz**，非 44.1k 直接 `raise ValueError`，不自动重采样 |
| 许可 | **CC BY-SA 4.0**（ShareAlike 传染） |
| 体积 | 66.5 MB / 16.54M 参数 |
| 实测 | 本机 `NOT_RUN`（未下载、未跑） |

### 5.3 「16k 输入」模型对 44.1/48k 素材是净损失

NovaSR / FlashSR / AP-BWE 都是 `librosa.load(sr=16000)` 或强制重采样到 16k 再升。
128k MP3 在 8–16 kHz 有**真实内容**，这些模型把它丢掉再用生成内容替代 —— 信息毁灭，不只是重采样。

AudioSR 同理，且其官方文档自述：「未针对 MP3 压缩训练，高频 inpaint 不足」。

## 6 推荐的组合顺序

```
整曲
 └─ demucs 分轨
     ├─ 人声轨 → BS-RoFormer dereverb 22.5（需要时）
     │           → 有 delay 改 Sucial DeRev-Echo V2
     │           → Smule 补高频（仅人声，接受单声道）
     └─ 伴奏轨 → Apollo（44.1k，接受 CC BY-SA）
     → 混回
```

**不要**：先 Smule 再 Apollo（单声道化后无立体声可恢复）；
串联两个 dereverb 模型（会二次削高频与和声）。

## 7 未验证

| 项 | 状态 | 原因 |
|---|---|---|
| 去混响真实效果（人耳） | `NOT_RUN` | 无试听 |
| 真实重混响素材上的 dereverb | `NOT_RUN` | 手头素材混响不足 |
| Apollo 下载与推理 | `NOT_RUN` | 未下载 |
| A2SB | `NOT_RUN` | 2.26 GB × 2，且 NVIDIA 非商用许可 |
| FoxJoy de-echo 三个权重质量 | `UNVERIFIED` | 无任何客观分数 |
| MVSep Team 的 dereverb 权重 | `UNVERIFIED` | 疑似不公开 |
