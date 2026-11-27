#!/usr/bin/env python3
"""Generate references/INDEX.generated.md: file counts, sizes, per-area tables.

Read-only apart from the single generated file. No network, no installs.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT / "references"
OUT = REFS / "INDEX.generated.md"

SKIP_DIRS = {"__pycache__", ".git", ".ipynb_checkpoints"}


def human_bytes(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


def collect(path: Path) -> tuple[int, int]:
    files = [
        p
        for p in path.rglob("*")
        if p.is_file() and not (SKIP_DIRS & set(p.parts))
    ]
    return len(files), sum(p.stat().st_size for p in files)


def md_count(path: Path) -> int:
    return sum(
        1
        for p in path.rglob("*.md")
        if p.is_file() and not (SKIP_DIRS & set(p.parts))
    )


def main() -> int:
    if not REFS.is_dir():
        print(json.dumps({"status": "NOT_RUN", "error": "references/ missing"}))
        return 3

    rows = []
    for area in sorted(p for p in REFS.iterdir() if p.is_dir()):
        if area.name == "upstream":
            continue
        n, size = collect(area)
        rows.append((area.name, n, size, md_count(area)))

    up_rows = []
    up_root = REFS / "upstream"
    if up_root.is_dir():
        for repo in sorted(p for p in up_root.iterdir() if p.is_dir()):
            n, size = collect(repo)
            up_rows.append((repo.name, n, size))

    roles = {
        "00-index.md": "总索引（先看这页）",
        "01-selection-matrix.md": "模型选型矩阵与排除理由",
        "02-measured-baseline.md": "性能/显存/一致性/频谱实测",
        "03-troubleshooting.md": "故障树",
        "04-audio-cli.md": "离线音频 CLI 路由",
        "05-mixing-mastering.md": "混音/母带/流派路由",
        "06-plugin-manuals.md": "插件官方手册路由",
        "07-theory-composition.md": "乐理/作曲路由",
        "08-update-protocol.md": "更新机制（上游同步 + 替代搜索）",
        "09-upstream.md": "上游仓库名录",
        "10-separation-routing.md": "分轨路由（任务→模型）",
        "11-dereverb-and-restoration.md": "去混响/去延迟/音质修复",
        "00-environment.md": "本机环境事实与换机器清单",
        "INDEX.generated.md": "本文件（自动生成）",
    }

    lines = [
        "# 生成的索引（请勿手改）",
        "",
        "> 由 `python scripts/build_index.py` 生成；增删文件后重跑。",
        "> 校验一致性：`python scripts/doctor.py`。",
        "",
        "## 1 顶层索引文件",
        "",
        "| 文件 | 作用 | 字节 |",
        "|---|---|---:|",
    ]
    for name, role in roles.items():
        p = REFS / name
        if name == OUT.name:  # 本文件正在生成，按"即将存在"处理
            size = OUT.stat().st_size if OUT.exists() else 0
            mark = ""
        else:
            size = p.stat().st_size if p.exists() else 0
            mark = "" if p.exists() else " （缺失）"
        lines.append(f"| `{name}` | {role}{mark} | {size:,} |")

    lines += [
        "",
        "## 2 知识域",
        "",
        "| 目录 | 文件数 | md 数 | 体积 |",
        "|---|---:|---:|---:|",
    ]
    for name, n, size, mdn in rows:
        lines.append(f"| `{name}/` | {n} | {mdn} | {human_bytes(size)} |")

    lines += [
        "",
        "## 3 上游仓库",
        "",
        "| 仓库 | 文件数 | 体积 |",
        "|---|---:|---:|",
    ]
    for name, n, size in up_rows:
        lines.append(f"| `{name}/` | {n} | {human_bytes(size)} |")

    total_n = sum(r[1] for r in rows) + sum(r[1] for r in up_rows)
    total_size = sum(r[2] for r in rows) + sum(r[2] for r in up_rows)
    lines += [
        "",
        "## 4 合计",
        "",
        f"- 知识域 + 上游：**{total_n:,} 个文件 / {human_bytes(total_size)}**",
        f"- 上游仓库：**{len(up_rows)} 个**",
        "",
    ]

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "status": "MEASURED",
                "output": str(OUT.relative_to(ROOT)).replace("\\", "/"),
                "areas": len(rows),
                "upstream": len(up_rows),
                "files": total_n,
                "bytes": total_size,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
