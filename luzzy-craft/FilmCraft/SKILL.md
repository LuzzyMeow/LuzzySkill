---
name: filmcraft
description: |
  FilmCraft 视频剪辑技能总入口与索引（FilmCraft 0.20.1，纯 Rust，离线运行，原生 .fcproj 工程）。
  当用户要求剪视频、做粗剪、转写视频、生成字幕、区分说话人、导出 EDL/成片时，先读本文件，
  再按索引进入对应子技能。内含三个子技能：asr-local（本地词级语音识别）、speaker-diarize
  （本地说话人分离）、game-roughcut（3–5 小时游戏实况的自动粗剪全流程）。
  也适用于“把这场游戏录像剪个第一版”“把跑图和菜单剪掉”“挑出搞笑和高光”“给视频配 SRT 字幕”。
  English triggers: filmcraft, video editing, rough cut, first cut, transcribe video, word-level
  transcript, subtitle generation, speaker diarization, game recording highlight cut, EDL export,
  fcproj, timeline edit.
license: MIT (glue scripts in skills/); FilmCraft binary itself is Apache-2.0/MIT, see LICENSE-APACHE, LICENSE-MIT and NOTICE in this folder
metadata:
  version: "0.1.0"
  created: "2026-11-24"
  updated: "2026-11-24"
  app_version: "FilmCraft 0.20.1"
  portable: "true — copy the whole FilmCraft folder; scripts resolve all paths from __file__"
---

# FilmCraft · 剪辑技能总入口

> 一个可整体搬走的 FilmCraft 工作目录：`filmcraft-cli.exe` + 三个子技能 + 本地模型。
> 不写死盘符、运行时不依赖网络、模型随技能目录一起复制。

## 0 · 先读这一段

- **本目录就是完整技能包**。复制整个 `FilmCraft/` 文件夹到任何位置，子技能仍可用。
- 脚本用 `Path(__file__).resolve()` 定位自己和同级技能；只有找不到 CLI 时才读 `FILMCRAFT_CLI`，
  找不到其他技能时才读 `LUZZY_SKILLS_DIR`。不要在新的文档或脚本里写死 `D:` 路径。
- 本技能包负责“**从原始素材到第一版可看粗剪**”。精剪、转场、调色、字幕样式、音效、配乐
  不在本包的职责内，应在 FilmCraft GUI 打开 `.fcproj` 后由人完成。

## 1 · 子技能索引

| 子技能 | 什么时候进入 | 入口 | 主要产出 |
|---|---|---|---|
| **asr-local** | 需要视频/音频的**词级转写**、SRT、纯文本；要给 FilmCraft 导入转写 | [`skills/asr-local/SKILL.md`](skills/asr-local/SKILL.md) | `transcript.json` / `.srt` / `.txt` |
| **speaker-diarize** | 需要知道**谁在说话**（多人解说、联机、语音聊天），或要把说话人标签写进转写 | [`skills/speaker-diarize/SKILL.md`](skills/speaker-diarize/SKILL.md) | `diarization.json`、`transcript_speakers.json` |
| **game-roughcut** | **3–5 小时游戏实况**要剪出第一版；挑高光/搞笑点；去掉跑图、菜单、加载、沉默 | [`skills/game-roughcut/SKILL.md`](skills/game-roughcut/SKILL.md) | `edit-plan.json`、`.fcproj`、`.edl`、`.mov`、`.srt`、`.txt` |

**路由规则（不要混用）：**

1. 只是“把这段视频转成文字/字幕文件” → 只进 **asr-local**。
2. “这段有几个人在说话/分清谁说的” → **asr-local → speaker-diarize**。
3. “把这场游戏录像剪一下/剪出高光/粗剪” → 直接进 **game-roughcut**，它会按需调用前两个子技能。
4. “普通剪辑、加转场、调色、做字幕样式” → 不用本包脚本，直接用 FilmCraft CLI / MCP / GUI。

## 2 · FilmCraft 速查

- 可执行文件：`FilmCraft/filmcraft-cli.exe`（与本文件同级；也接受 `FILMCRAFT_CLI` 环境变量）。
- 命令格式：`filmcraft-cli.exe exec <command-id> key=value ...`，或 `filmcraft-cli.exe run <script.jsonl>`。
- 时间单位：**tick**，1 秒 = `254,016,000,000` ticks（90 fps 也能整除）。脚本里的 `common.ticks(seconds)` 已封装。
- 常用命令：

