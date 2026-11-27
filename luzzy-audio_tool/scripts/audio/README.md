# 离线音频 CLI（scripts/audio）

本目录提供**与 DAW/MCP 完全解耦**的离线音频命令。它只读写用户显式给出的文件，不启动宿主、不改配置、不安装依赖、不上传任何音频或文本。

- 入口：`python scripts/audio/audio_cli.py <command> [options]`（以 Skill 根目录为当前目录）
- `stdout` **恰好一条** JSON；`stderr` 只放可读诊断；输出编码固定 UTF-8（Windows 上不让 GBK 代码页把中文路径写坏）。
- 所有状态都是实测或明确未执行：**MEASURED** / **NOT_RUN** / **NOT_VERIFIED**。没有试听证据时绝不宣称听感改善。

## 0. 解释器与依赖（务必先确认）

- 下文所有 `python ...` 都指 **PATH 上的系统 Python 3.13**（命令名 `python`）；本机实测版本 `3.13.17`，已安装 `numpy 2.5.4` / `scipy 1.18.1` / `soundfile 0.14.0`（libsndfile 1.2.2）。**应用捆绑的 Python 3.12.14 缺 scipy 与 soundfile，不能用来跑本 CLI**；不要以为任意 Python 都能执行。
- CLI 启动时只用标准库，执行具体音频操作时才按需导入 numpy / scipy / soundfile；**不会自动安装依赖**。先跑 `python scripts/audio/audio_cli.py env`，检查 `capabilities` 里三项是否为 `ready`。
- 用错解释器（缺 numpy/scipy/soundfile）时：`env` 仍是 `MEASURED`（只报告能力），但 `analyze`、`loudness`、`cut`、`concat` 返回 `status=NOT_RUN` + 退出码 `3` + `error.code=dependency_unavailable`；`probe` 在 ffprobe 也缺席或读不了该容器时同样返回退出码 `3` + `NOT_RUN`。
- **返回退出码 `3` + `NOT_RUN` 的完整情形**：① 缺 numpy/scipy/soundfile → `analyze`、`loudness`、`cut`、`concat`，以及 soundfile 与 ffprobe 都读不了时的 `probe`；② 缺 ffmpeg 或 ffprobe（未显式注入 User 级 `LUZZY_FFMPEG` / `LUZZY_FFPROBE` 时，本机 PATH 探测即如此）→ `extract-audio`、`denoise`；③ 未配置后端/引擎 → `transcribe`、`tts`（`error.code=backend_not_configured`，无论依赖是否齐全都恒为 NOT_RUN）。
- ffmpeg/ffprobe 缺席时 `extract-audio` / `denoise` **不按扩展名猜测、不静默降级**；`probe` 对 WAV/FLAC/OGG 等 soundfile 可解码的音频仍可 `MEASURED`。
- 本机 MEASURED：User 级 `LUZZY_FFMPEG` / `LUZZY_FFPROBE` 已持久化并指向 `6.1.1` 二进制（两者不在 PATH）；显式注入这两个变量后 `python scripts/audio/audio_cli.py env` exit 0、`status="MEASURED"`，ffmpeg/ffprobe 报 `state="ready"` / `source="environment"`，`auto_install=false`，`transcription_backend` / `tts_backend` 为 `state="NOT_RUN"`；未注入时报 `state="unavailable"` / `source="PATH_unavailable"`。`env` 只报告能力；`extract-audio` / `denoise` 及视频容器 probe 在本机仍 NOT_RUN。逐项证据见 `SKILL.md`「DAW MCP 运行前置核验清单（本机 MEASURED）」。

## 1. 命令表

