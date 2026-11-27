# 来源与许可（notice-source.md）

本技能的第三方资产全部**原文逐字**放入 `vendor/` 与 `bin/`，未做任何修改。

## 1 模型与代码：smulelabs/smule-renaissance

- 仓库：https://github.com/smulelabs/smule-renaissance
- 许可：MIT，Copyright (c) 2025 smulelabs（全文见 `vendor/smule-renaissance/LICENSE`）
- 取用时间：2026-11-16
- 取用方式：`https://raw.githubusercontent.com/smulelabs/smule-renaissance/main/<文件>`

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `main.py` | 3,401 | `5d2aad20a2212dbcaf1d49bbfa8e4465b1d7802a01a547f692bfeb255687b394` |
| `model.py` | 17,034 | `fa7e05ddbbae180de96142fe70f7815ee0b322a2c03fdc0d73fc60e91884ffa2` |
| `spectral_ops.py` | 1,096 | `6574e23b6ce4843597654efe19580bdb8fa2389abac800b69184edcab41d36d1` |
| `LICENSE` | 1,066 | `137fc38400dcf00d75119c9a03029f8901fbf86f11bdc3153bcf44d61dc6c9d3` |
| `README.md` | 1,352 | `a9ba3c0297aa20519b3e739a6d3c6d504406f6207242feabd7b1042f451bccdd` |
| `requirements.txt` | 45 | `f0558928076b23b44cb26fe8477e2f45bc5f43ae845064d31e71327f5464bd36` |

上游 `requirements.txt` 声明 `torch==2.7.1`；本机实际用 `2.13.0+rocm10.1.0` 跑通，
未改上游文件（版本差异只体现在运行环境，见 `references/00-environment.md`）。

## 2 权重：Smule Renaissance Small

- 来源：https://huggingface.co/smulelabs/Smule-Renaissance-Small/resolve/main/smule-renaissance-small.pt
- 字节：42,064,415
- SHA-256：`dd73b487ed058fdea66a25915f9f5a50b3d2dd97c03480f268a1d50a00fe2b06`
- 实测参数量：10,373,078（与上游 README 的 "10.4M" 一致）
- 权重许可跟随上游仓库（MIT 声明见上方 LICENSE）；如上游另有模型卡条款，以模型卡为准。

## 3 ffmpeg 二进制

- 文件：`bin/ffmpeg.exe`
- 版本：`ffmpeg version 9.0.2-essentials_build-www.gyan.dev`
- 来源：`imageio-ffmpeg` 包内置的 `ffmpeg-win-x86_64-v9.0.2.exe`（gyan.dev essentials 构建）
- SHA-256：`3256173f3f8bffd7df12227c68adf68025edb1832273a9530688a7bb1ed8edec`
- 许可：gyan.dev essentials 为 **GPL v3** 构建。仅作本地音视频解码使用；
  若要随技能分发，请遵守 GPL v3（附许可证文本）。

## 4 本技能自写内容

`SKILL.md`、`README.md`、`scripts/*.py`、`scripts/*.bat`、`restore.bat`、
`references/*.md`：本工作区自有内容，无第三方版权声明义务。

> 更新上游后请同步本文件的字节数与 SHA-256 —— 校验值对不上就说明 vendor 被动过。

## 5 知识层与 CLI 的来源（2026-11-16 并入）

本技能由 `luzzy-music_mix` 1.1.0 合并而来：**只并入音频 CLI 与知识库**，
Studio One / Fender Studio Pro 的 MCP、`mcp/`、`references/daw-mcp/` 与 Studio Pro 脚本 API **按要求未导入**。

### 5.1 上游仓库快照（`references/upstream/`，原文逐字）

| 仓库 | 许可 | 文件 | 体积 | 用途 |
|---|---|---|---:|---|
| cuthbertLab/music21 | BSD-3-Clause © 2006-2026 Michael Scott Asato Cuthbert | 223 | 24.2 MB | 计算音乐学 |
| OpenMusicTheory/openmusictheory.github.io | 仓库未标许可；内容 CC BY-SA 4.0 | 145 | 1.5 MB | 乐理教材 |
| JefroB/Electronic-Music-Genre-Skills | 未标许可（个人/教育用途） | 230 | 3.7 MB | 28 组电子乐流派 |
| arrrnmp/motion-design | **AGPL-3.0** | 94 | 11.4 MB | 视频混音/母带 |
| rashee1997/music-generator | **AGPL-3.0** © 2026 rasheedh | 418 | 7.0 MB | 生成式音乐管线 |
| ibrokhimel/claude-music-skills | 未标许可 | 59 | 1.8 MB | FL Studio 混音 |
| vezril/claude-toolkit | MIT © 2026 Calvin Ference | 9 | 150.4 KB | Cubase 13（仅音乐相关） |
| popstas/reaper-daw-agent | MIT © 2026 Stanislav Popov | 39 | 254.8 KB | REAPER 实战 |
| jamcgrath/music-theory-skill | MIT © 2026 James McGrath | 31 | 382.4 KB | 和弦/声部 `mc.py` |
| BugCreator404/music-mentor | MIT（README 声明） | 10 | 64.6 KB | 教学/练习 |

