---
name: luzzy-audio-tool
description: |
  本地离线音频工作包：AI 人声修复（实跑）+ 音频文件 CLI（实跑）+ 混音/母带/插件/乐理知识库。
  执行面一：单声道人声干声修复 —— 去底噪、去混响、补高频/补带宽、修闷堵与削波，
  模型 Smule Renaissance Small（48 kHz 人声域，自带权重与 ffmpeg，离线）。
  执行面二：离线媒体 CLI —— probe/analyze/loudness/transcribe/tts/cut/concat/extract-audio/denoise。
  执行面三：分轨（按任务自动选模型）—— 人声/伴奏/卡拉OK/和声/四轨/六轨，不用自己挑模型。
  知识层：混音/母带原则与来源全文、人声调音与节奏修复、Waves/FabFilter/iZotope 官方手册、
  乐理与作曲、28 组电子乐流派。
  出现以下任一诉求时必须使用：修复人声/干声/翻唱/清唱/acapella 音质、
  录音太闷 / 太糊 / 太脏 / 太薄 / 没空气感、提亮、补高频、去底噪、去混响、
  "这段录音还能不能救""该用哪个模型救"、探测/测量/响度/剪辑/拼接音频文件、
  分轨/扒人声/提取伴奏/去人声/分开唱与和声/分出鼓贝斯钢琴吉他、
  怎么混音/怎么母带/响度多少/EQ 怎么切/压缩怎么设/插件怎么用/Waves 手册/iZotope 模块/
  FabFilter 参数/和弦进行/调式/编曲/流派/人声调音/Melodyne、
  以及「检查上游更新」「有没有更好的替代方案」。
  Triggers: audio restoration, vocal restoration, vocal enhancement, speech enhancement,
  bandwidth extension, audio super resolution, denoise, dereverb, Smule Renaissance, SRS,
  audio CLI, loudness, LUFS, true peak, probe, transcode, mixing, mastering, EQ, compression,
  sidechain, vocal tuning, Melodyne, music theory, harmony, chord progression, genre production,
  vocal harmony, backing vocals, harmony stack, harmony interval,
  stem separation, source separation, vocal isolation, instrumental, karaoke, demucs, roformer,
  音频修复, 人声修复, 音质修复, 补频, 补带宽, 去底噪, 去混响, 干声处理,
  分轨, 提取人声, 提取伴奏, 去人声, 分离和声, 伴奏分离, 扒轨,
  混音, 母带, 响度, 插件手册, 乐理, 编曲, 流派, 和声编配, 和声降几个半音,
  和声类型, 伴唱, 叠唱, 上游更新, 替代方案.
license: MIT (integration); upstream components are MIT / Apache-2.0 / BSD-3 / AGPL-3.0 / CC BY-SA 4.0, see notice-source.md
metadata:
  version: "1.0.0"
  # 1.1.0 增加分轨路由层（scripts/sep/）
  created: "2026-11-16"
  merged_from: "luzzy-music_mix 1.1.0 (知识层 + 离线 CLI，DAW/MCP 部分按要求排除)"
  scope: "offline audio restoration + offline audio CLI + mixing/mastering/plugin/theory knowledge"
  upstream_model: "smulelabs/smule-renaissance (MIT)"
---

# luzzy-audio-tool

> 一个技能，两个执行面 + 五层知识。
> 定位：**能动手的文件处理** + **先查证据的知识库**，两者不混为一谈。

## 0 先看这一页

| 你要做的事 | 走哪条 | 证据要求 |
|---|---|---|
| 修一段人声/干声音质 | §2 AI 修复 | `env_check` 全绿 + `compare_spectra` 前后对比 |
| 探测/测量/切割/拼接/抽音轨/降噪一个文件 | §3 离线 CLI | 单条 JSON + 退出码 + 输出哈希 |
| 分人声/伴奏/和声/四轨/六轨 | §3.5 分轨路由 | `realtime_x` + 输出文件清单 |
| 怎么混音/母带/插件怎么调/乐理/流派 | §4 知识路由 | 引用适用条件与来源文档 |
| 检查上游更新、找更好的开源替代 | §6 更新机制 | 实测 star/提交/许可，未取到写 UNVERIFIED |

