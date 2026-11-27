#!/usr/bin/env python3
"""Portability / naming / layout checker for an Agent Skill directory.

Implements the mechanical part of references/16-update-and-portability-playbook.md
(groups P and N). Everything else in that playbook still needs human review.

Usage:
  python scripts/check_portability.py <skill-dir>
  python scripts/check_portability.py <skill-dir> --strict
  python scripts/check_portability.py <skill-dir> --json

Exit codes: 0 = pass, 1 = errors found (or warnings with --strict), 2 = usage error.
"""
from __future__ import annotations

import io
import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

TEXT_SUFFIXES = {
    ".md", ".markdown", ".py", ".json", ".yaml", ".yml", ".toml",
    ".sh", ".ps1", ".txt", ".cfg", ".ini",
}

EXCLUDED_DIR_NAMES = {
    "upstream", "vendor", "node_modules", "__pycache__", ".git",
    ".venv", "dist", "build",
}

HISTORY_FILES = {"notice-source.md", "15-merge-record.md", "PATCHES.md", "CHANGELOG.md"}

# Files that inventory upstream repositories: their backtick paths are relative to
# those upstream trees, so they cannot be resolved against this skill.
INVENTORY_FILES = {"09-source-inventory.md"}

EXEMPT_LINK_FILES = HISTORY_FILES | INVENTORY_FILES

# Templates carry placeholder paths for the artifact being authored, not links to this skill.
PLACEHOLDER_DIRS = {"templates"}

# Files that define the rules must be able to quote the forbidden patterns verbatim.
RULE_DEFINING_FILES = {"16-update-and-portability-playbook.md"}

ABS_WIN = re.compile(r"(?<![A-Za-z0-9_])[A-Za-z]:[\\/][A-Za-z0-9_.\-]")
ABS_POSIX = re.compile(r"(?<![\w.`])/(?:home|Users|root|mnt|media|opt|var|srv)/")
ABS_UNC = re.compile(r"\\\\[A-Za-z0-9._-]+\\[A-Za-z0-9._$-]+")

# Paths that describe artifacts a *generated* skill will contain, not files in this skill.
ARTIFACT_PREFIXES = (
    "chapters/",
    "references/research/",
    "references/knowledge/",
    "references/capabilities/",
    "references/personas/",
    "references/shared/",
)

# Inline illustration of a *naming convention* (e.g. scripts/x.py) is not a real file reference.
PLACEHOLDER_MARKERS = {"x.py", "x.js", "x.sh", "x.ps1", "tool.sh", "tool.js", "chNN-slug.md"}

# A line that explicitly labels its path as belonging to a generated artifact is not a link here.
ARTIFACT_LABELS = ("产物内", "非本技能", "generated artifact", "not part of this skill")

MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+?)(?:\s+\"[^\"]*\")?\)")
BACKTICK_PATH = re.compile(
    r"`((?:references|scripts|templates|assets|vendor|chapters)/[^`\s]+?\.(?:md|py|json|ya?ml|sh|ps1|txt|svg|png))`"
)

SECRET_PATTERNS = [
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"), "GitHub token"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API key (sk-)"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key"),
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----"), "private key block"),
    (re.compile(r"(?i)\bclient[_]?secret\b\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{12,}"), "client secret value"),
    (re.compile(r"(?i)\bpassword\b\s*[:=]\s*['\"][^'\"]{6,}['\"]"), "literal password"),
]

BANNED_NAME_TOKENS = {
    "final", "new", "old", "tmp", "temp", "draft", "backup", "copy",
    "未命名", "副本", "备份", "新建",
}

KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SNAKE = re.compile(r"^[a-z0-9]+(?:_[a-z0-9]+)*$")
NN_SLUG = re.compile(r"^\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")

MAX_LINE = 400
MAX_CONSECUTIVE_BLANKS = 2

