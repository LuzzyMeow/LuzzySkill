# 01 · 候选模型选型矩阵（含排除理由）

> 采集时间 2026-11-16；星数与最近提交为当日 GitHub 实况。**效果列除标注外均为 README/论文口径，未在本机跑过 = NOT_RUN。**

## 1 结论先行

本机（AMD ROCm + 16 GiB + 单声道人声干声）的**首选就是 Smule Renaissance Small**：

- 输入域对：48 kHz 人声，正好是人声干声；
- 已在 ROCm 上实测跑通（不是"应该能跑"）：17.8× 实时、5.2 GB 显存；
- 结构对分块友好：时间轴纯卷积，感受野约 5.5 s → 长文件可分块处理；
- 体积小（40 MB 权重）、MIT 许可、无需联网。

## 2 A 类 · 音频超分 / 带宽重建（BWE）

| 项目 | 星 | 许可 | 输入域 | 结论 |
|---|---|---|---|---|
| haoheliu/versatile_audio_super_resolution (AudioSR) | 1,997 | MIT | 任意→24 kHz 输出上限 | 排除：输出上限 24 kHz，且 0.6× 实时（GPU），比 SRS 慢 30 倍 |
| ysharma3501/LavaSR | 627 | Apache-2.0 | 任意 8–48 kHz | 备选：通用、50 MB、极快；但偏语音，唱腔易播音化 |
| ysharma3501/FlashSR | 226 | Apache-2.0 | **仅 16 kHz 输入** | 排除：输入域不符（本机素材是 44.1/48 kHz） |
| ysharma3501/NovaSR | 783 | — | **仅 16 kHz 输入** | 排除：同上，52 KB 权重再小也用不上 |
| yxlu-0102/AP-BWE | 206 | — | 16 kHz 输入 | 排除：同上 |
| slp-rl/aero | 248 | — | 语音 | 排除：语音域 |
| kuleshov/audio-super-res | 1,266 | — | 2017 年老方案 | 排除：年代久，音质不如今日 |

**关键判断**：16k→48k 类模型（FlashSR / NovaSR / AP-BWE）对本机素材是**净损失** ——
它们会先把 44.1/48 kHz 降到 16 kHz 再升，凭空丢掉 8 kHz 以上。

## 3 B 类 · 有损压缩修复 / 音乐修复（最接近"音质修复"直觉）

| 项目 | 星 | 许可 | 输入域 | 结论 |
|---|---|---|---|---|
| JusperLee/Apollo | 439 | CC BY-SA 4.0 | 44.1 kHz 音乐，按 MP3 码率档训练（24k–128k） | 备选：真正针对"有损压缩"设计；但**要立体声 44.1 kHz**，且 CC BY-SA（传染性许可） |
| NVIDIA/diffusion-audio-restoration (A2SB) | 162 | — | 44.1 kHz 音乐 | 备选：BWE + inpainting 一体；扩散模型，慢、显存高 |
| AMAAI-Lab/SonicMaster | 210 | — | 音乐母带 | 排除方向：面向混音/母带，不是干声修复 |
| eloimoliner/BABE2-music-restoration | 64 | — | 音乐 | 排除：生态小、无 ROCm 验证 |
| yongyizang/music-source-restoration + MSRKit | 31 / 27 | — | 音乐 | 排除：过新、无验证 |

## 4 C 类 · 语音增强（会把人声"播音化"，慎用）

| 项目 | 星 | 许可 | 说明 |
|---|---|---|---|
| Rikorose/DeepFilterNet | 5,027 | MIT/Apache | 48 kHz、仅降噪，不补带宽；Rust 二进制 + LADSPA，很快 |
| modelscope/ClearerVoice-Studio | 4,622 | — | 16k & 48k 增强 + 48k 超分；语音域 |
| resemble-ai/resemble-enhance | 2,501 | MIT | 语音增强 + 48k 超分，效果好但会"播客化" |
| haoheliu/voicefixer | 1,404 | MIT | 老录音修复；唱腔上容易糊 |
| skirdey/voicerestore / breizhn/DTLN / vbelz/Speech-enhancement | 210 / 748 / 771 | — | 均为语音降噪 |

**为什么不用它们做唱腔**：这些模型的训练目标是"听懂"，不是"好听"；对长音、颤音、
气声与混响的处理会趋向语音化，听感上"清楚但不像原唱"。

## 5 D/E 类 · 工具与清单