| 命令 | 作用 |
|---|---|
| `file.newProject {"name":...}` | 新建 .fcproj |
| `file.import {"paths":[...]}` | 导入源媒体（不拷贝，引用原文件） |
| `file.newSequence {"name","width","height","fps","sampleRate","video":3,"audio":3}` | 新建空序列（**不要带 fromItem**） |
| `timeline.place {"item":1,"track":"V1","audioTrack":"A1","time":tick,"sourceIn":tick,"duration":tick,"video":true,"audio":true}` | 把源片段放到时间线 |
| `edit.cut` / `edit.rippleDelete` | 切开 / 波纹删除 |
| `file.save {"path":...}` | 保存工程 |
| `file.exportEdl {"path":...}` | 导出 EDL |
| `file.exportMedia {...}` | 导出成片（format 用 `h264`，不是 `mov`） |
| `transcript.set {"item":1,"transcript":{...}}` | 导入词级转写（speaker 用数组整数索引） |

- GUI 打开 `.fcproj` 即可做后续精剪；工程引用源素材，**不要移动或删除源文件**。
- 本 build 的 `transcript.generate` 不可用（`speech_available=false`）；转写一律走 asr-local。

## 3 · 目录结构

```text
FilmCraft/
  SKILL.md                     ← 本文件（总索引）
  filmcraft-cli.exe
  skills/
    requirements.txt               ← Python 依赖清单
    asr-local/
      SKILL.md
      models/faster-whisper-medium/   ← whisper medium 权重（约 1.5 GB）
      scripts/{common.py,extract_audio.py,transcribe.py}
    speaker-diarize/
      SKILL.md
      models/                        ← pyannote 分割 + CAM++ 嵌入（约 35 MB）
      scripts/{diarize.py,assign_speakers.py}
    game-roughcut/
      SKILL.md
      scripts/{scan_audio.py,build_candidates.py,show_transcript.py,plan_report.py,
               inspect_plan_bounds.py,build_subtitles.py,render_cut.py,verify_cut.py,
               find_audio_skill.py}
      reference/
```

## 4 · 共同约定与坑

1. **空参数不要执行未知命令。** 对不熟悉的 FilmCraft 命令先用 `filmcraft-cli.exe describe <id>` 看参数；
   空参数 `command_run` 可能创建默认序列或改工程。
2. **`file.newSequence` 不要带 `fromItem`。** 带了会把整条源素材预填到时间线，成片尾部多出全片。
3. **`file.exportMedia` 的 `format` 枚举没有 `mov`。** 用 `"format":"h264"`；即使路径写 `.mov`，
   FilmCraft 也会输出 `.mov.mp4`，`render_cut.py` 会自动改名回 `.mov`。
4. **导出不会自动带字幕烧录。** 本包生成独立 `.srt`；是否烧录或导入 FilmCraft 字幕轨由用户后续决定。
5. **每次成片都要过 `verify_cut.py`**，并打开 2%/50%/98% 三帧确认是游戏画面；不要仅凭导出成功就宣布完成。
6. **模型权重在技能目录内**，不要依赖 `~/.cache`；`HF_HOME` 等环境变量不应影响已下载模型的使用。

## 5 · 环境依赖（换机/复制后先看）

本包脚本是 Python 胶水，不包含 Python 运行时和第三方库；模型权重已包含。换机后执行：

```powershell
python -m pip install -r skills/requirements.txt
```

- 已验证：Windows 10/11 + Python 3.13 + `faster-whisper 1.2.1` + `sherpa-onnx 2.0.3` + `soundfile` + `numpy` + `av`（`av` 由 faster-whisper 依赖带入）。
- FFmpeg：优先用 `imageio-ffmpeg` 自带二进制（`extract_audio.py` 会自动找）；也可设 `FFMPEG` 环境变量指向 `ffmpeg.exe`。
- GPU 不是必需：默认 CPU int8；有 CUDA 可给 `transcribe.py` 传 `--compute-type float16`（需自行装对应 CUDA 版 CTranslate2）。
- `torch`、`openai-whisper`、`pyannote.audio` 都不需要。

## 6 · 维护

- 新增子技能：在本文件 §1 表格加一行，并在子技能自己的 `SKILL.md` 写清输入、输出、命令和失败处理。
- 修改脚本后至少跑一次对应子技能的“最小验证”，在 `SKILL.md` 的验证记录里更新日期与结果。
- 保持所有脚本 UTF-8 输出（`common.py` 已统一 `sys.stdout.reconfigure`），否则 Windows 控制台会乱码。
