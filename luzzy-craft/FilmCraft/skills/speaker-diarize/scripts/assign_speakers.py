#!/usr/bin/env python
"""Attach diarization speaker labels to a word-level transcript.

Usage:
  python assign_speakers.py transcript.json diarization.json transcript_speakers.json
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import read_json, write_json  # noqa: E402


def overlap(a0: float, a1: float, b0: float, b1: float) -> float:
    return max(0.0, min(a1, b1) - max(a0, b0))


def main() -> None:
    ap = argparse.ArgumentParser(description="Assign speakers to transcript words.")
    ap.add_argument("transcript")
    ap.add_argument("diarization")
    ap.add_argument("out")
    ap.add_argument("--gap-tolerance", type=float, default=0.5,
                    help="assign nearest speaker if word sits in a diarization gap")
    args = ap.parse_args()

    tr = read_json(args.transcript)
    di = read_json(args.diarization)
    intervals = sorted(di.get("segments", []), key=lambda s: (s["start"], s["end"]))
    labels = sorted({s["speaker"] for s in intervals}) or ["说话人1"]

    def label_for(start: float, end: float, prev: str | None) -> str | None:
        best, best_ov = None, 0.0
        for s in intervals:
            ov = overlap(start, end, s["start"], s["end"])
            if ov > best_ov:
                best, best_ov = s["speaker"], ov
        if best is not None:
            return best
        # no overlap: nearest interval within tolerance
        nearest, dist = None, 1e9
        mid = (start + end) / 2
        for s in intervals:
            d = 0.0
            if mid < s["start"]:
                d = s["start"] - mid
            elif mid > s["end"]:
                d = mid - s["end"]
            if d < dist:
                nearest, dist = s["speaker"], d
        if nearest is not None and dist <= args.gap_tolerance:
            return nearest
        return prev

    prev = labels[0] if labels else None
    for seg in tr.get("segments", []):
        counts: Counter[str] = Counter()
        for w in seg.get("words", []):
            lab = label_for(float(w["start"]), float(w["end"]), prev)
            if lab:
                w["speaker"] = lab
                counts[lab] += 1
                prev = lab
        seg["speaker"] = counts.most_common(1)[0][0] if counts else prev
        if counts and seg["speaker"] != counts.most_common(1)[0][0]:
            seg["speaker"] = counts.most_common(1)[0][0]

    tr["speakers"] = labels
    tr["diarization"] = str(Path(args.diarization).resolve())
    write_json(args.out, tr)
    counts = Counter(s.get("speaker") for s in tr.get("segments", []))
    print(json.dumps({
        "out": str(Path(args.out).resolve()),
        "speakers": labels,
        "segments_by_speaker": dict(counts),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