| 命令 | 语法（节选） | 依赖 | 成功状态 | 说明 |
| --- | --- | --- | --- | --- |
| `env` | `python scripts/audio/audio_cli.py env` | 标准库 | `MEASURED` | 逐项列出 Python / numpy / scipy / soundfile / ffmpeg / ffprobe 的 ready/unavailable、版本与修复指引；`auto_install=false`。 |
| `probe` | `... probe <媒体文件> [--timeout 300]` | soundfile 或 ffprobe | `MEASURED` | 真读容器与轨道：codec、采样率、声道、时长、码率、文件大小。有 ffprobe 时用它读全部 stream；否则用 soundfile/libsndfile 的真实解码器元数据并声明局限；两者都没有时 **NOT_RUN**，不按扩展名猜。 |
| `analyze` | `... analyze <音频> [--segment-seconds 1.0]` | numpy / scipy / soundfile | `MEASURED` | 节拍自相关估计、调性统计估计、谱质心/展宽/过零率、逐段 RMS/peak/crest。低置信子项标 `NOT_VERIFIED`；**不识别乐器**。 |
| `loudness` | `... loudness <音频>` | numpy / scipy / soundfile | `MEASURED` | integrated / short-term LUFS、LRA、momentary 最大、真峰 dBTP、采样峰 dBFS、mean volume、门限信息、算法口径。 |
| `transcribe` | `... transcribe <音频> [--backend local\|external] [--model NAME] [--language auto]` | 未配置后端 | `NOT_RUN` | 返回后端/模型/语言/网络需求说明；`file_sent_to_service=false`，不下载模型、不产生转写文本。 |
| `tts` | `... tts "<文本>" [--backend local\|external] [--voice ID] [--rate 1.0] [--format wav\|mp3\|ogg]` | 未配置引擎 | `NOT_RUN` | 记录引擎/音色/语速/格式/网络需求；`text_sent_to_service=false`，不合成、不试听。 |
| `cut` | `... cut <音频> --start 1 --end 2 [--output FILE] [--output-dir DIR] [--overwrite]` | numpy / scipy / soundfile | `MEASURED` | 秒单位；边界四舍五入到最近样本；输出 PCM 重编码，逐段起止与 `sample_accurate=true` 一并回报。 |
| `concat` | `... concat <音频1> <音频2> [...] [--output FILE] [--overwrite]` | numpy / scipy / soundfile | `MEASURED` | 采样率或声道不一致直接报错（**不静默重采样/转换**）；回报每段起止与总时长。 |
| `extract-audio` | `... extract-audio <媒体> [--output FILE.wav]` | ffmpeg + ffprobe | `MEASURED` | 先用 ffprobe 确认真实 audio stream，无音轨直接错误；输出 PCM WAV 并回读验证采样率。 |
| `denoise` | `... denoise <媒体> [--filter afftdn\|anlmdn\|arnndn] [滤镜参数] [--highpass-hz HZ]` | ffmpeg + ffprobe | `MEASURED` | 三种滤镜参数 schema；arnndn 必须 `--model`；提供处理前后响度证据与 `subjective_quality=NOT_VERIFIED`。 |

全局选项：`--version` / `--help`（均输出单条 JSON）、`--timeout SECONDS`（默认 300）、`--output`（文件）、`--output-dir`（目录）、`--overwrite`。

## 2. 统一 JSON 包络

11 个字段固定存在，值可为 `null`：

```json
{
  "schema": "luzzy.audio-cli/v1",
  "command": "env",
  "status": "MEASURED",
  "tool_version": "0.1.0",
  "input_sha256": null,
  "parameters": {},
  "result": {"auto_install": false},
  "output_sha256": null,
  "evidence": {"probe": "runtime import/version and executable discovery; no install attempted", "cli_exit_code": 0},
  "warnings": [],
  "error": null
}
```

上例为字段结构示意；`result` 已省略具体值，真实输出见各命令。多输入命令（`concat`）的 `input_sha256` 是「输入路径 → SHA-256」的对象。`evidence.cli_exit_code` 与进程退出码一致，便于脚本核对。错误时 `error` 形如 `{"code":"dependency_unavailable","message":"…","repair":"…"}`。

## 3. 退出码

