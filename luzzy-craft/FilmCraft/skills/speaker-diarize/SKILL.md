---
name: speaker-diarize
description: |
  本地离线说话人分离子技能（sherpa-onnx：pyannote segmentation-3.0 + 3D-Speaker CAM++ 嵌入）。
  给 16 kHz 单声道音频打“谁在说话”的段落标签，并把标签合并到词级转写里。
  适合多人游戏解说、联机语音、语音聊天、访谈。触发词：说话人分离、说话人识别、
  谁在说话、区分说话人、diarization、speaker、多人解说。
  English triggers: speaker diarization, who spoke, speaker labels, multi-speaker transcript,
  sherpa-onnx, offline diarization.
license: MIT (glue scripts); segmentation model MIT (CNRS), CAM++ model follows 3D-Speaker terms
metadata:
  version: "0.1.0"
  created: "2026-11-24"
  updated: "2026-11-24"
  engine: "sherpa-onnx 2.0.3 OfflineSpeakerDiarization"
---

# Speaker Diarize · 本地说话人分离

> 目标：在不上传音频、不装 pyannote.audio 全套依赖的前提下，给长录像打出说话人段落，
> 并让每个词都带上 `说话人N` 标签。

## 1 · 能力与边界

- 做：16 kHz mono WAV → `diarization.json`（说话人段落 + 每人总时长）。
- 做：把段落标签按最大重叠合并到 `transcript.json` 的每个 word/segment → `transcript_speakers.json`。
- 不做：声纹注册/身份识别（只区分“说话人1/2/3”，不认名字）、重叠说话分离（两人同时说会归给能量较高的一路）、
  音乐/音效分类。
- 本机模型：`pyannote-segmentation-3-0`（MIT，CNRS）约 6.0 MB（int8 1.5 MB）+
  `3dspeaker_speech_campplus_sv_zh-cn_16k-common.onnx`（约 28 MB）。

## 2 · 快速开始

```powershell
# 1) 先有 16 kHz mono WAV（没有就用 asr-local 的 extract_audio.py）
python skills/asr-local/scripts/extract_audio.py "D:/recordings/session.mov" "work/audio16k.wav" --mode mid

# 2) 分离说话人；max-speakers 是硬上限，先问用户有几个人
python skills/speaker-diarize/scripts/diarize.py "work/audio16k.wav" "work/diarization.json" --max-speakers 4 --threshold 0.78

# 3) 把标签写进词级转写
python skills/speaker-diarize/scripts/assign_speakers.py "work/transcript.json" "work/diarization.json" "work/transcript_speakers.json"
```

输出：

- `diarization.json`：`duration_s`、`speaker_count`、`speaker_map`（每人秒数）、`segments[]`（`start/end/speaker/speaker_id`）。
- `transcript_speakers.json`：原 transcript 的每个 segment 增加 `speaker`，每个 word 尽量也带 `speaker`。
- 控制台摘要：各说话人总时长、段数。

## 3 · 参数怎么定

| 参数 | 建议 |
|---|---|
| `--max-speakers` | **每次运行前问用户**。默认 4；联机 2–4 人常见，单人解说填 1。超限时内部会强制聚成该簇数。 |
| `--threshold` | 默认 0.75。原始混合音轨音乐/音效多，可升到 **0.78–0.85** 减少假簇；人声干净可降到 0.70。 |
| `--threads` | 默认 4；CPU 6 核可给 4–5，留核给系统。 |
| `--min-duration-on/off` | 默认 0.3/0.5 秒；游戏短促惊呼多可降到 0.2/0.4。 |

实测：90 秒素材 4.1 秒跑完（约 0.045× 实时），3 小时约 8 分钟，5 小时约 13 分钟。
分离本身是 CPU 推理，不需要 GPU。

## 4 · 游戏录像的现实建议

1. **第一遍直接跑原始混合轨**：能区分主要解说声，但 BGM 和爆炸声会产生假说话人。
   如果结果里出现很多 1–2 秒的“幽灵说话人”，提高 `--threshold` 或降低 `--max-speakers`。
2. **要更准，只对候选窗做人声分离**：等 `game-roughcut` 生成候选窗后，用本机音频技能
   （用 `find_audio_skill.py` 动态找，不要写死路径）对候选窗做 vocals 分离，再对分离后的
   人声轨跑本脚本；两条轨时间轴一致，标签可以直接按时间映射回原转写。
   **不要对 3–5 小时全量做重型分离**——纯 CPU 可能需要数小时，收益只在候选片段。
3. **单人解说不用跑**：直接给 transcript 加 `speaker="说话人1"` 即可（或省略 speaker 字段）。
4. **多人同时说话**：本引擎会归并到其中一个说话人；粗剪阶段可接受，精剪时人工核对。

## 5 · 与 FilmCraft 的衔接

- FilmCraft 的 `transcript.set` 需要 `speakers` 数组 + 每个 word 的 `speaker` 整数索引。
  `build_subtitles.py` 已自动把 `说话人N` 映射成索引并写入 `.transcript.json`。
- 若只导 filmcraft 工程不带字幕：至少导入 transcript 后，FilmCraft GUI 里能看到说话人分段，
  便于人工精剪。

## 6 · 常见问题

| 现象 | 处理 |
|---|---|
| `missing model: ...pyannote...` | 确认 `skills/speaker-diarize/models/` 下两个模型文件齐全。 |
| `expected 16 kHz wav` | 先用 `extract_audio.py` 转 16 kHz mono；不要直接喂 48 kHz 原始音轨。 |
| 说话人数量明显不对 | 先确认 `--max-speakers`；再调 `--threshold`；仍不对就只对候选窗做人声分离后重跑。 |
| 全是同一个说话人 | 检查音频是否单声道混合过度；试降低 threshold 到 0.65–0.70。 |
| 控制台中文乱码 | 脚本已 UTF-8；旧终端 `chcp 65001`。 |
