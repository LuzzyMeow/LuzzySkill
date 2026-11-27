#!/usr/bin/env python
"""Find a local audio skill without hardcoding its folder name.

Searches for a sibling skill whose directory name contains "audio" or "音频"
and prints its SKILL.md path plus the lines that look like vocal-separation
instructions. The agent still reads the found SKILL.md before using it.

Usage:
  python find_audio_skill.py
  python find_audio_skill.py --root "D:/skills"
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import skills_root  # noqa: E402


def candidate_roots() -> list[Path]:
    roots: list[Path] = []
    env = os.environ.get("LUZZY_SKILLS_DIR")
    if env:
        roots.append(Path(env))
    p = skills_root()
    for _ in range(7):
        roots.append(p)
        if p.parent == p:
            break
        p = p.parent
    return list(dict.fromkeys(roots))


def main() -> None:
    ap = argparse.ArgumentParser(description="Locate a sibling audio skill.")
    ap.add_argument("--root", default=None, help="extra skills root to scan")
    args = ap.parse_args()

    roots = ([Path(args.root)] if args.root else []) + candidate_roots()
    hits: list[dict] = []
    seen: set[Path] = set()
    for root in roots:
        if not root.is_dir() or root in seen:
            continue
        seen.add(root)
        try:
            children = sorted(root.iterdir())
        except OSError:
            continue
        for child in children:
            if not child.is_dir() or not (child / "SKILL.md").is_file():
                continue
            name = child.name.lower()
            if "audio" not in name and "音频" not in name:
                continue
            text = (child / "SKILL.md").read_text(encoding="utf-8", errors="replace")
            lines = [ln.strip() for ln in text.splitlines()
                     if any(k in ln.lower() for k in ("separate", "separation", "vocals", "人声", "分离"))]
            hits.append({
                "path": str(child.resolve()),
                "skill_md": str((child / "SKILL.md").resolve()),
                "interesting_lines": lines[:12],
            })
    print(json.dumps({"found": len(hits), "candidates": hits}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