| 码 | 含义 | 典型触发 |
| --- | --- | --- |
| `0` | 成功（`MEASURED`；或明确标注的 `NOT_VERIFIED` 子项） | 正常完成 |
| `2` | 输入/用法错误（`NOT_RUN`） | 文件不存在、参数越界、无音轨、输出已存在且未给 `--overwrite`、输出指向输入本身 |
| `3` | 依赖缺失（`NOT_RUN`） | 缺 numpy/scipy/soundfile；缺 ffmpeg/ffprobe；未配置转写/TTS 后端 |
| `4` | 处理失败（`NOT_RUN`） | 子进程失败、写入失败、超时、取消 |
| `5` | 复核失败（`NOT_RUN`） | 输出回读的帧数/采样率/声道与预期不一致 |

## 4. 环境变量

CLI 运行时**只识别**这两个（都是可选覆盖，缺失时回退 PATH 探测）：

| 变量 | 用途 |
| --- | --- |
| `LUZZY_FFMPEG` | ffmpeg 可执行文件覆盖；未设置则从 PATH 探测 |
| `LUZZY_FFPROBE` | ffprobe 可执行文件覆盖；未设置则从 PATH 探测 |

共享契约中另有 `LUZZY_DAW_PROFILE`、`LUZZY_DAW_SONGS`、`LUZZY_DAW_PRESETS`、`LUZZY_DAW_REMOTE_MAP`、`LUZZY_DAW_APP`、`LUZZY_MCP_HOME`、`LUZZY_PYTHON`、`LUZZY_MIDI_PORT`、`LUZZY_MAILBOX_DIR`；它们服务于 MCP/DAW 侧，**本离线 CLI 不读取**。测试脚本另外支持 `--work-dir` 参数指定 fixtures 与输出位置，不是 CLI 环境变量。

**仓库内不写任何机器绝对路径**：可执行文件路径只来自用户设置的环境变量或 PATH 运行时探测；文档与源码只使用相对路径和占位符。输出默认写到首个输入文件旁的 `audio-output/`，也可用 `--output` / `--output-dir` 指定（支持空格与中文路径）。**输出先写同目录隐藏临时文件，回读验证通过后原子提交**；禁止默认覆盖输入；同名文件必须显式 `--overwrite`。

## 5. 测量口径

- **K-weighting**：本机无 `pyloudnorm`，用 `scipy.signal` 按 BS.1770-4 / EBU R128 模拟原型参数现算两组二阶 biquad（high-shelf `+3.989843808477583 dB @ 1681.974450955533 Hz, Q=0.7071752369554196`；RLB high-pass `38.13547087602444 Hz, Q=0.5003270373238773`），而非硬编码 48 kHz 表。系数随采样率重算。
- **门限与窗口**：400 ms 块 / 100 ms 步进、绝对门 `-70 LUFS`、相对门 `-10 LU`、短时窗 3 s、LRA 取短时响度 10%–95% 分位差、`LUFS_OFFSET=-0.691`。
- **真峰**：`scipy.signal.resample_poly` 4× 过采样后取线性峰值换算 dBTP；`sample_peak_dbfs` 是**未加权采样域**峰值。两者不是同一个量。
- **dBFS 与 LUFS 严格区分**：`sample_peak_dbfs`、`rms_dbfs_unweighted` 是采样域 dBFS；`integrated_lufs`、`shortterm_lufs.*`、`lra_lu`、`true_peak_dbtp` 走 K-weighting / BS.1770 口径。静音或低于绝对门限的 integrated LUFS 返回 `null`，不伪造 `-inf`。
- **校准状态**：`NOT_VERIFIED`——未与独立参考表（如 pyloudnorm / 硬件表）交叉校准；`before/after` 响度证据用同一实现，只能比较相对变化。
- **分析子项**：BPM 为谱通量 onset → 归一化自相关（60–200 BPM）估计，`confidence<0.15` 标 `NOT_VERIFIED`；调性为 12-bin FFT chroma 与 Krumhansl-Schmuckler 轮廓相关，低置信标 `NOT_VERIFIED`。两者都**不是**节拍跟踪器/和弦识别/乐器识别。

