#!/usr/bin/env python
"""Print transcript segments in a time range, optionally filtered by text.

Usage:
  python show_transcript.py --transcript transcript_speakers.json --from 600 --to 900
  python show_transcript.py --transcript transcript_speakers.json --grep 笑死
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import read_json  # noqa: E402


def fmt(t: float) -> str:
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}"


def main() -> None:
    ap = argparse.ArgumentParser(description="Show transcript segments for review.")
    ap.add_argument("--transcript", required=True)
    ap.add_argument("--from", dest="start", type=float, default=None)
    ap.add_argument("--to", dest="end", type=float, default=None)
    ap.add_argument("--grep", default=None, help="only segments containing this text")
    ap.add_argument("--context", type=int, default=1, help="segments of context around grep hits")
    ap.add_argument("--limit", type=int, default=400, help="max segments to print")
    args = ap.parse_args()

    tr = read_json(args.transcript)
    segs = tr.get("segments", [])
    keep_idx = set(range(len(segs)))
    if args.start is not None:
        keep_idx = {i for i in keep_idx if segs[i].get("end", 0) >= args.start}
    if args.end is not None:
        keep_idx = {i for i in keep_idx if segs[i].get("start", 0) <= args.end}

    if args.grep:
        hits = [i for i in keep_idx if args.grep.lower() in (segs[i].get("text") or "").lower()]
        expanded = set()
        for i in hits:
            expanded.update(range(max(0, i - args.context), min(len(segs), i + args.context + 1)))
        keep_idx &= expanded

    printed = 0
    for i in sorted(keep_idx):
        seg = segs[i]
        sp = seg.get("speaker") or ""
        text = (seg.get("text") or "").replace("\n", " ")
        print(f"[{fmt(float(seg['start']))} - {fmt(float(seg['end']))}] {sp}{'：' if sp else ''}{text}")
        printed += 1
        if printed >= args.limit:
            print(f"... (limit {args.limit} reached)")
            break
    print(f"[segments shown: {printed}]")


if __name__ == "__main__":
    main()