RELATIVE_REF = re.compile(
    r"(见上文|如上所述|如下所示|前面提到|上面说到|参见上文|as mentioned above|see above)"
)
QUOTED_SPAN = re.compile(
    r"`[^`]*`"
    r"|「[^」]*」"
    r"|『[^』]*』"
    r"|“[^”]*”"
    r"|\"[^\"]*\""
    r"|'[^']*'"
)
URL_TOKEN = re.compile(r"<?https?://[^\s>)\]]+>?")


def _strip_quoted(line: str) -> str:
    """Drop quoted spans so quoting a forbidden phrase as an example is not itself a violation."""
    return QUOTED_SPAN.sub("", line)


def _strip_urls(line: str) -> str:
    """Drop URLs, so a path *after* a URL is still inspected."""
    return URL_TOKEN.sub(" ", line)


@dataclass
class Finding:
    level: str
    check: str
    path: str
    line: int
    message: str


@dataclass
class Report:
    root: Path
    findings: list[Finding] = field(default_factory=list)
    scanned: int = 0

    def add(self, level: str, check: str, path: str, line: int, message: str) -> None:
        self.findings.append(Finding(level, check, path, line, message))

    def count(self, level: str) -> int:
        return sum(1 for f in self.findings if f.level == level)


def rel(root: Path, path: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def is_excluded(root: Path, path: Path) -> bool:
    parts = path.relative_to(root).parts
    return any(part in EXCLUDED_DIR_NAMES for part in parts[:-1])


def read_text(path: Path) -> tuple[str, bool, bool]:
    raw = path.read_bytes()
    had_bom = raw.startswith(b"\xef\xbb\xbf")
    if had_bom:
        raw = raw[3:]
    had_crlf = b"\r\n" in raw
    return raw.decode("utf-8", errors="replace"), had_bom, had_crlf


def iter_files(root: Path, suffixes: set[str]) -> list[Path]:
    out: list[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() not in suffixes:
            continue
        if is_excluded(root, path):
            continue
        out.append(path)
    return out


def is_history(relpath: str) -> bool:
    return Path(relpath).name in HISTORY_FILES


def check_absolute_paths(rep: Report, root: Path, files: list[Path]) -> None:
    patterns = [
        (ABS_WIN, "Windows absolute path"),
        (ABS_POSIX, "POSIX absolute path"),
        (ABS_UNC, "UNC path"),
    ]
    for path in files:
        relpath = rel(root, path)
        if Path(relpath).name in RULE_DEFINING_FILES:
            continue
        text, _, _ = read_text(path)
        history = is_history(relpath)
        for no, line in enumerate(text.splitlines(), 1):
            original = line
            line = _strip_urls(line)
            for pattern, label in patterns:
                if not pattern.search(line):
                    continue
                snippet = original.strip()
                if len(snippet) > 100:
                    snippet = snippet[:97] + "..."
                if history:
                    rep.add("info", "P1", relpath, no, f"{label} in history record: {snippet}")
                else:
                    rep.add("error", "P1", relpath, no, f"{label}: {snippet}")
                break


def candidate_targets(root: Path, base: Path, target: str) -> list[Path]:
    if target.startswith(("http://", "https://", "mailto:", "#", "codex://", "plugin://")):
        return []
    if target.startswith("/"):
        return []
    clean = target.split("#", 1)[0].split("?", 1)[0]
    if not clean or "{" in clean or "<" in clean or "*" in clean:
        return []
    # Authors may write package-relative paths ("references/x.md") from inside references/.
    # Accept either interpretation; report only if neither resolves.
    return [(base / clean).resolve(), (root / clean).resolve()]


def check_links(rep: Report, root: Path, files: list[Path]) -> None:
    resolved_root = root.resolve()
    for path in files:
        if path.suffix.lower() not in {".md", ".markdown"}:
            continue
        relpath = rel(root, path)
        name = Path(relpath).name
        if name in EXEMPT_LINK_FILES or name in RULE_DEFINING_FILES:
            continue
        if Path(relpath).parts[0] in PLACEHOLDER_DIRS:
            continue
        text, _, _ = read_text(path)
        in_fence = False
        for no, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            targets = [m.group(1) for m in MD_LINK.finditer(line)]
            targets += [m.group(1) for m in BACKTICK_PATH.finditer(line)]
            if any(label in line for label in ARTIFACT_LABELS):
                continue
            for target in targets:
                if target.startswith(ARTIFACT_PREFIXES):
                    continue
                if Path(target).name in PLACEHOLDER_MARKERS:
                    continue
                candidates = candidate_targets(resolved_root, path.parent, target)
                if not candidates:
                    continue
                inside = []
                for cand in candidates:
                    try:
                        cand.relative_to(resolved_root)
                        inside.append(cand)
                    except ValueError:
                        continue
                if not inside:
                    rep.add("warning", "P2", relpath, no, f"reference escapes skill root: {target}")
                    continue
                if not any(cand.exists() for cand in inside):
                    rep.add("error", "P2", relpath, no, f"broken reference: {target}")


def check_naming(rep: Report, root: Path) -> None:
    specs = [
        ("references", "nn", "NN-slug.md"),
        ("templates", "kebab", "kebab-case"),
        ("scripts", "lang", "kebab-case or snake_case per language"),
        ("assets", "kebab", "kebab-case"),
    ]
    for dirname, mode, label in specs:
        base = root / dirname
        if not base.is_dir():
            continue
        for path in sorted(base.iterdir()):
            if path.is_dir() or path.name.startswith("."):
                continue
            stem = path.stem
            if mode == "nn":
                ok = NN_SLUG.match(path.name) is not None
            elif mode == "kebab":
                ok = KEBAB.match(stem) is not None
            else:
                ok = KEBAB.match(stem) is not None or SNAKE.match(stem) is not None
            if not ok:
                rep.add("error", "N", rel(root, path), 0, f"expected {label}, got {path.name}")
            if mode == "lang" and SNAKE.match(stem) and path.suffix.lower() != ".py":
                rep.add("warning", "N", rel(root, path), 0, "non-Python script uses snake_case; prefer kebab-case")
            tokens = {t.lower() for t in re.split(r"[^A-Za-z0-9\u4e00-\u9fff]+", path.stem) if t}
            bad = tokens & BANNED_NAME_TOKENS
            if bad:
                rep.add("error", "N", rel(root, path), 0, f"banned name token(s): {', '.join(sorted(bad))}")

    for name in ("SKILL.md", "README.md", "notice-source.md"):
        if not (root / name).exists():
            rep.add("warning", "N", name, 0, "expected top-level file missing")

    scripts_dir = root / "scripts"
    if scripts_dir.is_dir():
        styles = set()
        for path in sorted(scripts_dir.iterdir()):
            if path.is_dir() or path.name.startswith("."):
                continue
            stem = path.stem
            if SNAKE.match(stem):
                styles.add("snake_case")
            elif KEBAB.match(stem):
                styles.add("kebab-case")
        if len(styles) > 1:
            rep.add(
                "warning",
                "N",
                "scripts/",
                0,
                f"mixed naming styles in one directory: {', '.join(sorted(styles))}",
            )


def check_layout(rep: Report, root: Path, files: list[Path]) -> None:
    for path in files:
        if path.suffix.lower() not in {".md", ".markdown"}:
            continue
        relpath = rel(root, path)
        text, had_bom, had_crlf = read_text(path)
        lines = text.splitlines()

        if had_bom:
            rep.add("warning", "P8", relpath, 1, "file starts with UTF-8 BOM")
        if had_crlf:
            rep.add("warning", "P8", relpath, 0, "CRLF line endings in Markdown")

        in_fence = False
        fence_line = 0
        blanks = 0
        prev_level = 0
        h1_count = 0

        for no, line in enumerate(lines, 1):
            stripped = line.strip()

            if stripped.startswith("```") or stripped.startswith("~~~"):
                if in_fence:
                    in_fence = False
                    fence_line = 0
                else:
                    in_fence = True
                    fence_line = no
                continue

            if in_fence:
                continue

            if line != line.rstrip():
                rep.add("warning", "N", relpath, no, "trailing whitespace")

            if not stripped:
                blanks += 1
                if blanks > MAX_CONSECUTIVE_BLANKS:
                    rep.add("warning", "N", relpath, no, f"more than {MAX_CONSECUTIVE_BLANKS} consecutive blank lines")
                continue
            blanks = 0

            if len(line) > MAX_LINE and not stripped.startswith("|"):
                rep.add("warning", "N", relpath, no, f"line longer than {MAX_LINE} chars ({len(line)})")

            m = re.match(r"^(#{1,6})\s+\S", line)
            if m:
                level = len(m.group(1))
                if level == 1:
                    h1_count += 1
                if prev_level and level > prev_level + 1:
                    rep.add("warning", "N", relpath, no, f"heading level jumps from H{prev_level} to H{level}")
                prev_level = level

            if RELATIVE_REF.search(_strip_quoted(line)):
                if Path(relpath).name not in RULE_DEFINING_FILES:
                    rep.add("warning", "N", relpath, no, "relative reference instead of explicit file/section")

        if in_fence:
            rep.add("error", "N", relpath, fence_line, "unclosed code fence")
        if h1_count > 1:
            rep.add("warning", "N", relpath, 0, f"{h1_count} H1 headings (expected 1)")


def check_secrets(rep: Report, root: Path, files: list[Path]) -> None:
    for path in files:
        relpath = rel(root, path)
        text, _, _ = read_text(path)
        for no, line in enumerate(text.splitlines(), 1):
            for pattern, label in SECRET_PATTERNS:
                if pattern.search(line):
                    rep.add("error", "P9", relpath, no, f"possible {label}")
                    break


def check_empty_dirs(rep: Report, root: Path) -> None:
    for path in sorted(root.rglob("*")):
        if not path.is_dir() or is_excluded(root, path):
            continue
        if not any(p.is_file() for p in path.rglob("*")):
            rep.add("warning", "N", rel(root, path), 0, "empty directory carries no content")


def check_licenses(rep: Report, root: Path) -> None:
    for tree in ("upstream", "vendor"):
        base = root / "references" / tree
        if not base.is_dir():
            base = root / tree
        if not base.is_dir():
            continue
        for sub in sorted(p for p in base.iterdir() if p.is_dir()):
            has_license = (
                any(sub.glob("LICENSE*"))
                or any(sub.glob("LICENCE*"))
                or (sub / "COPYING").exists()
            )
            if not has_license:
                rep.add("warning", "P9", rel(root, sub), 0, "no LICENSE file in vendored tree")


def check_frontmatter(rep: Report, root: Path) -> None:
    skill_md = root / "SKILL.md"
    if not skill_md.exists():
        rep.add("error", "P2", "SKILL.md", 0, "SKILL.md not found")
        return
    text, _, _ = read_text(skill_md)
    if not text.startswith("---"):
        rep.add("error", "P2", "SKILL.md", 1, "missing YAML frontmatter")
        return
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    if not m:
        rep.add("error", "P2", "SKILL.md", 1, "frontmatter not terminated")
        return
    block = m.group(1)
    for key in ("name", "description"):
        if not re.search(rf"^{key}\s*:", block, re.MULTILINE):
            rep.add("error", "P2", "SKILL.md", 1, f"frontmatter missing '{key}'")


def check_prerequisites(rep: Report, root: Path) -> None:
    skill_md = root / "SKILL.md"
    if not skill_md.exists():
        return
    text, _, _ = read_text(skill_md)
    head = "\n".join(text.splitlines()[:120])
    has_block = re.search(r"^##\s*前置条件", head, re.MULTILINE) is not None
    if not has_block:
        rep.add("warning", "P3", "SKILL.md", 0, "no '## 前置条件' section near the top")
    if (root / "scripts").is_dir() and "python" not in head.lower():
        rep.add("warning", "P3", "SKILL.md", 0, "ships scripts/ but never mentions Python in the intro")

    readme = root / "README.md"
    if readme.exists():
        rtext, _, _ = read_text(readme)
        if re.search(r"^##+\s*.*(依赖|前置)", rtext, re.MULTILINE) is None:
            rep.add("warning", "P3", "README.md", 0, "no dependency/prerequisite section")
        _compare_prereq_tables(rep, text, rtext)


def _prereq_rows(text: str) -> dict[str, str]:
    """Map dependency name -> 'required' cell, from the first prerequisite table found."""
    rows: dict[str, str] = {}
    in_table = False
    for line in text.splitlines():
        if not in_table:
            if line.startswith("|") and "依赖" in line and "必需" in line:
                in_table = True
            continue
        if not line.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or set(cells[0]) <= set("-: "):
            continue
        rows[cells[0]] = cells[1]
    return rows


def _compare_prereq_tables(rep: Report, skill_text: str, readme_text: str) -> None:
    """SKILL.md and README.md must not disagree about which dependencies exist."""
    skill_rows = _prereq_rows(skill_text)
    readme_rows = _prereq_rows(readme_text)
    if not skill_rows or not readme_rows:
        return
    for name, required in readme_rows.items():
        if name not in skill_rows:
            rep.add("warning", "P3", "README.md", 0, f"dependency '{name}' missing from SKILL.md table")
            continue
        if skill_rows[name] != required:
            rep.add(
                "error",
                "P3",
                "README.md",
                0,
                f"dependency '{name}' disagrees: SKILL.md='{skill_rows[name]}' README='{required}'",
            )
    for name in skill_rows:
        if name not in readme_rows:
            rep.add("warning", "P3", "SKILL.md", 0, f"dependency '{name}' missing from README.md table")


def run(root: Path) -> Report:
    rep = Report(root=root)
    files = iter_files(root, TEXT_SUFFIXES)
    rep.scanned = len(files)
    check_frontmatter(rep, root)
    check_absolute_paths(rep, root, files)
    check_links(rep, root, files)
    check_naming(rep, root)
    check_layout(rep, root, files)
    check_secrets(rep, root, files)
    check_empty_dirs(rep, root)
    check_licenses(rep, root)
    check_prerequisites(rep, root)
    return rep


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(
        description="Check a skill directory for portability, naming and layout issues."
    )
    ap.add_argument("skill_dir")
    ap.add_argument("--strict", action="store_true", help="treat warnings as failures")
    ap.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    ap.add_argument("--max-findings", type=int, default=200, help="cap console output")
    args = ap.parse_args()

    root = Path(args.skill_dir).resolve()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2

    rep = run(root)
    errors = rep.count("error")
    warnings = rep.count("warning")
    infos = rep.count("info")

    if args.json:
        payload = {
            "root": str(root),
            "scanned_files": rep.scanned,
            "errors": errors,
            "warnings": warnings,
            "notes": infos,
            "findings": [f.__dict__ for f in rep.findings],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        order = {"error": 0, "warning": 1, "info": 2}
        shown = sorted(rep.findings, key=lambda f: (order[f.level], f.check, f.path, f.line))
        print(f"Skill root: {root}")
        print(f"Scanned: {rep.scanned} text files (upstream/ and vendor/ bodies excluded)")
        print()
        for f in shown[: args.max_findings]:
            loc = f"{f.path}:{f.line}" if f.line else f.path
            print(f"[{f.level.upper():<7}] {f.check:<3} {loc}  {f.message}")
        if len(shown) > args.max_findings:
            print(f"... {len(shown) - args.max_findings} more findings suppressed (use --max-findings)")
        print()
        print(f"Summary: {errors} error(s), {warnings} warning(s), {infos} note(s)")
        if errors == 0 and warnings == 0:
            print("Static checks passed. Human review of P3-P7 is still required.")

    if errors:
        return 1
    if args.strict and warnings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
