#!/usr/bin/env python
"""Summarise an edit plan before rendering: duration, ranges, gaps.

Usage:
  python plan_report.py --plan edit-plan.json [--source-duration 7300]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import read_json  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description="Summarise an edit plan.")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--source-duration", type=float, default=None)
    args = ap.parse_args()
    plan = read_json(args.plan)
    keep = plan.get("keep") or []
    dur = [float(x["end"]) - float(x["start"]) for x in keep]
    total = sum(dur)
    gaps = [float(keep[i]["start"]) - float(keep[i - 1]["end"]) for i in range(1, len(keep))]
    src = args.source_duration or plan.get("source_duration_s")
    print(json.dumps({
        "ranges": len(keep),
        "total_keep_s": round(total, 2),
        "total_keep_hms": f"{int(total // 3600):02d}:{int(total % 3600 // 60):02d}:{total % 60:05.2f}",
        "source_duration_s": src,
        "kept_percent": round(total / src * 100, 1) if src else None,
        "min_range_s": round(min(dur), 2) if dur else None,
        "max_range_s": round(max(dur), 2) if dur else None,
        "median_range_s": round(sorted(dur)[len(dur) // 2], 2) if dur else None,
        "gaps_removed_s": round(sum(gaps), 2) if gaps else 0,
        "overlaps_or_out_of_order": sum(1 for g in gaps if g < 0),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
