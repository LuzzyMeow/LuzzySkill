#!/usr/bin/env python
"""Build deliverables for the rough cut: SRT, plain TXT and a FilmCraft transcript.

Maps the source transcript onto the plan's output timeline, so subtitle times
match the rendered file exactly. Keeps only words inside kept ranges.

Usage:
  python build_subtitles.py --transcript transcript_speakers.json \
      --plan edit-plan.json --out-dir out --basename game_roughcut
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import read_json, srt_from_cues, ticks, write_json  # noqa: E402


def group(words: list[dict], max_gap: float = 0.9, max_duration: float = 7.0, max_chars: int = 42) -> list[dict]:
    cues: list[dict] = []
    cur: list[dict] = []

    def flush() -> None:
        if not cur:
            return
        text = "".join(w["text"] for w in cur).strip()
        if text:
            cues.append({"start": cur[0]["start"], "end": cur[-1]["end"], "text": text})
        cur.clear()

    for w in words:
        if cur:
            if (w["start"] - cur[-1]["end"] > max_gap
                    or w["end"] - cur[0]["start"] > max_duration
                    or sum(len(x["text"]) for x in cur) + len(w["text"]) > max_chars):
                flush()
        cur.append(w)
    flush()
    return cues


def main() -> None:
    ap = argparse.ArgumentParser(description="Build SRT/TXT/FilmCraft transcript for a rough cut.")
    ap.add_argument("--transcript", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--basename", default="roughcut")
    ap.add_argument("--speaker-prefix", action="store_true", help="prefix each cue with the speaker label")
    args = ap.parse_args()

    tr = read_json(args.transcript)
    plan = read_json(args.plan)
    keep = sorted(plan.get("keep") or [], key=lambda x: float(x["start"]))
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    source_words: list[dict] = []
    for seg in tr.get("segments", []):
        speaker = seg.get("speaker")
        for w in seg.get("words", []):
            source_words.append({
                "text": w.get("text", ""),
                "start": float(w["start"]),
                "end": float(w["end"]),
                "speaker": w.get("speaker") or speaker,
            })

    kept_words: list[dict] = []
    cursor = 0.0
    txt_lines: list[str] = []
    for r in keep:
        s, e = float(r["start"]), float(r["end"])
        in_range = [w for w in source_words if s <= (w["start"] + w["end"]) / 2 < e]
        for w in in_range:
            ws = cursor + max(0.0, w["start"] - s)
            we = cursor + min(e - s, w["end"] - s)
            if we <= ws:
                continue
            kept_words.append({"text": w["text"], "start": ws, "end": we,
                               "speaker": w.get("speaker"), "source_start": w["start"]})
        seg_text = "".join(w["text"] for w in in_range).strip()
        if seg_text:
            txt_lines.append(seg_text)
        cursor += e - s

    cues = group(kept_words)
    if args.speaker_prefix:
        for c in cues:
            labels = []
            for w in kept_words:
                if c["start"] <= w["start"] <= c["end"] and w.get("speaker"):
                    labels.append(w["speaker"])
            if labels:
                c["text"] = f"[{max(set(labels), key=labels.count)}] " + c["text"]

    srt_path = out_dir / f"{args.basename}.srt"
    txt_path = out_dir / f"{args.basename}.txt"
    srt_from_cues(cues, srt_path)
    txt_path.write_text("\n".join(txt_lines), encoding="utf-8")

    # Full source transcript in FilmCraft ticks, for transcript.set on item 1.
    # FilmCraft expects speaker as an INDEX into the speakers array.
    speakers = sorted({w["speaker"] for w in source_words if w.get("speaker")})
    speaker_index = {name: i for i, name in enumerate(speakers)}
    words_ticks = []
    for w in source_words:
        if not w["text"]:
            continue
        entry = {"text": w["text"], "start": ticks(w["start"]), "end": ticks(max(w["end"], w["start"] + 0.02))}
        if w.get("speaker") in speaker_index:
            entry["speaker"] = speaker_index[w["speaker"]]
        words_ticks.append(entry)
    fc_transcript = {
        "item": 1,
        "transcript": {
            "language": tr.get("language") or "zh",
            "speakers": [{"name": s} for s in speakers] or [{"name": "说话人1"}],
            "words": words_ticks,
        },
    }
    fc_path = out_dir / f"{args.basename}.transcript.json"
    write_json(fc_path, fc_transcript)

    report = {
        "srt": str(srt_path),
        "txt": str(txt_path),
        "filmcraft_transcript": str(fc_path),
        "cues": len(cues),
        "words": len(kept_words),
        "output_duration_s": round(cursor, 3),
        "keep_ranges": len(keep),
    }
    write_json(out_dir / f"{args.basename}.deliverables.json", report)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
