# 04 · 离线音频 CLI 路由（scripts/audio）

> 这是**文件级**工具链：只读写你显式给出的文件，不启动 DAW、不改配置、不安装依赖、不上传任何音频。
> 完整命令契约与测量口径：`scripts/audio/README.md`（权威，逐字保留）。本页只负责「什么任务用哪个命令」。

## 1 三十秒上手

```bat
cd /d D:\.Luzzy\Tool\.skills\luzzy-audio_tool
python scripts\audio\audio_cli.py env
python scripts\audio\audio_cli.py probe "D:\x\vocal.wav"
python scripts\audio\audio_cli.py loudness "D:\x\vocal.wav"
```

`env` 三项（numpy / scipy / soundfile）不是 `ready` 就先修环境，别急着跑别的命令。

## 2 任务 → 命令

| 任务 | 命令 | 依赖 | 备注 |
|---|---|---|---|
| 确认环境可用 | `env` | 标准库 | 报 ready/unavailable，`auto_install=false` |
| 读真实容器/轨道信息 | `probe <file>` | soundfile 或 ffprobe | 不按扩展名猜内容 |
| 节拍/调性/频谱/分段电平 | `analyze <file>` | numpy+scipy+soundfile | 低置信标 `NOT_VERIFIED`；不识别乐器 |
| 响度（LUFS/LRA/dBTP） | `loudness <file>` | numpy+scipy+soundfile | BS.1770-4 现算 K-weighting |
| 按秒精确切割 | `cut <file> --start S --end S` | 同上 | 采样级边界，回报 `sample_accurate` |
| 拼接同格式音频 | `concat <a> <b> [...]` | 同上 | 采样率/声道不一致直接报错，不静默重采样 |
| 从视频/容器抽音轨 | `extract-audio <media>` | ffmpeg+ffprobe | 无音轨直接失败 |
| 降噪 | `denoise <media> --filter afftdn\|anlmdn\|arnndn` | ffmpeg+ffprobe | `arnndn` 必须给 `--model` |
| 转写 / TTS | `transcribe` / `tts` | 需后端 | 当前恒为 `NOT_RUN`（未配置后端） |

## 3 三条硬规矩

1. **一次一条 JSON**：stdout 恰好一条，诊断走 stderr。别用 `--json` 之外的解析方式猜结果。
2. **输出先原子提交**：先写隐藏临时文件、回读校验、再提交；默认绝不覆盖输入，同名必须 `--overwrite`。
3. **退出码即结论**：`0` 成功、`2` 用法错、`3` 依赖缺失、`4` 处理失败、`5` 复核失败。非 0 一律 `NOT_RUN`。

## 4 与 AI 修复的分工

| 需求 | 用哪个 |
|---|---|
| 只想压噪声，不想生成任何东西 | `audio_cli.py denoise` |
| 要补 16 kHz 以上、去混响、修「糊」 | `restore.bat`（生成式模型） |
| 先降噪再修复 | `denoise` → `restore.bat` 串联，省算力 |

**不要**用 `denoise` 冒充「音质修复」：它只压噪声，不会补带宽。

## 5 解释器说明（容易踩）

- CLI 用**命令行里那个 `python`**；本机实测 `3.13.17`，numpy `2.5.4` / scipy `1.18.1` / soundfile `0.14.0`。
- `restore_vocal.py` 用 `config/python_path.txt` 里的 venv（带 torch，无 soundfile）。
- 两者不是同一个解释器。混用会得到 `ModuleNotFoundError` 或依赖缺失的退出码 3。

## 6 ffmpeg 来源

`LUZZY_FFMPEG` / `LUZZY_FFPROBE` 环境变量 → PATH → 无。本机这两个 User 级变量已持久化指向 `6.1.1`。
技能另有自带的 `bin/ffmpeg.exe`（9.0.2，GPL v3 构建），那是给 `restore_vocal.py` 用的，CLI 不读它。

## 7 未验证项

| 项 | 状态 | 原因 |
|---|---|---|
| 实际转写、实际 TTS | `NOT_RUN` | 未配置后端/引擎 |
| LUFS 与独立参考表交叉校准 | `NOT_VERIFIED` | 未装 pyloudnorm |
| A/B 主观听感 | `NOT_VERIFIED` | 无试听证据 |
| 视频容器 probe | `NOT_RUN` | 本轮未造视频 fixture |

完整清单见 `scripts/audio/README.md` 第 6 节。
