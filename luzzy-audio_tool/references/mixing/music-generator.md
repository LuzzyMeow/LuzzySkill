# music-generator 生成式音乐管线

> 完整源码/文档：`references/upstream/music-generator/`；README/AGENTS 原文：`music-generator-readme.md`、`music-generator-agents.md`。
> 适用：从文本 brief/score/video 生成音乐、渲染、混音、母带、质量门。

## 1. 它解决什么

LLM 生成音乐常见失败：机器人网格/随机混乱、低频 mud、和弦声部冲突、耳疲劳（粗糙度）、频谱掩蔽、和声无目标。
该管线用规则/测量逐项解决：

- 声部进行与旋律规则（级进、跳进恢复、半音解决、3D 螺旋张力）。
- 节拍树 syncopation 评估（4/4、3/4、6/8、5/4、7/8、12/8），拒绝机械与崩塌。
- 可测量 humanization：合奏 tempo drift 与个人 motor error 分离；鼓 push 随 tempo；velocity 与时长耦合；note-on/off 噪声。
- 粗糙度/掩蔽门：80–6000 Hz critical band、ERB 立体声掩蔽。
- 空间：per-stem azimuth、距离滤波、宽度、共享房间声学、可选 HRTF。
- Preset 驱动混音：音色/空间/总线/响度目标都在 JSON preset，不硬编码。

## 2. 7 段管线

```
[Brief / Prompt / Score]
 1. 作曲与声部进行   compose.py · theory.py · world.py
 2. 理论预检         pattern_audit.py
 3. Humanization     humanize.py
 4. 多引擎 stem 渲染 tinysoundfont · vocals.py · environment.py · spatial.py
 5. 混音/母带        mixer.py
 6. 心理声学质量门   quality_gate.py · naturalness_check.py · music21
 7. 认证发布打包     out/master_vNN.wav · stems/ · midi/ · ci_report.json
```

## 3. 8 步 Agent 工作流

| 步 | 动作 | 产物 |
|---|---|---|
| 1 | 建项目 | `direction/`、`presets/`、`scores/`、`out/`、`reports/`、`STATUS.md` |
| 2 | 研究风格 | `reports/research_<topic>.md` |
| 3 | 写 direction sheet | `direction/direction_<title>.json` |
| 4 | 配置 presets | instrument/vocal/space/mix JSON |
| 5 | 写 score | `scores/<title>_score.json` |
| 6 | 渲染 + 门禁 | `out/master_vNN.wav`、stems、midi、ci_report |
| 7 | 迭代修复 | 每次只改一个参数，最多 5 次，直到 0 FAIL |
| 8 | 验证交付 | `listen.py` + STATUS checklist |

## 4. 质量门

- 技术/心理声学错误可被门禁抓住；主观品味不能。
- 失败时保留 `out/_draft_master.wav`，不发布。
- 指标不是耳朵；最终仍需人听。

## 5. 关键参数/设计

- 默认 GeneralUser GS SoundFont；高保真需项目级 SFZ。
- 人声只生成元音纹理（choir/ooh/hum），无辅音/歌词。
- 非西方音阶/节奏是近似，需真实乐器 preset/录音。
- HRTF 需 `spatial.binaural: true`。
- 视频切点检测不处理渐变/溶解；对白按电平 duck，不按语义。

## 6. 可复用的混音规则

- 低频声部不要堆在中音 C 以下；开放排列避免小二度。
- 250–500 Hz 给 lead 留 pocket；pad/guitar/bass 不要同时占满。
- 用 critical band/ERB 检查粗糙度与掩蔽。
- 每个 stem 有 azimuth/距离/宽度；共享 room。
- 响度/true peak 写进 mix preset，不靠后期猜。

## 7. 命令

```bash
python scripts/setup_project.py
python scripts/setup_project.py --new-project my-project --title "My Track"
python scripts/pipeline.py my-project/scores/my_track_score.json --project my-project
python scripts/pipeline.py path/to/master.wav --check-only
python scripts/helpers/version_manager.py list --project my-project
python scripts/helpers/compress_mp3.py out/master_v01.wav -o my-track.mp3 -b 320k
```

## 8. 适用/不适用

**适用**：生成式配乐、视频 underscore、需要可重复质量门的批量音乐。
**不适用**：需要真人演唱、真实管弦乐细节、复杂视频语义同步。
