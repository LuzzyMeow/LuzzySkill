#!/usr/bin/env python3
"""Self-test for check_portability.py.

Builds throwaway skill directories in a temp folder, injects one defect each,
and asserts the checker reports it. Run after changing any rule:

  python scripts/selftest_check_portability.py

Exit code 0 = every case behaved as expected.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CHECKER = Path(__file__).resolve().parent / "check_portability.py"

FRONT = "---\nname: demo-skill\ndescription: demo\n---\n# Demo\n## 前置条件\npython 3.10+\n"

# Fixtures are assembled at runtime on purpose: writing these literals directly
# would make this file fail the very checks it exercises.
FAKE_DRIVE = "D" + ":" + "/some/machine/path"
FAKE_DRIVE_2 = "D" + ":" + "/local/thing"
FAKE_TOKEN = "ghp" + "_" + "a" * 36

PREREQ_HEADER = "| 依赖 | 必需 | 缺失后果 | 安装 |\n|---|---|---|---|\n"
PREREQ_SKILL_TRUE = FRONT + PREREQ_HEADER + "| PyYAML | 是 | 报 ModuleNotFoundError | pip install pyyaml |\n"
PREREQ_README_FALSE = "# Demo\n## 依赖\n" + PREREQ_HEADER + "| PyYAML | 否 | 无 | pip install pyyaml |\n"
PREREQ_README_EXTRA = (
    "# Demo\n## 依赖\n"
    + PREREQ_HEADER
    + "| PyYAML | 是 | 报 ModuleNotFoundError | pip install pyyaml |\n"
    + "| Calibre | 否 | MOBI 不支持 | calibre-ebook.com |\n"
)

CASES: dict[str, dict[str, object]] = {
    "c1_hardcoded_windows_path": {
        "files": {"SKILL.md": FRONT + '```bash\nSKILL="' + FAKE_DRIVE + '"\n```\n'},
        "expect_error": True,
        "expect_text": "P1",
    },
    "c2_broken_relative_link": {
        "files": {
            "SKILL.md": FRONT + "See [missing](references/does-not-exist.md).\n",
            "references/.keep": "",
        },
        "expect_error": True,
        "expect_text": "P2",
    },
    "c3_bad_naming": {
        "files": {
            "SKILL.md": FRONT,
            "references/Notes_Final.md": "# x\n",
            "scripts/CheckThing.py": "print(1)\n",
        },
        "expect_error": True,
        "expect_text": "N",
    },
    "c4_leaked_secret": {
        "files": {"SKILL.md": FRONT + "token: " + FAKE_TOKEN + "\n"},
        "expect_error": True,
        "expect_text": "P9",
    },
    "c5_layout_warnings": {
        "files": {"SKILL.md": FRONT + "### deep\ntext   \n\n\n\n"},
        "expect_error": False,
        "expect_text": "N",
    },
    "c5b_heading_jump": {
        "files": {"SKILL.md": FRONT + "#### jumped\n"},
        "expect_error": False,
        "expect_text": "heading level jumps from H2 to H4",
    },
    "c6_clean": {
        "files": {
            "SKILL.md": FRONT + "See [routing](references/00-routing.md).\n",
            "references/00-routing.md": "# Routing\n",
        },
        "expect_error": False,
        "expect_text": "",
    },
    "c7_path_after_url": {
        "files": {"SKILL.md": FRONT + "Download from https://example.com/pkg then use " + FAKE_DRIVE_2 + "\n"},
        "expect_error": True,
        "expect_text": "P1",
    },
    "c8_prereq_conflict": {
        "files": {
            "SKILL.md": PREREQ_SKILL_TRUE,
            "README.md": PREREQ_README_FALSE,
        },
        "expect_error": True,
        "expect_text": "P3",
    },
    "c9_prereq_missing": {
        "files": {
            "SKILL.md": PREREQ_SKILL_TRUE,
            "README.md": PREREQ_README_EXTRA,
        },
        "expect_error": False,
        "expect_text": "missing from SKILL.md table",
    },
}


def build(root: Path, files: dict[str, str]) -> None:
    for rel, content in files.items():
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if not CHECKER.exists():
        print(f"checker not found: {CHECKER}", file=sys.stderr)
        return 2

    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    failures = 0
    print(f"{'case':<32}{'expect':<9}{'got':<9}verdict")
    print("-" * 62)

    with tempfile.TemporaryDirectory(prefix="portability-selftest-") as tmp:
        for name, spec in CASES.items():
            root = Path(tmp) / name
            root.mkdir(parents=True, exist_ok=True)
            build(root, spec["files"])  # type: ignore[arg-type]

            proc = subprocess.run(
                [sys.executable, str(CHECKER), str(root)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=env,
            )
            has_error = proc.returncode != 0
            expect_error = bool(spec["expect_error"])
            expect_text = str(spec["expect_text"])
            text_ok = expect_text in proc.stdout if expect_text else True
            ok = has_error == expect_error and text_ok
            if not ok:
                failures += 1
                print(f"{name:<32}{str(expect_error):<9}{str(has_error):<9}MISMATCH")
                print(proc.stdout)
                print(proc.stderr, file=sys.stderr)
            else:
                print(f"{name:<32}{str(expect_error):<9}{str(has_error):<9}OK")

    print("-" * 62)
    print(f"mismatches: {failures} / {len(CASES)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