找不到入口：`references/00-index.md`（总索引）。

## 1 硬规则（先读）

1. **两条管线的解释器不同**，别混：
   `restore_vocal.py` 走 `config/python_path.txt`（带 torch）；
   `audio_cli.py` 走命令行里的 `python`（带 numpy/scipy/soundfile）。
2. **AI 修复会改写频谱**。整曲混音进来会被压掉低频（实测 0–100 Hz 占比 19.7%→0.1%），
   它的设计输入是人声干声。别拿它当母带/编曲工具。
3. **纯降噪不要用修复模型**：`denoise` 只压噪声、不补带宽；`restore` 会生成内容。二者不能互相冒充。
4. **不覆盖输入**。AI 修复默认输出 `<原名>_restored.wav`；CLI 默认拒绝覆盖，须显式 `--overwrite`。
5. **不许口头验收**。听感由人确认，数字由 `compare_spectra.py` / `loudness` 给。
6. **未跑的一律 `NOT_RUN`**，跑过但证据不足写 `NOT_VERIFIED`，只有实测数字写 `MEASURED`。
7. **知识回答 ≠ 已执行处理**。混音建议来自手册，不代表工程被改过。
8. **本技能没有 DAW 控制能力**（Studio One / Fender MCP 部分已按要求排除）。

## 2 执行面一：AI 人声修复

```bat
scripts\env_check.bat                         :: 先自检；出现 FAIL 就不要往下跑
restore.bat  D:\x\vocal.wav                   :: -> vocal_restored.wav
restore.bat  vocal.m4a -o D:\out\fixed.wav --json
python scripts\compare_spectra.py before.wav after.wav --start 40 --dur 20
```

管线：ffmpeg 解码 → 48 kHz 单声道 → 60 Hz 高通 → 全局峰值归一 → 分块（重叠 16 s，块起点对齐 STFT hop）
→ Renaissance 逐块推理 → 重叠区线性交叉淡化 → 32-bit float WAV。

关键参数：`--chunk-seconds`（默认 180，`0`=整段）、`--overlap-seconds`（≥8）、`--device auto|cuda|cpu`。

预算（RX 6800 XT 16 GiB fp16，实测）：约 **1.8 GB 显存 / 分钟音频**；17.8–18.5× 实时；CPU 约 3.2×。

验收四件事（缺一不可）：16–20 kHz 是否抬升、0–100 Hz 是否被压（正常）、电平是否贴 1.0、
**人耳**是否刺/糊/气声丢失。细节：`references/02-measured-baseline.md`。

## 3 执行面二：离线音频 CLI

```bat
cd /d <技能根目录>
python scripts\audio\audio_cli.py env
python scripts\audio\audio_cli.py probe   "D:\x\a.wav"
python scripts\audio\audio_cli.py loudness "D:\x\a.wav"
python scripts\audio\audio_cli.py cut     "D:\x\a.wav" --start 1 --end 2
python scripts\audio\audio_cli.py denoise "D:\x\a.wav" --filter afftdn
```

11 个命令：`env / probe / analyze / loudness / transcribe / tts / cut / concat / extract-audio / denoise`。
stdout 恰好一条 JSON；退出码 `0/2/3/4/5` 即结论。`transcribe` 与 `tts` 当前恒为 `NOT_RUN`（未配后端）。

路由与踩坑：`references/04-audio-cli.md`；完整契约：`scripts/audio/README.md`。

## 3.5 执行面三：分轨（按任务自动选模型）

**你只说需求，不用挑模型。** 入口只有一个：

```bat
python scripts\sep\separate.py --list-tasks          :: 看有哪些任务
python scripts\sep\separate.py --state               :: 看环境就绪情况
python scripts\sep\separate.py --task vocals        --input song.wav
python scripts\sep\separate.py --task four_stems    --input song.wav
python scripts\sep\separate.py --task backing_vocals --input song.wav
```

| 你说的话 | 路由到 | 实测 |
|---|---|---|
| 把人声分出来 / 提取人声 | `vocals` → BS-RoFormer | 1.57–1.71× 实时，4.18 GB |
| 只要伴奏 / 去人声 | `instrumental` → BS-RoFormer | 同上 |
| 分四轨（鼓/贝斯/其他/人声） | `four_stems` → htdemucs | **9.51×**，695 MB |
| 分六轨（加钢琴吉他） | `six_stems` → htdemucs_6s | 六轨可出，钢琴不可用 |
| 分和声 / 伴唱 | `backing_vocals` → 两遍（先提人声再拆主唱/和声） | 0.76×，7.5 GB，和声轨含主唱残留 |

