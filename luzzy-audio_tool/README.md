# luzzy-audio-tool

本地离线的音频工作包，三块内容：

| 层 | 内容 | 需要什么 |
|---|---|---|
| AI 人声修复 | Smule Renaissance Small，去底噪/去混响/补带宽 | 带 torch 的 venv（`config/python_path.txt`） |
| 离线音频 CLI | probe/analyze/loudness/cut/concat/extract-audio/denoise 等 11 个命令 | PATH 上的 python + numpy/scipy/soundfile |
| 知识库 | 混音/母带/人声编辑/人声和声/插件手册/乐理/流派 | 无需依赖，直接读 `references/` |

修复侧模型与 ffmpeg 随技能携带，**不需要联网、不需要 pip 安装**。
总索引：`references/00-index.md`。

## 依赖

| 依赖 | 要求 | 说明 |
|---|---|---|
| Python | ≥ 3.10（本机 3.13.17） | 路径写在 `config/python_path.txt` |
| torch | 任意后端（CUDA / ROCm / CPU） | 本机 `2.13.0+rocm10.1.0` |
| torchaudio | 与 torch 匹配 | **只用其 DSP 函数**，不用其文件 IO（避免 torchcodec 依赖） |
| scipy | ≥ 1.9 | WAV 读写 |
| numpy | 随 torch 安装 | — |
| ffmpeg | 已自带 `bin/ffmpeg.exe` | 无需系统安装 |

模型权重：`vendor/smule-renaissance/weights/smule-renaissance-small.pt`（42,064,415 B）。

## 用法

```bat
scripts\env_check.bat                                   :: 自检
restore.bat vocal.m4a                                   :: -> vocal_restored.wav
restore.bat vocal.wav -o fixed.wav --chunk-seconds 120  :: 小显存
restore.bat vocal.wav --json                            :: 机器可读摘要
python scripts\compare_spectra.py vocal.wav fixed.wav --start 40 --dur 20
```

参数（`restore_vocal.py --help` 同）：

| 参数 | 默认 | 说明 |
|---|---|---|
| `-o/--output` | `<原名>_restored.wav` | 不允许等于输入 |
| `--weights` | vendor 权重 | 换 checkpoint 用 |
| `--device` | `auto` | `cuda`/`cpu`（ROCm 也走 `cuda` 这个 device 名） |
| `--chunk-seconds` | `180` | `0` = 整段一次过（长文件吃显存） |
| `--overlap-seconds` | `16` | 不低于 8；与"整段一次过"的差异见 `references/02` |
| `--highpass` | `60` | 上游默认；`0` 关闭 |
| `--no-normalize` | 关 | 跳过全局峰值归一 |
| `--dry-run` | 关 | 只解码 + 打印分块计划 |
| `--json` | 关 | 打印 JSON 摘要 |

## 目录结构

见 `SKILL.md` 第 8 节。

## 换机器 / 换 venv

1. 改 `config/python_path.txt` 为带 torch 的解释器绝对路径（一行，无引号也行）。
2. `scripts\env_check.bat` 必须全绿；`gpu` 项 FAIL 也能跑，只是慢（CPU 约 3× 实时）。
3. ffmpeg 顺序：`LUZZY_FFMPEG` 环境变量 → `bin/ffmpeg.exe` → `config/ffmpeg_path.txt`
   → `PATH` → `imageio_ffmpeg`。前三个任一可用即可。

## 更新上游模型

```bash
# 1) 取上游最新原始文件（保持"原文逐字"，不要改）
curl -L -o vendor/smule-renaissance/model.py \
  https://raw.githubusercontent.com/smulelabs/smule-renaissance/main/model.py
# 对 main.py / spectral_ops.py / LICENSE / README.md / requirements.txt 同理
# 2) 取权重
curl -L -o vendor/smule-renaissance/weights/smule-renaissance-small.pt \
  https://huggingface.co/smulelabs/Smule-Renaissance-Small/resolve/main/smule-renaissance-small.pt
# 3) 更新 notice-source.md 里的 SHA-256，再跑一遍 env_check + restore 冒烟
```

上游若改了模型结构（新增配置项），`restore_vocal.py` 里的 `Renaissance()` 构造与
`N_FFT/HOP/WIN` 需要同步；这类改动要在 `references/02` 追加一行实测记录。

## 更新机制（用户说「检查上游更新」时）

不是只把旧仓库拉新版本，而是**两条任务并行**：

| 任务 | 做什么 |
|---|---|
| A 上游同步 | 查已收录仓库的 `stars / pushed_at / archived / license`，判断是否停更或归档 |
| B 替代搜索 | 按功能域找 **star 更高、质量更好、同等功能** 的开源仓库，给 替换/补充/观望/不换 四个结论 |

只做 A 算未完成。完整口径、汇报格式、功能域对照表与当前风险项见
`references/08-update-protocol.md`。

## 索引与自检

```bash
python scripts/build_index.py    # 重新生成 references/INDEX.generated.md
python scripts/doctor.py         # 结构/链接/去重指针/DAW 排除/machine 路径 自检
```

`doctor.py` 退出码 `0` 才算一致；`1` 表示有硬性问题，输出里 `hard` 数组会列出具体条目。

## 知识库维护

1. 新增知识文档放进 `references/mixing|theory|plugin-docs/`，并更新对应域的 `00-index.md`。
2. 上游原文只放 `references/upstream/<repo>/`，**原文逐字**，不做改写。
3. 与上游逐字节相同的文件不重复维护，改为指针文件（见 `references/09-upstream.md` 第 3 节）。
4. 每次增删后重跑 `build_index.py` + `doctor.py`。

## 许可

- 本技能自写的 `scripts/`、`SKILL.md`、`references/`：随工作区。
- `vendor/smule-renaissance/`：MIT，Copyright (c) 2025 smulelabs，原文与许可全文见该目录。
- `bin/ffmpeg.exe`：FFmpeg 9.0.2 essentials build（gyan.dev），GPL v3 构建，仅本地解码使用。

上游来源与校验值：`notice-source.md`。
