# 00 · 总索引（先看这一页）

> 本技能两个执行面 + 五个知识域。所有路径相对技能根目录。
> 找不到东西时：本文件 → 对应域的 `00-index.md` → 上游原文。

## 1 我要做什么 → 去哪

| 你的诉求 | 先读 | 再执行 |
|---|---|---|
| 修一段人声/干声（闷、糊、脏、薄、没空气感） | 本文件第 2 节 + `SKILL.md` §1 | `restore.bat <文件>` |
| 分轨：人声/伴奏/和声/四轨/六轨 | `10-separation-routing.md` | `python scripts\sep\separate.py --task <任务> --input <文件>` |
| 先看这段录音还有没有救 | `01-selection-matrix.md` | `scripts\compare_spectra.py` 测输入频谱 |
| 证明修完确实有变化 | `02-measured-baseline.md` | `scripts\compare_spectra.py before after` |
| 探测/测量/裁剪/拼接/抽音轨/降噪一个媒体文件 | `04-audio-cli.md` | `python scripts/audio/audio_cli.py <cmd>` |
| 混音、母带、响度、EQ、压缩 | `05-mixing-mastering.md` | `mixing/00-principles.md` |
| 人声调音、comping、节奏修复 | `05-mixing-mastering.md` | `mixing/vocal-editing-agent.md` |
| 某流派怎么做 | `mixing/genre-catalog.md` | 上游 genre-skills |
| Waves / FabFilter / iZotope 插件参数 | `06-plugin-manuals.md` | `plugin-docs/<vendor>/catalog.md` |
| 和弦/调式/声部/乐理分析 | `07-theory-composition.md` | `theory/00-principles.md` |
| 换机器、报错、跑不起来 | `00-environment.md`、`03-troubleshooting.md` | — |
| 检查上游更新 / 找更好的替代品 | `08-update-protocol.md` | — |
| 去混响 / 去 delay / 音质修复选型 | `11-dereverb-and-restoration.md` | — |
| 配人声和声 / 问「和声降几个半音」 | `theory/vocal-harmony.md` | — |

## 2 执行面（会真正处理文件）

| 入口 | 用途 | 前置 |
|---|---|---|
| `restore.bat` → `scripts/restore_vocal.py` | 单声道人声干声 AI 修复：去底噪、去混响、补高频/带宽 | `scripts/env_check.bat` 全绿 |
| `python scripts/audio/audio_cli.py` | 离线媒体工具链：env/probe/analyze/loudness/transcribe/tts/cut/concat/extract-audio/denoise | PATH 上的 python 带 numpy/scipy/soundfile |
| `python scripts/sep/separate.py` | 分轨：按任务自动选模型（RoFormer 质量档 / demucs 速度档） | 带 torch 的解释器（本机 ComfyUI venv） |

两者依赖不同解释器，**不要混用**：

- `restore_vocal.py` 走 `config/python_path.txt` 指定的 venv（需要 torch）。
- `audio_cli.py` 走命令行里调用的那个 `python`（本机 3.13.17，带 soundfile）。
- `separate.py` 必须用带 **ROCm torch** 的解释器，且内部会 append audio-separator 的 site-packages。

细节见 `04-audio-cli.md` 与 `SKILL.md` §1。

## 3 五个知识域

| 域 | 索引 | 规模 |
|---|---|---|
| 混音/母带/流派 | `mixing/00-index.md` | 14 篇整合文档 |
| 插件官方手册 | `plugin-docs/`（`06-plugin-manuals.md`） | 768 文件 / 328.9 MB |
| 乐理/作曲 | `theory/00-index.md` | 7 篇整合文档 |
| 上游仓库原文 | `upstream/`（`09-upstream.md`） | 10 个仓库 / 1258 文件 / 50.4 MB |
| 模型选型与实测 | `01`–`03` | 本机实测记录 |

## 4 关键约定

- **知识回答 ≠ 已执行处理**。混音建议来自手册与原则，不代表已改过工程。
- **没有分轨只能母带，不能混音**。
- **AI 修复必然改写频谱**；纯降噪请走 `audio_cli.py denoise`，别用修复模型冒充降噪。
- **未跑的步骤一律标 `NOT_RUN`**，没听过的片段不得写「听感改善」。
- 状态词固定三种：`MEASURED`（本机实测过）/ `NOT_VERIFIED`（跑过但证据不足）/ `NOT_RUN`（没跑）。

## 5 维护

- 索引由 `scripts/build_index.py` 生成统计，`scripts/doctor.py` 做一致性自检。
- 上游更新与替代品搜索：`08-update-protocol.md`。
- 来源、许可、SHA-256：根目录 `notice-source.md`。
