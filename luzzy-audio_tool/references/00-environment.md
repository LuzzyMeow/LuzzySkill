# 00 · 环境事实与换机器清单

> 全部为 2026-11-16 在本机实测，不是"理论支持"。

## 1 本机可用环境（已验证跑通）

| 项 | 值 |
|---|---|
| 解释器 | `D:\.Luzzy\ComfyUI\venv\Scripts\python.exe`（Python 3.13.17） |
| torch | `2.13.0+rocm10.1.0`（`torch.cuda.is_available() == True`） |
| torchaudio | `2.11.0.2+rocm10.1.0` |
| scipy / numpy | `1.18.1` / `2.5.3` |
| GPU | AMD Radeon RX 6800 XT，16.0 GiB（gfx1030） |
| 加速包 | `amd-torch-device-gfx1030 2.13.0+rocm10.1.0`、`rocm-sdk-* 10.1.0` |
| ffmpeg | 技能自带 `bin/ffmpeg.exe`（9.0.2 essentials，完整构建） |

### 1.1 ffmpeg 环境陷阱（2026-11-16 实测）

### 1.2 分轨用的三个运行位置（2026-11-16 实测）

| 组件 | 路径 |
|---|---|
| ROCm torch 2.13（宿主，唯一能跑 GPU 的） | `D:\.Luzzy\ComfyUI\venv` |
| audio-separator 0.48.0（独立 venv，自带 cpu torch） | `D:\.Luzzy\Tool\venvs\audio-sep` |
| demucs 4.1.0 源码（已固化，不再依赖 Temp） | 技能内 `vendor/pysep/` |

`scripts/sep/separate.py` 必须用宿主 venv 的解释器启动，脚本内部把 audio-separator
的 site-packages **append** 到 `sys.path`；顺序反了会让 cpu torch 顶掉 ROCm torch，
表现为「不报错但慢 20 倍」。

本机 User 级 `LUZZY_FFMPEG` / `LUZZY_FFPROBE` 当前指向 **Trae CN 应用目录内的裁剪版**：

```
C:\Users\Administrator\AppData\Local\Programs\Trae CN\resources\app\bin\ffmpeg.exe
```

该构建为 `--disable-everything` + 仅视频 demuxer（mov/avi/flv/matroska/mpeg…），
**没有 wav/mp3/flac**，连标准 PCM16 WAV 都报 `Invalid data found when processing input`。
它仍会打印 `ffmpeg version 6.1.1`，所以「看版本号」无法识别。

处理方式：`scripts/ffmpeg_locator.py` 做能力校验（`-demuxers` 里必须含 `wav`），
不满足就跳过并回退到技能自带 `bin/ffmpeg.exe`。修复、频谱对照、自检三处都已接入。

`env_check.bat` 会明确打印跳过了哪个候选。**环境变量本身未改**（属用户环境）。

该 venv **没有** `soundfile` / `librosa` / `torchcodec` / `demucs`，所以本技能刻意不用它们。

## 2 自检

```bat
scripts\env_check.bat
```

输出 12 行左右，最后一行 `SELF CHECK: OK` 才算可用。检查项：
python / torch / gpu / torchaudio / scipy / ffmpeg / weights（含字节校验）/ vendor 四个文件 / 写权限。

- `gpu FAIL` 不致命：会退回 CPU，实测约 **3.2×** 实时（149.5 s 需 46 s）。
- `weights FAIL` 通常是字节数不对 —— 重新下载，别用截断文件。

## 3 性能基准（同机对照，判断"慢是不是正常"）

| 测试 | 结果 |
|---|---|
| GPU matmul 4096³（预热后） | 7.1 ms ≈ 19,412 GFLOPS |
| CPU matmul 4096³（6 线程） | 6,500 ms ≈ 21.1 GFLOPS |
| GPU/CPU 比值 | 约 920× |

如果 matmul 明显低于上表，先查驱动/功耗墙，再怀疑模型。

## 4 换机器的改动清单

1. `config/python_path.txt` → 新解释器的绝对路径。
2. `scripts\env_check.bat` 全绿。
3. CUDA 卡：什么都不用改（`--device auto` 会走 `cuda`）。
4. 纯 CPU：`--device cpu`；把 `--chunk-seconds` 降到 60 也能跑，只是慢。
5. macOS（MPS）：本技能未适配 MPS 路径，`--device cuda` 不可用 → **NOT_RUN**；
   需要时把 `process_region` 里的 autocast 分支换成 `torch.autocast("mps", ...)` 并实测。

## 5 磁盘与模型体积

| 资产 | 体积 |
|---|---|
| `bin/ffmpeg.exe` | 100.5 MiB |
| `vendor/.../weights/smule-renaissance-small.pt` | 40.1 MiB |
| 上游代码（5 个文件） | 约 24 KB |

总占用约 141 MiB，无缓存目录依赖（运行时只有系统临时目录里的解码中间文件，结束即删）。