**必须用带 ROCm torch 的解释器**（本机路径见 `references/00-environment.md`）。
用系统 python 会因 CPU torch 慢 20 倍以上（RoFormer 实测 0.07× vs 1.71×）。

**和声要分两遍**：先用 BS-RoFormer 抽出人声，再对干声跑 karaoke 模型 ——
它的 `Instrumental` 输出就是和声（因为输入里已经没有音乐了）。
实测主唱保真 73%、和声回收仅 24%，所以**主唱轨可用，和声轨只能当参考**。

**另外两条硬限制**：

1. 钢琴轨不可用：官方 README 自认「a lot of bleeding and artifacts」，第三方 SDR 仅 2.23。
2. SCNet（4 轨最高分 10.08）在本机 ROCm 上崩溃（MIOpen batchnorm solver），已放弃。

完整说明与证据：`references/10-separation-routing.md`。

## 4 知识层路由

| 问题 | 先读 |
|---|---|
| 混音顺序、诊断、起手值 | `references/mixing/00-principles.md`（路由：`references/05-mixing-mastering.md`） |
| 人声调音 / comping / Melodyne | `references/mixing/vocal-editing-agent.md` |
| 某流派怎么做 | `references/mixing/genre-catalog.md` |
| Waves / FabFilter / iZotope 参数 | `references/plugin-docs/<vendor>/catalog.md`（路由：`references/06-plugin-manuals.md`） |
| 和弦 / 调式 / 分析 | `references/theory/00-principles.md`（路由：`references/07-theory-composition.md`） |
| 人声和声 / 和声降几个半音 / 和声类型 | `references/theory/vocal-harmony.md` |
| 上游仓库原文 | `references/upstream/`（名录：`references/09-upstream.md`） |

**「和声降几个半音」不能给固定数字。** 三度在 3 与 4 半音之间随音级跳，
C 大调里固定 −3 有 3 个音级是错的（E/A/B）。
正确流程是「标和弦 → 分 anchor/filler → anchor 上用另一个和弦音」。
完整半音表、四小节反例、SATB 规则、混音参数、与分轨的关系全在
`references/theory/vocal-harmony.md`。

## 5 混音决策要点（起手值，不是定律）

| 项 | 起手值 |
|---|---|
| 增益分级 | 插件输入 −18 dBFS 平均，峰值 −12…−6；总线 −6 |
| 人声压缩 | 3:1，attack 10–30 ms，release 80–200 ms，GR 2–4 dB |
| Kick/Bass 侧链 | 3–6 dB，attack 1–5 ms，release 80–150 ms |
| 混响 | plate 1–2 s，预延迟 20–40 ms，send 100% wet |
| 响度目标 | Spotify/YouTube −14 LUFS，Apple −16 LUFS，true peak ≤ −1 dBTP |

诊断顺序：平衡 → 低频 → mud(200–500 Hz) → 掩蔽(2–5 kHz) → 动态 → 空间 → 响度。
**没有分轨只能母带，不能混音。**

## 6 更新机制（用户提到「检查上游更新」时必须两件事并行）

```
用户说「检查上游更新 / 有没有更好的方案」
  ├─ A 上游同步：api.github.com/repos/<r> 查 stars/pushed_at/archived/license
  └─ B 替代搜索：按功能域找 star 更高、质量更好、同等功能的开源仓库
       → 四个结论之一：替换 / 补充 / 观望 / 不换
```

**只做 A 算未完成。** 输出格式、字段口径、功能域对照表、当前已知风险项（demucs 已归档、
coqui 停更、上游音乐仓普遍 0–3★）全部在 `references/08-update-protocol.md`。

硬要求：star/提交/许可必须来自实际响应，拿不到写 `UNVERIFIED`；不许估算、不许拿 star 数当质量结论。

## 7 故障速查

