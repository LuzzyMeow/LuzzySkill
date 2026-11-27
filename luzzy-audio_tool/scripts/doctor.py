#!/usr/bin/env python3
"""Structural self-check for luzzy-audio-tool (read-only).

Checks: required files, index coverage, broken relative links in authored docs,
stray AGENTS.md scopes, machine-absolute paths in authored docs.
Exit 0 = OK, 1 = hard problem, 3 = cannot run.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT / "references"

try:  # Windows 控制台默认 GBK，中文诊断会炸
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # pragma: no cover
    pass

REQUIRED = [
    "SKILL.md",
    "README.md",
    "notice-source.md",
    "restore.bat",
    "config/python_path.txt",
    "scripts/restore_vocal.py",
    "scripts/env_check.py",
    "scripts/compare_spectra.py",
    "scripts/build_index.py",
    "scripts/sep/separate.py",
    "scripts/sep/models.json",
    "scripts/audio/audio_cli.py",
    "scripts/audio/README.md",
    "references/10-separation-routing.md",
    "vendor/smule-renaissance/model.py",
    "vendor/smule-renaissance/LICENSE",
    "vendor/smule-renaissance/weights/smule-renaissance-small.pt",
    "references/00-index.md",
    "references/01-selection-matrix.md",
    "references/02-measured-baseline.md",
    "references/03-troubleshooting.md",
    "references/04-audio-cli.md",
    "references/05-mixing-mastering.md",
    "references/06-plugin-manuals.md",
    "references/07-theory-composition.md",
    "references/08-update-protocol.md",
    "references/09-upstream.md",
    "vendor/pysep/demucs/pretrained.py",
    "vendor/msst/inference.py",
    "references/00-environment.md",
    "references/mixing/00-index.md",
    "references/mixing/00-principles.md",
    "references/theory/00-index.md",
    "references/theory/00-principles.md",
    "references/theory/vocal-harmony.md",
    "references/plugin-docs/waves/catalog.md",
    "references/plugin-docs/fabfilter/catalog.md",
    "references/plugin-docs/izotope/catalog.md",
]

UPSTREAM = [
    "claude-music-skills",
    "claude-toolkit",
    "genre-skills",
    "motion-design",
    "music-generator",
    "music-mentor",
    "music-theory-skill",
    "music21",
    "openmusictheory",
    "reaper-daw-agent",
]

# DAW/MCP 控制面：按要求不得存在于本技能
FORBIDDEN_DIRS = ["mcp", "references/daw-mcp", "references/upstream/studio-one-mcp",
                  "references/upstream/fender-studio-mcp", "references/upstream/studio-pro-api"]

POINTERS = {
    "references/mixing/motion-design-mixing.md":
        "references/upstream/motion-design/references/mixing-and-mastering.md",
    "references/mixing/music-generator-agents.md":
        "references/upstream/music-generator/AGENTS.upstream.md",
    "references/mixing/claude-music-mix-master.md":
        "references/upstream/claude-music-skills/skills/music-mix-master/SKILL.md",
    "references/mixing/cubase-13-mixing.md":
        "references/upstream/claude-toolkit/skills/cubase-13/references/mixing-and-mastering.md",
}

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
WIN_ABS = re.compile(r"(?<![A-Za-z])[A-Za-z]:\\")
FENCE_RE = re.compile(r"^```.*?^```", re.DOTALL | re.MULTILINE)
# 这些文件的本职就是记录本机事实，允许出现真实路径
MACHINE_PATH_OK = {"references/00-environment.md", "README.md"}
SKIP_LINK_PARTS = {"plugin-docs", "upstream", "vendor"}


def authored_docs() -> list[Path]:
    """Docs we wrote/maintain (upstream + vendor excluded)."""
    out = []
    for p in REFS.rglob("*.md"):
        rel = p.relative_to(ROOT).as_posix()
        if any(part in rel for part in SKIP_LINK_PARTS):
            continue
        out.append(p)
    out.append(ROOT / "SKILL.md")
    out.append(ROOT / "README.md")
    return out


def check_required() -> list[str]:
    return [f"missing: {r}" for r in REQUIRED if not (ROOT / r).exists()]


def check_upstream() -> tuple[list[str], list[str]]:
    hard, warn = [], []
    base = REFS / "upstream"
    if not base.is_dir():
        return ["missing: references/upstream/"], warn
    present = {p.name for p in base.iterdir() if p.is_dir()}
    for name in UPSTREAM:
        if name not in present:
            hard.append(f"missing upstream: {name}")
    for name in sorted(present - set(UPSTREAM)):
        warn.append(f"unexpected upstream dir: {name}")
    return hard, warn


def check_forbidden() -> list[str]:
    found = []
    for d in FORBIDDEN_DIRS:
        if (ROOT / d).exists():
            found.append(f"forbidden (DAW/MCP) path present: {d}")
    return found


def check_pointers() -> list[str]:
    problems = []
    for ptr, canonical in POINTERS.items():
        p, c = ROOT / ptr, ROOT / canonical
        if not p.exists():
            problems.append(f"pointer missing: {ptr}")
            continue
        if not c.exists():
            problems.append(f"pointer target missing: {canonical}")
            continue
        if p.read_bytes() == c.read_bytes():
            problems.append(f"pointer not deduplicated (identical bytes): {ptr}")
        if "已去重" not in p.read_text(encoding="utf-8", errors="replace")[:400]:
            problems.append(f"pointer lacks dedup marker: {ptr}")
    return problems


def check_agents_scope() -> list[str]:
    hits = [
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("AGENTS.md")
        if ".git" not in p.parts
    ]
    return [f"AGENTS.md would inject instructions: {h}" for h in hits]


def check_links() -> tuple[list[str], list[str]]:
    hard, warn = [], []
    for doc in authored_docs():
        if not doc.exists():
            continue
        text = doc.read_text(encoding="utf-8", errors="replace")
        for raw in LINK_RE.findall(text):
            target = raw.strip().split()[0] if raw.strip() else ""
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            if WIN_ABS.match(target):
                hard.append(f"absolute path link in {doc.name}: {target}")
                continue
            path_part = unquote(urlsplit(target).path)
            if not path_part:
                continue
            resolved = (doc.parent / path_part).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                hard.append(f"link escapes skill root in {doc.name}: {target}")
                continue
            if not resolved.exists():
                warn.append(f"broken link in {doc.relative_to(ROOT).as_posix()}: {target}")
    return hard, warn


def check_machine_paths() -> list[str]:
    """Flag machine-absolute Windows paths in prose (code examples excluded)."""
    bad = []
    for doc in authored_docs():
        if not doc.exists():
            continue
        rel = doc.relative_to(ROOT).as_posix()
        if rel in MACHINE_PATH_OK:
            continue
        text = doc.read_text(encoding="utf-8", errors="replace")
        prose = FENCE_RE.sub("", text)  # 代码块里的命令示例不算
        for m in WIN_ABS.finditer(prose):
            snippet = prose[max(0, m.start() - 40):m.start() + 50].replace("\n", " ")
            bad.append(f"{rel}: {snippet}")
    return bad


def check_index_stale() -> list[str]:
    idx = REFS / "INDEX.generated.md"
    if not idx.exists():
        return ["INDEX.generated.md missing (run scripts/build_index.py)"]
    return []


def main() -> int:
    if not ROOT.is_dir():
        print(json.dumps({"status": "NOT_RUN", "error": "skill root missing"}))
        return 3

    hard: list[str] = []
    warn: list[str] = []

    hard += check_required()
    h, w = check_upstream()
    hard += h
    warn += w
    hard += check_forbidden()
    hard += check_pointers()
    hard += check_agents_scope()
    h, w = check_links()
    hard += h
    warn += w
    hard += check_machine_paths()
    hard += check_index_stale()

    status = "MEASURED" if not hard else "NOT_RUN"
    print(
        json.dumps(
            {
                "status": status,
                "checked": len(REQUIRED),
                "upstream": len(UPSTREAM),
                "hard": hard,
                "warn_count": len(warn),
                "warn_sample": warn[:10],
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0 if not hard else 1


if __name__ == "__main__":
    sys.exit(main())