- HENDRIX-ZT2/pyaudiorestoration（119★）：老唱片修复，不适用现代人声。
- Anjok07/ultimatevocalremovergui（27,188★）、facebookresearch/demucs（10,411★ MIT）：
  做**分轨**，不做音质修复 —— 与本技能是上下游关系（先分轨出干声，再交给本技能）。
- WenzheLiu-Speech/awesome-speech-enhancement（1,254★）、haoheliu/ssr_eval（157★）：清单/评测框架。
- ComfyUI 节点：lucasgattas/ComfyUI-Egregora-Audio-Super-Resolution（61★）、
  Saganaki22/ComfyUI-NovaSR（36★）—— 若已在使用 ComfyUI 工作流可考虑，本技能不依赖。

## 5.5 2026-11-16 复核：上游活跃度与必须迁移项

> 本节为「检查上游更新 + 并行搜索替代品」的实测结论，取数方式：GitHub REST
> `api.github.com/repos/<r>` 与 `commits?per_page=1`，时间 2026-11-16 10:50–11:05 (UTC+8)。
> 判定口径见 `08-update-protocol.md`。

### 5.5.1 现状项目状态

| 项目 | stars | 末次提交 | 许可 | 判定 |
|---|---:|---|---|---|
| smulelabs/smule-renaissance（本技能模型） | 46 | 2025-10-27 | MIT | `SAME`，继续作为主修复模型 |
| Rikorose/DeepFilterNet | 5,028 | 2026-11-06 | MIT + Apache-2.0 | `补充`（首选） |
| modelscope/ClearerVoice-Studio | 4,621 | 2025-08-14 | Apache-2.0 | `观望`（一年未更、吃显存） |
| resemble-ai/resemble-enhance | 2,501 | 2024-12-03 | 见仓库 | `观望`（停更近两年） |
| haoheliu/voicefixer | 1,404 | 2025-02-17 | MIT | `观望`（慢，但可补「糊」） |
| facebookresearch/demucs | 10,411 | 2024-04-24 | MIT | **`ARCHIVED` 必须迁移** |
| nomadkaraoke/python-audio-separator | 1,492 | 2026-10-29 | MIT | `替换` demucs，推荐 |
| coqui-ai/TTS | 46,230 | 2024-02-10 | MPL-2.0 | `不换`（实质停更） |
| SYSTRAN/faster-whisper | 26,778 | 2026-11-12 | MIT | `替换`（转写首选） |
| OHF-Voice/piper1-gpl | 6,304 | 2026-11-15 | GPL-3.0 | `替换`（TTS，注意 GPL） |

### 5.5.2 结论：为什么仍用 Smule Renaissance

1. **输入域唯一**：它是 48 kHz 人声域的 BWE/修复模型；上面那些 4k–27k★ 的项目全是**语音域**（为「听懂」优化）或**通用音乐域**（改写量大）。
2. **已在本机 ROCm 实测跑通**：17.8× 实时、5.2 GB 显存；换模型等于重新踩一遍 ROCm 坑，收益未被证据支持。
3. `NOT_RUN`：没有做过 SRS vs DeepFilterNet / voicefixer 的同素材 A/B 听测。**不要**写「SRS 效果更好」。

### 5.5.3 值得补的一环（不是替换）

**DeepFilterNet（5,028★、MIT+Apache、2026-11 活跃、CPU 实时）** 做**前置降噪/去混响**，
再交给 SRS 补带宽 —— 两者串联而非替代。当前 `denoise` 只是 ffmpeg 滤镜，属最薄的一环。
落地状态：**NOT_RUN**（未安装、未集成、未听测）。

### 5.5.4 分轨的正确做法（若将来需要）

demucs 上游已归档 → 用 `python-audio-separator`（1,492★、MIT、2026-10）。
本技能当前**不做**分轨；分轨是它的上游步骤（拆出干声再交给 `restore.bat`）。

## 6 排除逻辑（写给未来的自己）

1. **先看输入域，再看效果**。16k 专用模型再强，喂 48k 素材也是先降后升。
2. **先看是否要立体声/44.1k**。Apollo 的立体声要求会让单声道干声多一步无意义的上混。
3. **许可要能接受**：CC BY-SA 会传染；GPL 的 ffmpeg 只影响二进制分发。
4. **有没有人在这张卡上跑过**：ROCm 的坑集中在自定义 CUDA 算子；纯 PyTorch 实现的
   （SRS 就是）落地风险最低。
5. **能不能分块**：时间轴若含全局注意力（如 Diffusion 的整段条件），长文件必爆显存。
