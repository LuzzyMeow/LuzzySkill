#!/usr/bin/env python
"""Turn a transcript + audio features into ranked rough-cut candidate windows.

This is deliberately a candidate generator, not an editor. The agent reads
candidates.json plus the transcript and hand-writes the final edit-plan.json;
the script only guarantees deterministic, explainable shortlist math.

Usage:
  python build_candidates.py --transcript transcript_speakers.json \
      --features audio_features.json --out candidates.json --max 60
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import read_json, write_json  # noqa: E402

LAUGH = re.compile(r"哈{2,}|嘿嘿|呵呵|笑死|绷不住|乐死|hhh+|233|草{2,}", re.I)
EXCLAIM = re.compile(r"卧槽|我靠|我操|牛逼|牛啊|厉害|天哪|不是吧|真的假的|完了|寄了|绝了|离谱|哎哟|我去|好家伙|这也行|可以啊|漂亮|小心|快跑|来了来了|打他|冲啊|上啊|救命|别别别")
QUESTION = re.compile(r"[?？]|什么|怎么|为什么|哪|谁|是不是|要不要|干嘛")
PAIN = re.compile(r"疼|死了|血|倒了|没了|不要|别呀|救我")


def audio_stats(features: dict, start: float, end: float) -> dict:
    frames = features.get("frames") or {}
    ts = frames.get("t") or []
    dbs = frames.get("db") or []
    flux = frames.get("flux") or []
    if not ts:
        return {"db_max": None, "excess_max": None, "flux_max": None}
    i0 = max(0, int((start - 1.0) / features.get("frame_s", 0.5)))
    i1 = min(len(ts), int((end + 1.0) / features.get("frame_s", 0.5)) + 1)
    seg_db = dbs[i0:i1]
    seg_flux = flux[i0:i1]
    if not seg_db:
        return {"db_max": None, "excess_max": None, "flux_max": None}
    # local baseline from the 60 s around this window
    b0 = max(0, int((start - 30) / features.get("frame_s", 0.5)))
    b1 = min(len(dbs), int((end + 30) / features.get("frame_s", 0.5)))
    base = sorted(dbs[b0:b1])[len(dbs[b0:b1]) // 2] if b1 > b0 else features.get("baseline_db", -40)
    return {
        "db_max": round(max(seg_db), 1),
        "excess_max": round(max(seg_db) - base, 1),
        "flux_max": round(max(seg_flux), 3) if seg_flux else None,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Build ranked candidate windows for a rough cut.")
    ap.add_argument("--transcript", required=True)
    ap.add_argument("--features", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--max", type=int, default=60, help="max candidates to keep")
    ap.add_argument("--min-score", type=float, default=2.0)
    ap.add_argument("--pre-roll", type=float, default=3.0)
    ap.add_argument("--post-roll", type=float, default=4.0)
    ap.add_argument("--max-window", type=float, default=60.0)
    args = ap.parse_args()

    tr = read_json(args.transcript)
    feat = read_json(args.features)
    duration = float(tr.get("duration_s") or feat.get("duration_s") or 0)

    scored: list[dict] = []
    for idx, seg in enumerate(tr.get("segments", [])):
        text = (seg.get("text") or "").strip()
        if not text:
            continue
        words = seg.get("words") or []
        dur = max(0.5, float(seg["end"]) - float(seg["start"]))
        rate = len(words) / dur
        score = 0.0
        reasons: list[str] = []
        if LAUGH.search(text):
            score += 3.0
            reasons.append("笑声")
        if EXCLAIM.search(text):
            score += 2.5
            reasons.append("惊呼/情绪爆发")
        if QUESTION.search(text):
            score += 1.0
            reasons.append("提问/互动")
        if PAIN.search(text):
            score += 1.0
            reasons.append("受击/危险")
        if rate >= 4.0 and len(words) >= 3:
            score += 1.0
            reasons.append("语速快")
        a = audio_stats(feat, float(seg["start"]), float(seg["end"]))
        ex = a.get("excess_max")
        if ex is not None:
            if ex >= 10:
                score += 3.0
                reasons.append("音量强峰")
            elif ex >= 7:
                score += 2.0
                reasons.append("音量峰值")
            elif ex >= 4:
                score += 1.0
                reasons.append("音量抬升")
        scored.append({
            "index": idx,
            "start": float(seg["start"]),
            "end": float(seg["end"]),
            "text": text,
            "speaker": seg.get("speaker"),
            "score": round(score, 2),
            "reasons": reasons,
            "audio": a,
            "word_rate": round(rate, 2),
        })

    # Seed windows around every segment carrying signal.
    windows: list[dict] = []
    for s in scored:
        if s["score"] < args.min_score:
            continue
        w0 = max(0.0, s["start"] - args.pre_roll)
        w1 = min(duration, s["end"] + args.post_roll)
        windows.append({"start": w0, "end": w1, "seed": s["index"], "seed_score": s["score"]})
    windows.sort(key=lambda w: (w["start"], w["end"]))

    # Merge overlapping / near-touching windows, splitting anything too long.
    merged: list[dict] = []
    for w in windows:
        if merged and w["start"] <= merged[-1]["end"] + 2.0:
            merged[-1]["end"] = max(merged[-1]["end"], w["end"])
            merged[-1]["seed_score"] = max(merged[-1]["seed_score"], w["seed_score"])
        else:
            merged.append(dict(w))
    pieces: list[dict] = []
    for w in merged:
        if w["end"] - w["start"] <= args.max_window:
            pieces.append(w)
            continue
        # too long: cut at the seed segment midpoint +/- half window
        seed = next((s for s in scored if s["index"] == w["seed"]), None)
        if seed:
            mid = (seed["start"] + seed["end"]) / 2
            pieces.append({"start": max(w["start"], mid - args.max_window / 2),
                           "end": min(w["end"], mid + args.max_window / 2),
                           "seed": w["seed"], "seed_score": w["seed_score"]})
        else:
            pieces.append(w)

    out: list[dict] = []
    for i, w in enumerate(pieces, 1):
        inside = [s for s in scored if s["end"] > w["start"] and s["start"] < w["end"]]
        if not inside:
            continue
        total = sum(s["score"] for s in inside)
        audio_max = max((s["audio"].get("excess_max") or 0) for s in inside)
        if audio_max >= 10:
            total += 2
        elif audio_max >= 7:
            total += 1
        reasons = Counter()
        for s in inside:
            for r in s["reasons"]:
                reasons[r] += 1
        speakers = sorted({s["speaker"] for s in inside if s.get("speaker")})
        excerpt = "".join(s["text"] for s in sorted(inside, key=lambda x: x["start"]))
        out.append({
            "id": f"c{i:02d}",
            "start": round(w["start"], 3),
            "end": round(w["end"], 3),
            "duration": round(w["end"] - w["start"], 3),
            "score": round(total, 2),
            "density": round(total / max(1.0, w["end"] - w["start"]), 3),
            "reasons": [r for r, _ in reasons.most_common()],
            "speakers": speakers,
            "excerpt": excerpt[:300],
            "segment_indices": [s["index"] for s in sorted(inside, key=lambda x: x["start"])],
        })

    out.sort(key=lambda c: (-c["score"], c["start"]))
    selected = out[: args.max]
    selected.sort(key=lambda c: c["start"])
    for i, c in enumerate(selected, 1):
        c["id"] = f"c{i:02d}"

    payload = {
        "transcript": str(Path(args.transcript).resolve()),
        "features": str(Path(args.features).resolve()),
        "duration_s": duration,
        "candidate_count": len(selected),
        "total_candidates_before_cap": len(out),
        "candidates": selected,
        "stats": {
            "segments": len(tr.get("segments", [])),
            "scored_segments": len(scored),
            "seed_windows": len(windows),
        },
    }
    write_json(args.out, payload)
    print(json.dumps({
        "out": str(Path(args.out).resolve()),
        "candidate_count": len(selected),
        "top": [{"id": c["id"], "start": c["start"], "end": c["end"], "score": c["score"], "reasons": c["reasons"]} for c in selected[:10]],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
