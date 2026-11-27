#!/usr/bin/env python
"""Render an edit-plan.json as a FilmCraft project, EDL and final media file.

The plan is the editable source of truth:

  {
    "source": "D:/game/recording.mov",
    "project_name": "recording_roughcut",
    "width": 1920, "height": 1080, "fps": 90,
    "keep": [
      {"id": "c01", "start": 612.4, "end": 648.9, "reason": "..."},
      ...
    ],
    "export": {"bitrate_kbps": 20000, "audio_bitrate_kbps": 320}
  }

Every keep range becomes one clip on V1/A1, back to back, in plan order.
FilmCraft opens the saved .fcproj for fine editing; the exported file keeps
the source's H.264 Main / 90 fps / yuv420p / AAC 48 kHz stereo profile.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import find_filmcraft, probe_media, read_json, ticks, write_json  # noqa: E402


def run_lines(cli: Path, lines: list[dict], work_dir: Path) -> list[dict]:
    script = work_dir / "filmcraft_run.jsonl"
    script.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in lines) + "\n", encoding="utf-8")
    proc = subprocess.run(
        [str(cli), "run", str(script)],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
    )
    results = []
    for raw in (proc.stdout or "").splitlines():
        raw = raw.strip()
        if not raw:
            continue
        try:
            results.append(json.loads(raw))
        except json.JSONDecodeError:
            results.append({"raw": raw})
    if proc.returncode != 0:
        tail = (proc.stderr or proc.stdout or "")[-4000:]
        raise RuntimeError(f"filmcraft run failed ({proc.returncode})\n{tail}")
    bad = [r for r in results if r.get("ok") is False]
    if bad:
        raise RuntimeError(f"filmcraft command failed: {json.dumps(bad, ensure_ascii=False)[:2000]}")
    return results


def main() -> None:
    ap = argparse.ArgumentParser(description="Render a rough-cut plan with FilmCraft.")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out-dir", required=True, help="directory for .fcproj / .edl / exported media")
    ap.add_argument("--basename", default=None, help="output basename (default: project_name)")
    ap.add_argument("--no-export", action="store_true", help="only build and save the project + EDL")
    ap.add_argument("--no-edl", action="store_true")
    ap.add_argument("--transcript", default=None,
                    help="*.transcript.json from build_subtitles.py; imported via transcript.set")
    ap.add_argument("--force", action="store_true",
                    help="allow overwriting existing .fcproj/.edl/.mov outputs")
    args = ap.parse_args()

    plan = read_json(args.plan)
    source = Path(plan["source"]).resolve()
    if not source.is_file():
        raise SystemExit(f"source not found: {source}")
    keep = plan.get("keep") or []
    if not keep:
        raise SystemExit("plan has no keep ranges")

    info = probe_media(source)
    v = info.get("video") or {}
    width = int(plan.get("width") or v.get("width") or 1920)
    height = int(plan.get("height") or v.get("height") or 1080)
    fps = float(plan.get("fps") or v.get("fps_float") or 90.0)
    # Match the source bitrate by default: round its video bitrate to the
    # nearest 1 Mbps step (20.04 Mbps -> 20000 kbps, 28.16 -> 28000).
    src_bitrate_bps = int(v.get("bitrate_bps") or 0)
    default_bitrate_kbps = max(1000, int(round(src_bitrate_bps / 1_000_000)) * 1000) if src_bitrate_bps else 20000
    duration = float(info.get("duration_s") or 0)

    ranges = []
    prev_end = 0.0
    for i, item in enumerate(keep):
        start, end = float(item["start"]), float(item["end"])
        if end <= start:
            raise SystemExit(f"keep[{i}] end <= start: {item}")
        if start < prev_end - 0.001:
            raise SystemExit(f"keep[{i}] overlaps or is out of order: {item}")
        if duration and end > duration + 0.01:
            raise SystemExit(f"keep[{i}] ends past source duration {duration:.2f}: {item}")
        prev_end = end
        ranges.append({"id": item.get("id") or f"k{i + 1:02d}", "start": start, "end": end,
                       "reason": item.get("reason", "")})

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    name = args.basename or plan.get("project_name") or source.stem
    project_path = out_dir / f"{name}.fcproj"
    edl_path = out_dir / f"{name}.edl"
    video_path = out_dir / f"{name}.mov"

    existing = [p for p in (project_path, edl_path, video_path,
                            Path(str(video_path) + ".mp4")) if p.exists()]
    if existing and not args.force:
        raise SystemExit("refusing to overwrite existing output(s): "
                         + ", ".join(str(p) for p in existing)
                         + "\nuse --force or a different --basename")

    cli = find_filmcraft()
    lines: list[dict] = [
        {"id": "file.newProject", "params": {"name": name}},
        {"id": "file.import", "params": {"paths": [str(source)]}},
        # No fromItem: start from an EMPTY sequence. fromItem would pre-fill the
        # timeline with the whole source and leave a trailing full-length clip.
        {"id": "file.newSequence", "params": {
            "name": "Rough Cut", "width": width, "height": height, "fps": fps,
            "sampleRate": 48000, "video": 3, "audio": 3,
        }},
    ]
    cursor = 0.0
    for r in ranges:
        dur = r["end"] - r["start"]
        lines.append({"id": "timeline.place", "params": {
            "item": 1, "track": "V1", "audioTrack": "A1",
            "time": ticks(cursor), "sourceIn": ticks(r["start"]), "duration": ticks(dur),
            "video": True, "audio": True,
        }})
        cursor += dur
    if args.transcript:
        fc = read_json(args.transcript)
        lines.append({"id": "transcript.set", "params": {"item": 1, "transcript": fc["transcript"]}})
    lines.append({"id": "file.save", "params": {"path": str(project_path)}})
    if not args.no_edl:
        lines.append({"id": "file.exportEdl", "params": {"path": str(edl_path)}})

    exp = plan.get("export") or {}
    if not args.no_export:
        settings = {
            "audio": {
                "codec": "aac",
                "bitrate_kbps": int(exp.get("audio_bitrate_kbps", 320)),
                "sample_rate": 48000,
                "channels": 2,
                "bits": 16,
            }
        }
        lines.append({"id": "file.exportMedia", "params": {
            "path": str(video_path),
            "format": "h264",
            "h264Profile": "main",
            "width": width, "height": height, "fps": fps,
            "bitrateKbps": int(exp.get("bitrate_kbps", default_bitrate_kbps)),
            "bitrateMode": "vbr1Pass",
            "audio": True,
            "settings": settings,
            "wait": True,
        }})

    results = run_lines(cli, lines, out_dir)
    produced = video_path if video_path.is_file() else None
    if produced is None and not args.no_export:
        candidates = sorted(out_dir.glob(name + "*.mp4")) + sorted(out_dir.glob(name + "*.mov"))
        produced = candidates[0] if candidates else None
    # FilmCraft appends .mp4 to a .mov request; normalise the deliverable name.
    if produced and produced.name.endswith(".mov.mp4"):
        target = produced.with_name(produced.name[:-4])
        if not target.exists():
            import os
            os.replace(produced, target)
            produced = target

    summary = {
        "project": str(project_path),
        "edl": None if args.no_edl else str(edl_path),
        "video": str(produced) if produced else None,
        "clips": len(ranges),
        "planned_duration_s": round(cursor, 3),
        "commands": len(lines),
        "results_tail": results[-2:],
    }
    if produced:
        out_info = probe_media(produced)
        summary["output"] = out_info
        summary["duration_delta_s"] = round(float(out_info.get("duration_s") or 0) - cursor, 3)
    write_json(out_dir / "render_report.json", summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