| 症状 | 处理 |
|---|---|
| `No module named 'torch'` | `config/python_path.txt` 指向错，改到带 torch 的 venv |
| CLI 返回 `NOT_RUN` + 退出码 3 | 缺 numpy/scipy/soundfile 或 ffmpeg；先跑 `env` |
| `Invalid data found when processing input`（连 WAV 都打不开） | `LUZZY_FFMPEG` 指向裁剪版（无 wav demuxer）。`ffmpeg_locator.py` 会自动跳过，`python scripts/ffmpeg_locator.py` 可查 |
| `TorchCodec is required` | 别用 `torchaudio.load`；本技能已全量绕开 |
| `MIOpen: Error [EvaluateInvokers]` | gfx1030 回退路径，忽略；数值正常 |
| 长文件 OOM | `--chunk-seconds 120`；脚本有自动二分兜底 |
| 分块接缝有啪声 | 块起点没对齐 hop 或重叠 <6 s；用内置脚本别自写 |
| 低频没了/伴奏被压 | 喂了整曲，属用法错误；先分轨取干声 |
| cmd 中文乱码 | 用 `restore.bat`（内含 `chcp 65001`）或先 `chcp 65001` |

完整故障树：`references/03-troubleshooting.md`。

## 8 文件地图

```
luzzy-audio_tool/
├── SKILL.md                      本文件（入口）
├── README.md                     安装/更新/目录结构
├── notice-source.md              上游来源、许可、SHA-256（权威登记）
├── restore.bat                   人声修复入口（读 config/python_path.txt）
├── config/python_path.txt        修复用解释器路径
├── bin/ffmpeg.exe                自带 ffmpeg（修复管线用）
├── scripts/
│   ├── restore_vocal.py          AI 修复主入口
│   ├── env_check.py / .bat       修复侧环境自检
│   ├── compare_spectra.py        A/B 频谱与电平对照
│   ├── build_index.py            生成 references/INDEX.generated.md
│   ├── doctor.py                 索引/链接/结构一致性自检
│   └── audio/                    离线音频 CLI（audio_cli.py / common.py / dsp.py / README.md / tests）
├── vendor/smule-renaissance/     上游模型原文（逐字，MIT）+ weights/
└── references/
    ├── 00-index.md               总索引
    ├── 01-selection-matrix.md    候选模型选型 + 2026-11 实测复核
    ├── 02-measured-baseline.md   性能/显存/一致性/频谱实测
    ├── 03-troubleshooting.md     故障树
    ├── 04-audio-cli.md           离线 CLI 路由
    ├── 05-mixing-mastering.md    混音/母带/流派路由
    ├── 06-plugin-manuals.md      插件手册路由
    ├── 07-theory-composition.md  乐理/作曲路由
    ├── 08-update-protocol.md     更新机制（上游同步 + 替代搜索）
    ├── 09-upstream.md            上游仓库名录
    ├── INDEX.generated.md        自动生成的统计
    ├── 00-environment.md         本机环境事实与换机器清单
    ├── mixing/ theory/           整合层知识
    ├── plugin-docs/              厂商手册（Waves/FabFilter/iZotope）
    └── upstream/                 10 个上游仓库原文
```

## 9 验证状态（诚实记录）

- **已实测（本机）**：修复侧环境自检全绿；149.5 s 单块 17.8–18.5×；448.4 s 三块 18.1×/6.4 GB；
  分块与整段一致性（重叠 16 s 峰值差 0.77%）；A/B 频谱表；`restore.bat` 端到端。
  CLI 侧 `env` exit 0 全 ready；`audio_cli.py --help` 单条 JSON；
  CLI 全链路（probe/loudness/cut）在 8 s 测试音频上 exit 0。
  合并后回归：真实人声干声 202.63 s → 2 块、11.283×、4,248.9 MB、16–20 kHz +8~9 dB
  （通路 `MEASURED`，效果 `NOT_RUN`，见 `references/02` 第 6 节）。
- **NOT_RUN**：真实人声的听感验收（未试听）；与 DeepFilterNet/voicefixer 的对照听测；
  `transcribe`/`tts` 实际执行；视频容器 probe；本技能合并后的失败基线测试
  （`luzzy-distill_skill` Mode E 要求）。
- 任何「听起来变好了」的结论，必须由人听过之后才能写。