## 6. NOT_RUN / NOT_VERIFIED 清单

| 项 | 状态 | 原因 |
| --- | --- | --- |
| `transcribe` 实际转写 | `NOT_RUN` | 未配置可执行本地 ASR 后端/模型；不上传文件、不下载模型 |
| `tts` 实际合成 | `NOT_RUN` | 未配置可执行 TTS 引擎；不合成、不试听 |
| `extract-audio` / `denoise` 在无 ffmpeg/ffprobe 的机器上 | `NOT_RUN` (退出码 3) | 由用户提供 ffmpeg/ffprobe 或设置 `LUZZY_FFMPEG`/`LUZZY_FFPROBE`；不静默降级 |
| 视频容器 probe / 有音轨·无音轨视频用例 | `NOT_RUN` | 无 ffprobe 时不按扩展名猜测；本机 ffmpeg/ffprobe 不在 PATH（User 级变量需显式注入，见 `SKILL.md` 前置清单），且本轮未生成视频 fixtures、未跑容器 probe，保持 NOT_RUN |
| A/B 主观听感、降噪质量提升 | `NOT_VERIFIED` | 无试听证据；处理成功只证明文件已处理并可解码 |
| LUFS 独立参考表交叉校准 | `NOT_VERIFIED` | 未安装 pyloudnorm / 参考硬件 |
| BPM / 调性低置信结果 | `NOT_VERIFIED` | 统计估计不是音乐事实 |
| DAW 真人操作、插件参数、混音/导出 | `NOT_RUN` | 属 MCP live 工具范围，不属本离线 CLI |

## 7. 与 MCP live 工具的边界

本 CLI **不**：启动或控制 DAW、读取/改写工程、枚举插件参数、发送 MIDI、渲染/导出工程、识别乐器或人声分离、生成 SRT、自动做母带、把单遍 `loudnorm` 称为母带、把文件发到云端。需要这些能力请用 `mcp/studio-one-mcp/` 与 `mcp/fender-studio-mcp/` 的 live 工具，并注意它们的 Windows 接线本身也未经真机验证。

## 8. 测试

```
python scripts/audio/tests/test_audio_cli.py --work-dir <临时目录>
```

用同一个 PATH 系统 Python 运行；测试脚本以 `sys.executable` 再启动 CLI，解释器口径与第 0 节一致。`--work-dir` 指向任务临时目录，fixtures 与所有输出只落在该目录下，不在仓库内生成音频二进制。重复运行时脚本会先清空自己创建的 `out/` 子目录，避免「输出已存在且未给 `--overwrite`」造成假失败。

fixtures（1 kHz 正弦、白噪声、静音、双声道反相、120 BPM 脉冲、中文空格路径）由 numpy/soundfile **现场生成**，不提交音频二进制；默认写入 `--work-dir`，未给时用系统临时目录。测试核对：三个源码 `compile()`、stdout 单条 JSON、`schema` 与 11 字段、退出码、输入/输出 SHA-256、真实时长/采样率/声道、LUFS 有限值与静音 `null`、剪切采样精度与输出可解码性、拼接采样率一致性、输入不可覆盖、原子提交无临时残留、ffmpeg 缺失时 `NOT_RUN`。临时目录由调用者收尾清理。

## 9. 来源与许可

`common.py` / `dsp.py` / `audio_cli.py` / `README.md` / `tests/test_audio_cli.py` 均为本 Skill 阶段 6 原创实现，未复制上游源码。K-weighting 参数取自公开的 ITU-R BS.1770-4 / EBU R128 模拟原型描述，系数由 RBJ/EQ 双线性公式现算。上游 `references/upstream/**` 仅作只读行为参考，其 MIT 许可与版权声明保留在原目录。
