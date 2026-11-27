---
name: asr-local
description: |
  本地离线词级语音识别子技能（faster-whisper medium，int8 推理，权重随技能目录携带）。
  把视频/音频转成带词级时间戳的 transcript.json、SRT 和纯文本；可作为 FilmCraft
  transcript.set 的输入，也可作为说话人分离与长视频粗剪的证据层。
  触发词：语音识别、转写、字幕文本、词级时间戳、whisper、faster-whisper、ASR、SRT、transcript。
  English triggers: local ASR, speech-to-text, word-level transcription, generate SRT,
  faster-whisper, transcribe video/audio, offline transcription.
license: MIT (glue scripts); model weights follow their upstream licenses
metadata:
  version: "0.1.0"
  created: "2026-11-24"
  updated: "2026-11-24"
  model: "Systran/faster-whisper-medium (CTranslate2, int8 compute)"
---

# ASR Local · 本地词级转写

> 目标：**完全离线**地把 3–5 小时游戏录像转成可检索、可对齐的词级文字，不改动源素材。

## 1 · 能力与边界

- 做：视频/音频 → 16 kHz 单声道 WAV → 词级 `transcript.json` + `.srt` + `.txt`。
- 做：长音频分块（默认 15 分钟一块、4 秒重叠）、断点续跑、中文标点与断句。
- 不做：说话人区分（交给 `speaker-diarize`）、字幕样式、翻译、实时麦克风。

## 2 · 模型与文件

```text
skills/asr-local/
  SKILL.md
  models/faster-whisper-medium/     ← 随本技能携带，约 1.5 GB（model.bin 1.46 GB）
    config.json  model.bin  tokenizer.json  vocabulary.txt
  scripts/
    common.py          ← 路径解析、FFmpeg 查找、tick 换算、UTF-8 输出
    extract_audio.py   ← 任意媒体 → 16 kHz mono WAV（默认 mid 中置提取）
    transcribe.py      ← faster-whisper 词级转写（默认 medium / int8 / CPU）
```

- 模型是 CTranslate2 格式，**不需要联网、不需要 HuggingFace token**。
- 默认 `compute_type=int8`，内存占用明显低于 float32；CPU 6 核实测约 **0.21× 实时**
  （90 秒素材 18.7 秒；3 小时约 37 分钟；5 小时约 62 分钟）。
- 若换到有 CUDA 的机器，可加 `--compute-type float16` 并把 `--threads` 交给 GPU；
  模型文件不变。

## 3 · 快速开始

在 `FilmCraft/` 目录下执行（路径按实际工程调整）：

```powershell
# 1) 抽 16 kHz 单声道音频（mid = (L+R)/2，对游戏解说通常最稳）
python skills/asr-local/scripts/extract_audio.py "D:/recordings/session.mov" "work/audio16k.wav" --mode mid

# 2) 词级转写；--language auto 让模型自己判断，已知中文可写 zh
python skills/asr-local/scripts/transcribe.py --input "work/audio16k.wav" --out-dir "work" --language auto

# 3) 只想看某段文字
python skills/game-roughcut/scripts/show_transcript.py --transcript "work/transcript.json" --from 600 --to 900
```

输出（`--out-dir` 下）：

| 文件 | 内容 |
|---|---|
| `transcript.json` | 完整结构化转写：`source`、`audio`、`model`、`language`、`duration_s`、`segments[]`（每段含 `start/end/text/words[]`，每个 word 含 `text/start/end`） |
| `transcript.srt` | 可直接播放器/剪辑软件导入的字幕 |
| `transcript.txt` | `[HH:MM:SS.mmm] 文本` 的纯文本，便于 grep |
| `chunks/` | 分块缓存，`--resume`（默认开启）复用 |

## 4 · 长视频策略（重要）

- 默认 `--chunk-seconds 900`、`--overlap-seconds 4`。每块独立转写后在重叠区做词级合并，
  不会在 15 分钟边界吞字。
- 中途被打断/关机：直接重跑同一条命令，已完成的块会从 `chunks/` 复用。
- 3–5 小时素材建议用后台任务跑，不要阻塞；每完成一块会打印进度。
- 温度/显存不是问题：faster-whisper 的 VAD 会跳过静音，游戏菜单的长时间无声不会拖慢太多。

## 5 · 与其他子技能/ FilmCraft 的衔接

- 转写结果要导入 FilmCraft：用 `transcript.set`，`start/end` 需换成 tick：
  `int(round(seconds * 254016000000))`。可直接用 `common.ticks()`。
- 需要说话人标签：先跑本技能，再跑 `speaker-diarize/scripts/assign_speakers.py`。
- 做游戏粗剪：把 `transcript.json` 或 `transcript_speakers.json` 交给 `game-roughcut`。

## 6 · 音频前端建议

- **默认用原轨的 mid 提取**：游戏解说通常在中置，背景音乐左右声道反相时会被部分抵消，
  Whisper 对残留 BGM 有较强鲁棒性。
- 若人声只在左/右声道：改用 `--mode left` 或 `--mode right`。
- 若对白被爆炸/枪声压得很厉害：先用本机音频技能做轻量人声增强（见 `game-roughcut` 的
  “可选音频增强”），再转写；不要默认做重型人声分离，3–5 小时全量代价过高。
- 不建议为了转写把采样率降到 8 kHz：会损失辅音，中文识别明显变差。

## 7 · 常见问题

| 现象 | 原因 / 处理 |
|---|---|
| `TypeError: open() got an unexpected keyword argument 'metadata_errors'` | 旧版走 PyAV 解码；本目录脚本已改为把 float32 numpy 数组直接传给 `model.transcribe()`，不会触发。不要改回传文件路径。 |
| `ffmpeg not found` | 设置 `FFMPEG=/path/to/ffmpeg.exe`，或安装 `imageio-ffmpeg`（common.find_ffmpeg 会自动找自带二进制）。 |
| 模型加载报 `model.bin` 不存在 | 确认 `models/faster-whisper-medium/` 完整；或用 `--model` 指向其他 faster-whisper 模型目录。 |
| 中文输出乱码 | 脚本已统一 UTF-8；若在旧终端看，先 `chcp 65001`。 |
| 识别语言不对 | 明确传 `--language zh`（或 en/ja）；`auto` 只看开头几秒，游戏开场音乐可能误判。 |
| 想更快 | 降低 `--beam-size`（默认 5 → 3）、确保没有其他 CPU 任务；模型换 small 会明显掉准确率，不建议。 |
