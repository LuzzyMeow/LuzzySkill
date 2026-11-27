#!/usr/bin/env python
"""Self-check a rendered rough cut: duration, streams, sample frames, audio level.

Usage:
  python verify_cut.py --plan edit-plan.json --video out/game_roughcut.mov --out-dir out
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import find_ffmpeg, probe_media, read_json, write_json  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify a rendered rough cut.")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--video", required=True)
    ap.add_argument("--out-dir", default=None)
    args = ap.parse_args()

    plan = read_json(args.plan)
    video = Path(args.video).resolve()
    out_dir = Path(args.out_dir).resolve() if args.out_dir else video.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    info = probe_media(video)
    planned = sum(float(x["end"]) - float(x["start"]) for x in plan.get("keep", []))
    actual = float(info.get("duration_s") or 0)
    fps = float((info.get("video") or {}).get("fps_float") or 0)
    tolerance = max(0.12, (2.0 / fps) if fps else 0.12)

    ffmpeg = find_ffmpeg()
    frames = []
    for label, frac in (("start", 0.02), ("middle", 0.5), ("end", 0.98)):
        t = max(0.0, actual * frac)
        png = out_dir / f"check_{label}.png"
        cmd = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.3f}",
               "-i", str(video), "-frames:v", "1", str(png)]
        subprocess.run(cmd, capture_output=True)
        if png.is_file():
            frames.append(str(png))

    # Audio level check
    proc = subprocess.run([ffmpeg, "-hide_banner", "-i", str(video), "-af", "volumedetect",
                           "-vn", "-f", "null", "-"], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    log = (proc.stderr or "") + (proc.stdout or "")
    mean = re.search(r"mean_volume:\s*(-?[\d.]+) dB", log)
    maxv = re.search(r"max_volume:\s*(-?[\d.]+) dB", log)

    checks = {
        "duration_ok": abs(actual - planned) <= tolerance,
        "has_video": bool(info.get("video")),
        "has_audio": bool(info.get("audio")),
        "fps_match_plan": (not plan.get("fps")) or abs(fps - float(plan["fps"])) < 0.01,
        "frames_sampled": len(frames),
    }
    report = {
        "video": str(video),
        "planned_duration_s": round(planned, 3),
        "actual_duration_s": round(actual, 3),
        "duration_delta_s": round(actual - planned, 3),
        "tolerance_s": round(tolerance, 3),
        "video_stream": info.get("video"),
        "audio_stream": info.get("audio"),
        "audio_mean_db": float(mean.group(1)) if mean else None,
        "audio_max_db": float(maxv.group(1)) if maxv else None,
        "sample_frames": frames,
        "checks": checks,
        "all_ok": all(checks.values()),
    }
    write_json(out_dir / "verify_report.json", report)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
