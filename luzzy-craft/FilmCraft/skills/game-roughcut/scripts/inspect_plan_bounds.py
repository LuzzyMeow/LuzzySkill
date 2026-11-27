#!/usr/bin/env python
"""Inspect an edit plan's cut boundaries against the transcript words.

Prints, for every keep range, the words immediately before/after each boundary
and flags boundaries that land inside a spoken word.

Usage:
  python inspect_plan_bounds.py --plan edit-plan.json --transcript transcript_speakers.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import read_json  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description="Check cut boundaries against transcript words.")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--transcript", required=True)
    args = ap.parse_args()

    plan = read_json(args.plan)
    tr = read_json(args.transcript)
    words = []
    for seg in tr.get("segments", []):
        for w in seg.get("words", []):
            words.append({"text": w.get("text", ""), "start": float(w["start"]),
                          "end": float(w["end"]), "speaker": w.get("speaker") or seg.get("speaker")})
    words.sort(key=lambda w: w["start"])

    def inside(t: float):
        for w in words:
            if w["start"] + 0.05 < t < w["end"] - 0.05:
                return w
        return None

    def before(t: float):
        prev = [w for w in words if w["end"] <= t]
        return prev[-1] if prev else None

    def after(t: float):
        nxt = [w for w in words if w["start"] >= t]
        return nxt[0] if nxt else None

    rows = []
    issues = 0
    for item in plan.get("keep", []):
        s, e = float(item["start"]), float(item["end"])
        row = {
            "id": item.get("id"),
            "start": s, "end": e, "duration": round(e - s, 3),
            "start_inside_word": inside(s),
            "end_inside_word": inside(e),
            "word_before_start": before(s),
            "word_after_start": after(s),
            "word_before_end": before(e),
            "word_after_end": after(e),
        }
        if row["start_inside_word"] or row["end_inside_word"]:
            issues += 1
        rows.append(row)
    print(json.dumps({"ranges": rows, "ranges_with_mid_word_cuts": issues,
                      "total_keep_s": round(sum(r["duration"] for r in rows), 3)},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
