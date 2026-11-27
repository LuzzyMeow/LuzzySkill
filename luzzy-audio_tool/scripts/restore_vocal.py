#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
restore_vocal.py — 单声道人声干声修复（Smule Renaissance Small, 48 kHz）

本脚本是 SKILL 的确定性入口，不是上游代码的改写版：
  - 模型定义、STFT/iSTFT、预处理顺序（60 Hz 高通 -> 峰值归一）全部来自
    ../vendor/smule-renaissance/（原文逐字 vendor，未做任何修改）。
  - 这里只补三件上游 CLI 没做的事：
      1) 不依赖 torchaudio.load / torchaudio.save（新版 torchaudio 强制 torchcodec，
         本机没装），改用 ffmpeg 解码 + scipy 读写；
      2) 分块推理 + 重叠交叉淡化，把显存占用钉在可控范围（模型时间轴是纯卷积，
         感受野约 5.5 s，>=8 s 重叠即可近似无损）；
      3) 显存不足时自动二分重试，长文件不会因为 OOM 直接失败。

用法:
    python restore_vocal.py INPUT [-o OUTPUT] [--chunk-seconds 180] [--overlap-seconds 8]

输入任意格式（ffmpeg 能解的都能喂：m4a/mp3/flac/wav/mp4…），内部统一转
48 kHz 单声道 float32。输出为 32-bit float WAV（不做量化，二次处理不掉精度）。
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

if sys.platform == "win32":  # Windows 控制台默认 GBK，中文输出会乱码
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

SKILL_ROOT = Path(__file__).resolve().parent.parent
VENDOR = SKILL_ROOT / "vendor" / "smule-renaissance"
DEFAULT_WEIGHTS = VENDOR / "weights" / "smule-renaissance-small.pt"
SAMPLE_RATE = 48000
N_FFT = 4096
HOP = 2048
WIN = 4096

if str(VENDOR) not in sys.path:
    sys.path.insert(0, str(VENDOR))


