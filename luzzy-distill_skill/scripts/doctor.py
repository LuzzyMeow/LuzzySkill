#!/usr/bin/env python3
"""Environment doctor for luzzy-distill_skill.

Checks the integration layer plus every archived upstream that this skill routes to.
Run from anywhere: paths are resolved relative to the skill root.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent

REQUIRED = [
    "SKILL.md",
    "README.md",
    "notice-source.md",
    "references/14-index-and-map.md",
    # integration playbooks
    "references/00-routing-matrix.md",
    "references/01-unified-pipeline.md",
    "references/02-book-playbook.md",
    "references/03-nuwa-playbook.md",
    "references/04-cangjie-playbook.md",
    "references/05-hybrid-playbook.md",
    "references/06-quality-gates.md",
    "references/07-templates.md",
    "references/08-legal-ethics.md",
    "references/09-source-inventory.md",
    "references/10-troubleshooting.md",
    "references/11-skill-creation-playbook.md",
    "references/12-skill-extraction-playbook.md",
    "references/13-skill-merge-playbook.md",
    "references/16-update-and-portability-playbook.md",
    # stage-10 handoff support
    "scripts/check_portability.py",
    "scripts/selftest_check_portability.py",
    "templates/upstream-update-report.md",
    "templates/portability-report.md",
    # runnable vendor code
    "vendor/book-to-skill/scripts/extract.py",
    "vendor/book-to-skill/book_to_skill/cli.py",
    "vendor/nuwa-skill/scripts/quality_check.py",
    "vendor/cangjie-skill/scripts/cangjie.py",
    "vendor/cangjie-skill/schemas/capability-bundle.schema.json",
    "vendor/cangjie-skill/DEDUP.md",
    # archived upstream entry points
    "references/upstream/book-to-skill/SKILL.md",
    "references/upstream/nuwa-skill/SKILL.md",
    "references/upstream/cangjie-skill/SKILL.md",
    "references/upstream/skill-creator/SKILL.md",
    "references/upstream/skill-creator/scripts/run_eval.py",
    "references/upstream/skill-creator/scripts/quick_validate.py",
    "references/upstream/skill-creator/scripts/package_skill.py",
    "references/upstream/superpowers/skills/writing-skills/SKILL.md",
    "references/upstream/superpowers/skills/writing-skills/references/anthropic-best-practices.md",
    "references/upstream/superpowers/skills/test-driven-development/SKILL.md",
    "references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/SKILL.md",
    "references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/references/safety.md",
    "references/upstream/hermes-field-kit/skills/hermes-skill-consolidate/scripts/snapshot_skills.py",
    "references/upstream/hermes-field-kit/skills/hermes-skill-audit/SKILL.md",
    # licenses that must survive redistribution
    "references/upstream/nuwa-skill/LICENSE",
    "references/upstream/cangjie-skill/LICENSE",
    "references/upstream/superpowers/LICENSE",
    "references/upstream/hermes-field-kit/LICENSE",
    "references/upstream/skill-creator/LICENSE.txt",
]

OPTIONAL_PY = {
    "yaml": "PyYAML (required by cangjie and some validators)",
    "pypdf": "PDF fallback extraction",
    "ebooklib": "EPUB extraction",
    "docx": "DOCX extraction (python-docx)",
    "bs4": "HTML fallback extraction",
    "trafilatura": "HTML main-content extraction (optional, heavy)",
}


def ok(msg: str) -> None:
    print(f"[OK]   {msg}")


def warn(msg: str) -> None:
    print(f"[WARN] {msg}")


def fail(msg: str) -> None:
    print(f"[FAIL] {msg}")


def main() -> int:
    failures = 0
    print(f"Skill root: {SKILL_ROOT}")
    print(f"Python: {sys.version.split()[0]}")
    if sys.version_info < (3, 10):
        fail("Python 3.10+ is required.")
        failures += 1
    else:
        ok("Python version is compatible.")

    for rel in REQUIRED:
        p = SKILL_ROOT / rel
        if p.exists():
            ok(f"found {rel}")
        else:
            fail(f"missing {rel}")
            failures += 1

    for mod, desc in OPTIONAL_PY.items():
        if importlib.util.find_spec(mod) is None:
            warn(f"optional module '{mod}' not installed - {desc}")
        else:
            ok(f"optional module '{mod}' available")

    # import the book extractor package without running it
    sys.path.insert(0, str(SKILL_ROOT / "vendor" / "book-to-skill"))
    try:
        import book_to_skill  # noqa: F401
        ok("book_to_skill package imports")
    except Exception as exc:  # pragma: no cover
        fail(f"book_to_skill import failed: {exc}")
        failures += 1

    print()
    if failures:
        print(f"Doctor finished with {failures} failure(s).")
        return 1
    print("Doctor finished: core checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
