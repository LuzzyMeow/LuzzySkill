# 03 · 故障树（按报错找）

## 1 启动阶段

### `ModuleNotFoundError: No module named 'torch'`
解释器不对。`config/python_path.txt` 必须指向带 torch 的环境（见 `00-environment.md`）。

### `TorchCodec is required for load_with_torchcodec`
用了 `torchaudio.load/save`。本技能已全量绕开：ffmpeg 解码 + `scipy.io.wavfile` 读写。
自己写脚本时也不要退回 `torchaudio.load`。

### `找不到 ffmpeg`
查找顺序：`LUZZY_FFMPEG` → `bin/ffmpeg.exe` → `config/ffmpeg_path.txt` → `PATH` → `imageio_ffmpeg`。
四者皆无才会报错。`bin/ffmpeg.exe` 被删了就重新拷一个（见 `notice-source.md`）。

### `Error opening input: Invalid data found when processing input`（WAV 也打不开）

**本机 2026-11-16 实测过这个坑。** 原因是 `LUZZY_FFMPEG` 指向了**裁剪版** ffmpeg：
Trae CN 自带的那份配置为

```
--disable-everything ... --enable-demuxer=mov --enable-demuxer=matroska ...
--enable-decoder=h264,hevc,... （全是视频）
```

**没有 wav / mp3 / flac demuxer**，但它照样打印 `ffmpeg version 6.1.1`，
所以只看版本号会误判为「可用」，直到解码才炸。

现在 `scripts/ffmpeg_locator.py` 会在选定前跑 `-demuxers` 并按行解析格式名，
缺 `wav` 就跳过该候选，依次回退到 `bin/ffmpeg.exe`（9.0.2 完整构建）。
`env_check.bat` 的 ffmpeg 行会显示实际采用哪个、跳过了哪个：

```
ffmpeg  PASS  ffmpeg version 9.0.2 ... | locator; skipped (no audio demuxer): env LUZZY_FFMPEG=...\Trae CN\...
```

自助排查：

```bat
python scripts\ffmpeg_locator.py
```

输出 `usable: true` 即为可用；`reason` 字段会列出被跳过的构建。

**建议（未执行）**：把用户级 `LUZZY_FFMPEG` / `LUZZY_FFPROBE` 改指到完整构建
（本技能 `bin/ffmpeg.exe`，或 gyan.dev 完整包并补 `ffprobe.exe`）。
改环境变量属于用户环境变更，本轮未做。

### `缺模型权重`
`vendor/smule-renaissance/weights/smule-renaissance-small.pt`，期望 42,064,415 B。
字节数不符 = 下载被截断，重下。

### `ValueError: not enough values to unpack (expected 4, got 3)`
喂给模型的 STFT 张量少了一维。模型要 `(B, F, T, 2)`，1-D 波形直接 `stft` 得到 3 维。
脚本里已 `seg.unsqueeze(0)`；自写推理时记得加 batch 维。

## 2 推理阶段

### `MIOpen: Error [EvaluateInvokers] ... elapsed <= 0`
gfx1030 上找不到 CK 调优库（`gfx1030_36.HIP.fdb.txt` 不可读），走回退路径。**不影响数值**，
只在首次 conv 时打印。后续不再出现是因为内核已缓存。

### `ComplexHalf support is experimental`
fp16 autocast 下 istft 的提示。输出已转 fp32，忽略。

### `torch.cuda.OutOfMemoryError`
- 首选：`--chunk-seconds 120`。
- 脚本有自动二分（最多 3 层），日志 `[OOM] ... 二分重试` 属正常兜底，不必干预。
- 若二分到底还 OOM：说明卡被别的进程占了，先 `nvidia-smi`/`rocm-smi` 看占用。

### 输出比输入短/长几个采样
`istft` 边界长度与 `stft` 不完全互逆（`center=True` 的 reflect padding）。
脚本用 `out[:len(seg)]` + 补零对齐到采样级一致；整段总长因此严格等于输入。

## 3 结果阶段

### 分块处有明显"啪"声 / 电平跳变
1. 块起点没对齐 hop → 帧相位错位（见 `02-measured-baseline.md` 第 2 节）。
2. 重叠 < 6 s（小于模型 5.5 s 感受野）。
3. 全局峰值归一被换成"每块各自归一" → 块间电平不一致。脚本是全局归一，别改。

### 低频没了 / 伴奏被压扁
模型是人声域（48 kHz 唱腔训练），喂整曲就会这样。这是用法错误，不是模型坏了：
先分轨（Demucs/UVR）取干声，再进来。

### 输出峰值 > 1.0
32-bit float WAV 不会削波。转 16-bit / AAC 前降 1–2 dB，或加限幅。

### "听起来没变化"
先看 `compare_spectra.py` 的 16–18 kHz 变化。若 < 3 dB，通常是因为素材本来
16 kHz 以上就没有能量（平缓滚降），模型只能补一点点 —— 属预期，不是失败。

## 4 环境阶段

### cmd / PowerShell 里中文乱码
控制台默认 GBK。用 `restore.bat`（内含 `chcp 65001`），或先 `chcp 65001`。
脚本内部已把 stdout 重设为 UTF-8。

### `env_check` 报 `write FAIL`
技能目录只读（权限/被同步盘锁住）。模型推理不依赖写技能目录，但输出文件要写到有权限的地方。
