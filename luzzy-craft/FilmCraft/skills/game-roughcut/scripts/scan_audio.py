#!/usr/bin/env python
"""Scan a long recording's audio for loudness / energy events that mark highlights.

Reads the 16 kHz mono wav produced by the asr-local skill in 5-minute blocks,
so memory stays flat on 3-5 hour files. Emits per-0.5 s features plus merged
"loud peaks" that build_candidates.py combines with transcript cues.

Usage:
  python scan_audio.py audio16k.wav audio_features.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import write_json  # noqa: E402

import numpy as np  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description="Audio feature scan for highlight detection.")
    ap.add_argument("wav", help="16 kHz mono wav")
    ap.add_argument("out", help="audio_features.json")
    ap.add_argument("--frame", type=float, default=0.5, help="frame length seconds")
    ap.add_argument("--block", type=float, default=300.0, help="read block seconds")
    ap.add_argument("--peak-db", type=float, default=6.0, help="dB above local baseline = loud event")
    ap.add_argument("--min-peak", type=float, default=1.0, help="minimum loud event seconds")
    args = ap.parse_args()

    import soundfile as sf

    info = sf.info(args.wav)
    sr = info.samplerate
    if sr != 16000:
        raise SystemExit(f"expected 16 kHz wav, got {sr}")
    frame = max(0.2, float(args.frame))
    frame_len = int(round(frame * sr))
    hop = frame_len
    win = np.hanning(frame_len).astype(np.float32)
    freqs = np.fft.rfftfreq(frame_len, 1.0 / sr).astype(np.float32)

    t_all, db_all, zcr_all, cen_all, flux_all = [], [], [], [], []
    prev_spec = None
    offset = 0.0
    for block in sf.blocks(args.wav, blocksize=int(args.block * sr), dtype="float32", always_2d=True):
        mono = block.mean(axis=1) if block.shape[1] > 1 else block[:, 0]
        n = (len(mono) // frame_len) * frame_len
        if n == 0:
            continue
        frames = mono[:n].reshape(-1, frame_len)
        rms = np.sqrt(np.mean(frames * frames, axis=1) + 1e-12)
        db = 20.0 * np.log10(rms + 1e-9)
        signs = np.signbit(frames)
        zcr = np.mean(signs[:, 1:] != signs[:, :-1], axis=1)
        spec = np.abs(np.fft.rfft(frames * win, axis=1)) + 1e-9
        cen = (spec * freqs).sum(axis=1) / spec.sum(axis=1)
        if prev_spec is None:
            flux = np.zeros(len(frames), dtype=np.float32)
        else:
            stacked = np.vstack([prev_spec[None, :], spec])
            diff = np.diff(stacked, axis=0)
            flux = np.maximum(diff, 0).sum(axis=1) / (spec.sum(axis=1) + 1e-9)
        for i in range(len(frames)):
            t_all.append(round(offset + i * frame, 3))
        db_all.extend(db.tolist())
        zcr_all.extend(zcr.tolist())
        cen_all.extend(cen.tolist())
        flux_all.extend(flux.tolist())
        prev_spec = spec[-1]
        offset += n / sr

    db_arr = np.asarray(db_all, dtype=np.float32)
    # Local baseline: median per 5-minute window keeps long quiet stretches from
    # hiding loud moments, while a global fallback covers very short files.
    n = len(db_arr)
    block_frames = max(1, int(300 / frame))
    baseline = np.empty(n, dtype=np.float32)
    for i in range(0, n, block_frames):
        chunk = db_arr[i:i + block_frames]
        baseline[i:i + len(chunk)] = np.median(chunk)
    excess = db_arr - baseline

    peaks: list[dict] = []
    above = excess >= args.peak_db
    i = 0
    while i < n:
        if not above[i]:
            i += 1
            continue
        j = i
        while j < n and above[j]:
            j += 1
        duration = (j - i) * frame
        if duration >= args.min_peak:
            peaks.append({
                "start": round(float(t_all[i]), 3),
                "end": round(float(t_all[j - 1]) + frame, 3),
                "duration": round(duration, 3),
                "db_excess": round(float(excess[i:j].max()), 2),
            })
        i = j

    spec_out = {
        "wav": str(Path(args.wav).resolve()),
        "duration_s": round(offset, 3),
        "frame_s": frame,
        "frames": {
            "t": t_all,
            "db": [round(x, 2) for x in db_all],
            "zcr": [round(x, 4) for x in zcr_all],
            "centroid": [round(x, 1) for x in cen_all],
            "flux": [round(x, 4) for x in flux_all],
        },
        "baseline_db": round(float(np.median(db_arr)), 2) if n else None,
        "loud_peaks": peaks,
        "stats": {
            "frames": n,
            "db_p05": round(float(np.percentile(db_arr, 5)), 1) if n else None,
            "db_p50": round(float(np.percentile(db_arr, 50)), 1) if n else None,
            "db_p95": round(float(np.percentile(db_arr, 95)), 1) if n else None,
            "peak_count": len(peaks),
        },
    }
    write_json(args.out, spec_out)
    print(json.dumps({
        "out": str(Path(args.out).resolve()),
        "duration_s": spec_out["duration_s"],
        "frames": n,
        "loud_peaks": len(peaks),
        "db_p50": spec_out["stats"]["db_p50"],
        "db_p95": spec_out["stats"]["db_p95"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
