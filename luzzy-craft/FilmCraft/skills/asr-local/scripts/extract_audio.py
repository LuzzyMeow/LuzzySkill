#!/usr/bin/env python
"""Extract a 16 kHz mono WAV from any media file for ASR.

Examples:
  python extract_audio.py game.mov work/audio16k.wav
  python extract_audio.py game.mov work/audio16k.wav --mode mid
  python extract_audio.py game.mov work/block.wav --start 612.4 --duration 180
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ensure_wav16k, probe_media  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description="Extract 16 kHz mono WAV for ASR.")
    ap.add_argument("input", help="source video/audio file")
    ap.add_argument("output", help="output .wav path")
    ap.add_argument("--mode", default="mid", choices=["mid", "mix", "left", "right"],
                    help="mid = (L+R)/2 (default, best for centred game dialogue); mix = ffmpeg downmix")
    ap.add_argument("--start", type=float, default=None, help="start seconds")
    ap.add_argument("--duration", type=float, default=None, help="duration seconds")
    args = ap.parse_args()

    out = ensure_wav16k(args.input, args.output, mode=args.mode, start=args.start, duration=args.duration)
    info = probe_media(out)
    print(json.dumps({
        "output": str(out.resolve()),
        "duration_s": info.get("duration_s"),
        "sample_rate": (info.get("audio") or {}).get("sample_rate"),
        "mode": args.mode,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