星数与活跃度实测（2026-11-16）：见 `references/09-upstream.md` 与 `references/08-update-protocol.md`。
**8/10 个仓库 star ≤ 3**，属个人工作流参考，不是权威教材。

### 5.2 厂商官方文档（`references/plugin-docs/`）

| 厂商 | 文件 | 体积 | 版权与使用 |
|---|---|---:|---|
| Waves | 253 | 288.8 MB | © Waves Audio；249 份官方 PDF + 目录/支持文档，仅供本地学习/检索 |
| FabFilter | 29 | 26.9 MB | © FabFilter；14 份 PDF + 14 个帮助页 |
| iZotope | 485 | 13.2 MB | © iZotope/Native Instruments；482 篇 Learn 索引 + 正文 |

官方手册**不随本技能再授权**；对外分发前须确认厂商条款。

### 5.3 离线音频 CLI（`scripts/audio/`）

`audio_cli.py`、`common.py`、`dsp.py`、`README.md`、`tests/` 均为原 `luzzy-music_mix` 阶段 6 的
**原创实现**，未复制上游源码。K-weighting 参数取自 ITU-R BS.1770-4 / EBU R128 公开描述，
系数由 RBJ/EQ 双线性公式现算。许可沿用整合层 MIT。

### 5.4 去重与改名

| 动作 | 对象 | 说明 |
|---|---|---|
| 去重 | `references/mixing/` 下 4 篇文档 | 与上游逐字节相同，改为指针文件；正文只保留一份 |
| 改名 | `upstream/music-generator/AGENTS.md` → `AGENTS.upstream.md` | 避免被 Agent 宿主当作指令作用域自动加载；仓库内 3 处链接已同步 |
| 改写 | `references/plugin-docs/izotope/catalog.md` 第 5 节 | 原 DAW/MCP 段落替换为本地 CLI 替代路径 |
| 改写 | `references/mixing/00-index.md` 1 行 | 去掉对已排除的 `daw-mcp/` 的指向 |

去重仅删「字节完全相同」的副本，未删任何上游独有内容；`vendor/smule-renaissance/` 未做任何改动。

## 6 分轨与修复权重（2026-11-16 落地）

全部存放于 `models/`，体积为实测字节数。模型卡与许可原文见各自仓库。

### 6.1 分轨

| 文件 | 体积 | 来源 | 许可 | 用途 |
|---|---:|---|---|---|
| `roformer/model_bs_roformer_ep_317_sdr_12.9755.ckpt` | 639.3 MB | TRvlvr/model_repo releases（viperx 训练） | MIT（随仓库） | 人声/伴奏最强档 |
| `roformer/mel_band_roformer_karaoke_gabox.ckpt` | 913.0 MB | audio-separator 内置清单（Gabox） | 见上游 | 卡拉OK / 二遍拆主唱与和声 |
| `msst/model_scnet_ep_36_sdr_10.0891.ckpt` | 214.1 MB | msst v1.0.15 release | MIT | 四轨最高分（本机 ROCm 不可运行） |

### 6.2 去混响 / 去延迟

| 文件 | 体积 | 来源 | 许可 | 能力 |
|---|---:|---|---|---|
| `roformer/dereverb_bs_roformer_anvuew_sdr_22.5050.ckpt` | 204.5 MB | `anvuew/dereverb_bs_roformer`（经 hf-mirror） | 以模型卡为准 | 纯去混响，立体声 |
| `roformer/dereverb-echo_mel_band_roformer_sdr_13.4843_v2.ckpt` | 455.9 MB | `Sucial/Dereverb-Echo_Mel_Band_Roformer` | 以模型卡为准 | 混响 + 离散 delay |
| `roformer/dereverb_mel_band_roformer_anvuew_sdr_19.1729.ckpt` | 913.1 MB | `anvuew/dereverb_mel_band_roformer` | 以模型卡为准 | 纯去混响（旧版，有对齐 bug） |

> `dereverb_bs_roformer_anvuew_sdr_22.5050` **不在** audio-separator 内置清单内，
> 必须用 `vendor/msst/inference.py` 驱动（`--model_type bs_roformer`）。
> 其 config 从 HF 取的是通用文件名 `config.yaml`，本地重命名为
> `config_dereverb_bs_roformer_anvuew.yaml` 以便识别。

### 6.3 权重总量

`models/` 合计 **3,340 MB**（6 个权重文件）。
可用环境变量 `LUZZY_SEP_MODELS` 指向其它目录以替换位置。
