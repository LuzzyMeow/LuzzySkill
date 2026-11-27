#!/usr/bin/env python3
"""Validate a generated distillation skill.

Usage:
  python validate_output.py <skill-dir> --mode document|persona|method|hybrid
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ABS_WIN = re.compile(r"[A-Za-z]:\\")
ABS_POSIX = re.compile(r"(?<![\w.])/(?:home|Users|root|mnt|var|opt)/")
REQUIRED = {
    "document": ["SKILL.md", "chapters", "glossary.md", "patterns.md", "cheatsheet.md"],
    "persona": ["SKILL.md", "references/casebook.md", "references/voice.md"],
    "method": ["SKILL.md", "BOOK_OVERVIEW.md", "verified.md", "candidates"],
    "hybrid": ["SKILL.md", "references"],
}


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    if not m:
        return {}
    raw = m.group(1)
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(raw)
        return data if isinstance(data, dict) else {}
    except Exception:
        data: dict[str, str] = {}
        for line in raw.splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                data[k.strip()] = v.strip().strip('"').strip("'")
        return data


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("skill_dir")
    ap.add_argument("--mode", required=True, choices=sorted(REQUIRED))
    args = ap.parse_args()

    root = Path(args.skill_dir).resolve()
    print(f"Validating: {root}  (mode={args.mode})")
    failures: list[str] = []
    warnings: list[str] = []

    skill_md = root / "SKILL.md"
    if not skill_md.exists():
        failures.append("SKILL.md not found")
        text = ""
    else:
        text = skill_md.read_text(encoding="utf-8", errors="replace")

    fm = parse_frontmatter(text)
    name = str(fm.get("name", "")).strip()
    desc = str(fm.get("description", "")).strip()
    if not name:
        failures.append("frontmatter missing 'name'")
    elif not KEBAB.match(name):
        failures.append(f"name '{name}' is not kebab-case")
    if not desc:
        failures.append("frontmatter missing 'description'")
    elif len(desc) > 1024:
        warnings.append(f"description is {len(desc)} chars (recommended <= 1024)")

    for rel in REQUIRED[args.mode]:
        p = root / rel
        if p.exists():
            print(f"[OK]   {rel}")
        else:
            failures.append(f"missing required path: {rel}")

    if args.mode == "document" and (root / "chapters").exists():
        chapters = list((root / "chapters").glob("*.md"))
        if not chapters:
            failures.append("chapters/ contains no .md files")
        else:
            print(f"[OK]   {len(chapters)} chapter file(s)")

    # absolute-path hygiene across text files
    offenders: list[str] = []
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in {".md", ".json", ".yaml", ".yml", ".txt"}:
            continue
        try:
            body = p.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        if ABS_WIN.search(body) or ABS_POSIX.search(body):
            offenders.append(str(p.relative_to(root)))
    if offenders:
        warnings.append("absolute paths found in: " + ", ".join(offenders[:10]))
    else:
        print("[OK]   no obvious absolute paths")

    # persona-specific soft checks
    if args.mode == "persona":
        for rel in ["FIDELITY.md"]:
            if not (root / rel).exists():
                warnings.append(f"recommended file missing: {rel}")

    print()
    for w in warnings:
        print(f"[WARN] {w}")
    for f in failures:
        print(f"[FAIL] {f}")
    if failures:
        print(f"\nResult: FAIL ({len(failures)} failure(s), {len(warnings)} warning(s))")
        return 1
    print(f"\nResult: PASS ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