# ---------------------------------------------------------------- ffmpeg
def find_ffmpeg():
    """找可用的 ffmpeg。

    顺序仍是 环境变量 > bin/ffmpeg.exe > config > PATH > imageio_ffmpeg，
    但会先做能力校验：缺 wav demuxer 的裁剪构建（如 Trae CN 自带的）会被跳过，
    否则会在解码阶段报 "Invalid data found when processing input"。
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import ffmpeg_locator

        exe = ffmpeg_locator.find_ffmpeg()
        if ffmpeg_locator.last_reason:
            print(f"[ffmpeg] {ffmpeg_locator.last_reason}", file=sys.stderr)
        if exe:
            return exe
    except SystemExit:
        pass
    except Exception:
        pass

    env = os.environ.get("LUZZY_FFMPEG")
    if env and Path(env).exists():
        return env
    bundled = SKILL_ROOT / "bin" / "ffmpeg.exe"
    if bundled.exists():
        return str(bundled)
    cfg = SKILL_ROOT / "config" / "ffmpeg_path.txt"
    if cfg.exists():
        cand = cfg.read_text(encoding="utf-8").strip().strip('"')
        if cand:
            p = Path(cand)
            if not p.is_absolute():
                p = SKILL_ROOT / p
            if p.exists():
                return str(p)
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg

        exe = imageio_ffmpeg.get_ffmpeg_exe()
        if exe and Path(exe).exists():
            return exe
    except Exception:
        pass
    raise SystemExit(
        "找不到 ffmpeg。按顺序查过：LUZZY_FFMPEG 环境变量、bin/ffmpeg.exe、"
        f"config/ffmpeg_path.txt、PATH、imageio_ffmpeg。请装 ffmpeg 或补齐其中之一。"
    )


def probe_duration(ffmpeg_exe, path):
    """用 ffmpeg -i 的 stderr 解析时长；失败返回 None（只是用于日志，不影响流程）。"""
    try:
        out = subprocess.run(
            [ffmpeg_exe, "-hide_banner", "-nostdin", "-i", str(path)],
            capture_output=True, text=True, errors="replace",
        ).stderr
        for line in out.splitlines():
            if "Duration:" in line:
                stamp = line.split("Duration:")[1].split(",")[0].strip()
                h, m, s = stamp.split(":")
                return int(h) * 3600 + int(m) * 60 + float(s)
    except Exception:
        pass
    return None


def decode_to_wav(ffmpeg_exe, src, dst_wav):
    """解码为 48 kHz 单声道 float32 WAV。多声道由 ffmpeg 下混（等权平均）。"""
    cmd = [
        ffmpeg_exe, "-hide_banner", "-nostdin", "-v", "error", "-y",
        "-i", str(src), "-vn", "-ac", "1", "-ar", str(SAMPLE_RATE),
        "-c:a", "pcm_f32le", str(dst_wav),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    if proc.returncode != 0:
        raise SystemExit(f"ffmpeg 解码失败:\n{proc.stderr.strip()}")


# ---------------------------------------------------------------- 主流程
def load_torch():
    import torch
    import torchaudio

    return torch, torchaudio


def process_region(model, stft, istft, torch, wav, norm_factor, start, end):
    """对 [start:end) 采样做一次前向，返回 float32 CPU tensor。"""
    seg = wav[start:end]
    with torch.no_grad():
        spec = stft(seg.unsqueeze(0))  # 模型要求 (B, F, T, 2)
        try:
            with torch.autocast("cuda", enabled=True, dtype=torch.float16):
                out_spec = model(spec)
        except Exception:
            # autocast 在部分 ROCm 组合上不可用 -> 退回模型原生 dtype
            out_spec = model(spec)
        out = istft(out_spec)
    if out.dim() > 1:
        out = out[0]
    out = out[: seg.shape[-1]]
    if out.shape[-1] < seg.shape[-1]:  # istft 边界短的极端情况，补零对齐
        out = torch.nn.functional.pad(out, (0, seg.shape[-1] - out.shape[-1]))
    return (out * norm_factor).to(torch.float32).cpu()


def run_with_autosplit(ctx, start, end, depth=0):
    """前向一个区间；OOM 时对半切并各自带重叠重算，结果直接写进 ctx 的累加缓冲。"""
    torch = ctx["torch"]
    try:
        seg = process_region(
            ctx["model"], ctx["stft"], ctx["istft"], torch, ctx["wav"],
            ctx["norm"], start, end,
        )
        ctx["chunks_done"] += 1
        ctx["stats"]["regions"].append([start, end, depth])
        if ctx["device"].type == "cuda":
            torch.cuda.empty_cache()
        return [(start, seg)]
    except torch.cuda.OutOfMemoryError:
        if depth >= 3:
            raise
        torch.cuda.empty_cache()
        mid = (start + end) // 2
        print(f"  [OOM] {end - start} 样本过大，二分重试（depth={depth + 1}）", flush=True)
        ctx["stats"]["oom_splits"] += 1
        left = run_with_autosplit(ctx, start, mid, depth + 1)
        right = run_with_autosplit(ctx, mid, end, depth + 1)
        return left + right


def crossfade_merge(torch, pieces, total_len):
    """按各块真实区间做线性淡入淡出叠加；重叠区权重和为 1，故无需再归一。

    淡入/淡出长度取相邻块的实际重叠量（块起点会被对齐到 hop 的整数倍，
    重叠量因此不一定是标称值）。
    """
    out = torch.zeros(total_len, dtype=torch.float32)
    wsum = torch.zeros(total_len, dtype=torch.float32)
    n = len(pieces)
    for idx, (start, seg) in enumerate(pieces):
        length = seg.shape[0]
        end = start + length
        w = torch.ones(length, dtype=torch.float32)
        if idx > 0:
            r = min(max(pieces[idx - 1][0] + pieces[idx - 1][1].shape[0] - start, 0), length)
            if r > 1:
                w[:r] = torch.linspace(0.0, 1.0, r)
        if idx < n - 1:
            r = min(max(end - pieces[idx + 1][0], 0), length)
            if r > 1:
                w[-r:] = torch.minimum(w[-r:], torch.linspace(1.0, 0.0, r))
        out[start:start + length] += seg * w
        wsum[start:start + length] += w
    wsum.clamp_(min=1e-8)
    return out / wsum


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="单声道人声干声修复（Smule Renaissance Small, 48 kHz）",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    ap.add_argument("input", help="输入音频（任意 ffmpeg 支持的格式）")
    ap.add_argument("-o", "--output", default=None,
                    help="输出 wav（默认: <输入名>_restored.wav，与输入同目录）")
    ap.add_argument("--weights", default=str(DEFAULT_WEIGHTS), help="模型权重 .pt")
    ap.add_argument("--device", default="auto", choices=["auto", "cuda", "cpu"])
    ap.add_argument("--chunk-seconds", type=float, default=180.0,
                    help="单块时长（秒）；0 表示整段一次过")
    ap.add_argument("--overlap-seconds", type=float, default=16.0,
                    help="块间重叠（秒）；模型时间感受野约 5.5 s。实测 8s->峰值差 1.8%%、"
                         "16s->0.77%%、24s->0.44%%（相对整段一次过），不建议低于 8")
    ap.add_argument("--highpass", type=float, default=60.0,
                    help="高通截止频率 Hz；0 表示不做（上游默认 60）")
    ap.add_argument("--no-normalize", action="store_true",
                    help="跳过全局峰值归一（上游默认做）")
    ap.add_argument("--json", action="store_true", help="结束时打印 JSON 摘要")
    ap.add_argument("--dry-run", action="store_true", help="只解码并打印计划，不推理")
    args = ap.parse_args(argv)
    if args.chunk_seconds > 0 and args.overlap_seconds < 6:
        print("[warn] 重叠 < 6 s 小于模型时间感受野(约 5.5 s)，块边界会留下明显的接缝",
              file=sys.stderr)

    src = Path(args.input).expanduser().resolve()
    if not src.exists():
        raise SystemExit(f"输入不存在: {src}")
    out_path = Path(args.output).expanduser().resolve() if args.output else \
        src.with_name(f"{src.stem}_restored.wav")
    if out_path == src:
        raise SystemExit("输出不能覆盖输入，请换一个 -o 路径。")
    weights = Path(args.weights).expanduser().resolve()
    if not weights.exists():
        raise SystemExit(
            f"缺模型权重: {weights}\n"
            "下载: https://huggingface.co/smulelabs/Smule-Renaissance-Small/resolve/main/"
            "smule-renaissance-small.pt"
        )

    t_start = time.time()
    ffmpeg_exe = find_ffmpeg()
    in_dur = probe_duration(ffmpeg_exe, src)

    tmpdir = Path(tempfile.mkdtemp(prefix="vocalrestore_"))
    tmp_wav = tmpdir / "in48k.wav"
    try:
        decode_to_wav(ffmpeg_exe, src, tmp_wav)

        from scipy.io import wavfile
        import numpy as np

        sr, data = wavfile.read(str(tmp_wav))
        if sr != SAMPLE_RATE:
            raise SystemExit(f"解码采样率异常: {sr}")
        audio = data.astype(np.float32)
        if audio.ndim > 1:
            audio = audio.mean(axis=1)
        total = int(audio.shape[0])
        dur = total / SAMPLE_RATE

        torch, torchaudio = load_torch()
        if args.device == "auto":
            device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        else:
            device = torch.device(args.device)

        wav = torch.from_numpy(audio).to(device)
        if args.highpass and args.highpass > 0:
            wav = torchaudio.functional.highpass_biquad(wav, SAMPLE_RATE, args.highpass)

        if args.no_normalize:
            norm = 1.0
        else:
            peak = float(wav.abs().max())
            norm = peak if peak > 0 else 1.0
        wav_n = wav / norm

        overlap = int(args.overlap_seconds * SAMPLE_RATE)
        if args.chunk_seconds <= 0:
            chunk, starts = total, [0]
        else:
            chunk = max(int(args.chunk_seconds * SAMPLE_RATE), overlap + SAMPLE_RATE)
            hop = max(chunk - overlap, 1)
            # 关键：块起点对齐到 STFT hop 的整数倍，使每块的分析帧网格与整段一致。
            # 否则整段与分块的帧相位错位（非整数 hop 偏移），块内结果整体偏移，
            # 重叠区叠加不回去 —— 实测未对齐时 60 s 分块与整段差到峰值 26%。
            starts, cur = [], 0
            while True:
                starts.append(cur)
                if cur + chunk >= total:
                    break
                nxt = ((cur + hop) // HOP) * HOP
                cur = nxt if nxt > cur else cur + HOP
        plan = len(starts)

        if args.dry_run:
            info = {
                "input": str(src), "duration_s": round(dur, 3), "samples": total,
                "device": str(device), "chunk_samples": chunk,
                "overlap_samples": overlap, "planned_chunks": plan,
                "output": str(out_path),
            }
            print(json.dumps(info, ensure_ascii=False, indent=2) if args.json else info)
            return 0

        print(f"设备 {device} | 时长 {dur:.2f}s | 块 {args.chunk_seconds:g}s "
              f"重叠 {args.overlap_seconds:g}s -> {plan} 块")

        from model import Renaissance
        from spectral_ops import STFT, iSTFT

        model = Renaissance().to(device)
        model.load_state_dict(torch.load(str(weights), map_location=device))
        model.eval()

        stft = STFT(n_fft=N_FFT, hop_length=HOP, win_length=WIN)
        istft = iSTFT(n_fft=N_FFT, hop_length=HOP, win_length=WIN)

        ctx = {
            "torch": torch, "model": model, "stft": stft, "istft": istft,
            "wav": wav_n, "norm": norm, "device": device, "chunks_done": 0,
            "stats": {"regions": [], "oom_splits": 0},
        }

        pieces = []
        for i, s in enumerate(starts):
            e = min(s + chunk, total)
            if i == plan - 1:
                e = total
            t0 = time.time()
            pieces.extend(run_with_autosplit(ctx, s, e))
            if i == 0:
                ctx["first_call_s"] = time.time() - t0
            print(f"  [{i + 1}/{plan}] {s / SAMPLE_RATE:7.1f}-{e / SAMPLE_RATE:7.1f}s "
                  f"{time.time() - t0:6.2f}s", flush=True)

        merged = crossfade_merge(torch, pieces, total)

        arr = merged.numpy()
        if float(abs(arr).max(initial=0.0)) > 1.0:
            print("[warn] 输出峰值超过 1.0（float32 WAV 保真写入，不会削波）；"
                  "若要导出 16-bit/AAC，请先降 1-2 dB 或加限幅", file=sys.stderr)
        wavfile.write(str(out_path), SAMPLE_RATE, arr)

        elapsed = time.time() - t_start
        def dbfs(x):
            r = float(torch.sqrt(torch.mean(x ** 2)))
            return round(20 * math.log10(r), 2) if r > 0 else -120.0

        summary = {
            "input": str(src),
            "output": str(out_path),
            "duration_s": round(dur, 3),
            "sample_rate": SAMPLE_RATE,
            "device": str(device),
            "chunk_seconds": args.chunk_seconds,
            "overlap_seconds": args.overlap_seconds,
            "chunks": len(pieces),
            "oom_splits": ctx["stats"]["oom_splits"],
            "first_call_s": round(ctx.get("first_call_s", 0.0), 3),
            "elapsed_s": round(elapsed, 3),
            "realtime_factor": round(dur / elapsed, 3) if elapsed > 0 else None,
            "peak_in": round(float(torch.abs(wav).max()), 4),
            "rms_in_dbfs": dbfs(wav),
            "peak_out": round(float(merged.abs().max()), 4),
            "rms_out_dbfs": dbfs(merged),
            "weights_bytes": weights.stat().st_size,
            "peak_vram_mb": (round(torch.cuda.max_memory_allocated() / 1e6, 1)
                             if device.type == "cuda" else None),
        }
        if args.json:
            print(json.dumps(summary, ensure_ascii=False, indent=2))
        else:
            print(f"完成 -> {out_path}  ({elapsed:.1f}s, "
                  f"{summary['realtime_factor']}x 实时)")
        return 0
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
