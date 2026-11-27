#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""compare_spectra.py — A/B 频谱与电平对照，用来给"修没修好"提供数字证据。

用法:
    python compare_spectra.py 原始.wav 修复后.wav [--start 40 --dur 20] [--json]

输出：分段能量占比表、能量分位频率（f50/f95/f99）、RMS/峰值、以及按倍频程的增益差。
不做任何"听感"判断 —— 听感必须人来听，脚本只给可复现的数字。
"""
import argparse
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

BANDS = [
    (0, 100), (100, 300), (300, 1000), (1000, 4000), (4000, 8000),
    (8000, 12000), (12000, 16000), (16000, 18000), (18000, 20000), (20000, 24000),
]


def find_ffmpeg():
    """用统一的定位器：会跳过「有版本号但解不了 wav」的裁剪版 ffmpeg。"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import ffmpeg_locator

    exe = ffmpeg_locator.find_ffmpeg()
    if ffmpeg_locator.last_reason:
        print(f"[ffmpeg] {ffmpeg_locator.last_reason}", file=sys.stderr)
    return exe


def load(path, sr=48000):
    import numpy as np
    from scipy.io import wavfile

    ff = find_ffmpeg()
    tmp = Path(tempfile.mkdtemp(prefix="cmp_")) / "x.wav"
    subprocess.run([ff, "-nostdin", "-v", "error", "-y", "-i", str(path), "-ac", "1",
                    "-ar", str(sr), "-c:a", "pcm_f32le", str(tmp)], check=True)
    fs, data = wavfile.read(str(tmp))
    tmp.unlink(missing_ok=True)
    return data.astype(np.float32)


def analyse(x, sr, np):
    n = 4096
    hop = 2048
    win = np.hanning(n).astype(np.float32)
    frames = []
    for i in range(0, max(0, len(x) - n), hop):
        seg = x[i:i + n] * win
        frames.append(np.abs(np.fft.rfft(seg)) ** 2)
    if not frames:
        return None
    p = np.mean(np.array(frames), axis=0)
    freqs = np.fft.rfftfreq(n, 1 / sr)
    total = p.sum()
    out = {"band_share": {}, "band_db": {}, "x": [], "y": [], "p": p, "f": freqs,
           "rms_dbfs": round(20 * math.log10(float(np.sqrt(np.mean(x ** 2)) + 1e-12)), 2),
           "peak": round(float(np.max(np.abs(x))), 4)}
    cum = np.cumsum(p) / total
    for q in (50, 95, 99):
        idx = int(np.searchsorted(cum, q / 100.0))
        out[f"f{q}"] = int(freqs[min(idx, len(freqs) - 1)])
    for lo, hi in BANDS:
        m = (freqs >= lo) & (freqs < hi)
        share = float(p[m].sum() / total) if total > 0 else 0.0
        out["band_share"][f"{lo}-{hi}"] = round(share * 100, 2)
        out["band_db"][f"{lo}-{hi}"] = round(10 * math.log10(share + 1e-12), 2)
    out.pop("p"); out.pop("f")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("before")
    ap.add_argument("after")
    ap.add_argument("--start", type=float, default=None, help="起始秒（默认全片）")
    ap.add_argument("--dur", type=float, default=20.0, help="分析时长秒")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    import numpy as np

    sr = 48000
    xb, xa = load(a.before, sr), load(a.after, sr)
    if a.start is not None:
        s = int(a.start * sr)
        e = s + int(a.dur * sr)
        xb, xa = xb[s:e], xa[s:e]

    mb, ma = analyse(xb, sr, np), analyse(xa, sr, np)
    if mb is None or ma is None:
        raise SystemExit("片段太短，无法分析（至少 4096 采样）")

    rows = []
    for lo, hi in BANDS:
        k = f"{lo}-{hi}"
        rows.append((k, mb["band_share"][k], ma["band_share"][k],
                     round(ma["band_db"][k] - mb["band_db"][k], 2)))
    res = {
        "before": {k: mb[k] for k in ("rms_dbfs", "peak", "f50", "f95", "f99")},
        "after": {k: ma[k] for k in ("rms_dbfs", "peak", "f50", "f95", "f99")},
        "bands": [{"band_hz": r[0], "share_before_pct": r[1], "share_after_pct": r[2],
                   "delta_db": r[3]} for r in rows],
    }
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0

    print(f"{'频段Hz':>14} {'前占比%':>9} {'后占比%':>9} {'变化dB':>8}")
    for k, b, c, d in rows:
        print(f"{k:>14} {b:>9.2f} {c:>9.2f} {d:>+8.2f}")
    print()
    for tag, m in (("前", mb), ("后", ma)):
        print(f"{tag}: RMS {m['rms_dbfs']} dBFS | 峰值 {m['peak']} | "
              f"f50 {m['f50']}Hz f95 {m['f95']}Hz f99 {m['f99']}Hz")
    return 0


if __name__ == "__main__":
    sys.exit(main())
