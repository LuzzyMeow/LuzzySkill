#!/usr/bin/env python3
"""Locate a *usable* ffmpeg for audio work.

Why this exists: some bundled ffmpeg builds on this machine are compiled with
`--disable-everything` (e.g. the one shipped inside Trae CN). They report a
version string but cannot demux wav/mp3 at all, so `LUZZY_FFMPEG` pointing at
them makes every decode fail with "Invalid data found when processing input".

Order:
  1. LUZZY_FFMPEG (only if it can actually demux audio)
  2. bin/ffmpeg.exe       (bundled with this skill)
  3. config/ffmpeg_path.txt
  4. PATH
  5. imageio_ffmpeg
If none can demux audio, the first existing candidate is returned anyway and
`last_reason` explains why.
"""
from __future__ import annotations

import os
import shutil
import subprocess
from functools import lru_cache
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
# 门槛取「必须能读 wav」：本技能所有中间产物都是 WAV，缺 wav 的构建一律不可用。
# 典型反例：Trae CN 自带的 --disable-everything 构建，只有 mov/matroska 容器，无 wav/mp3。
REQUIRED_DEMUXERS = {"wav"}

last_reason: str = ""


def _candidates() -> list[tuple[Path, str]]:
    out: list[tuple[Path, str]] = []
    env = os.environ.get("LUZZY_FFMPEG")
    if env:
        p = Path(env).expanduser()
        if p.is_file():
            out.append((p, "env LUZZY_FFMPEG"))
    bundled = SKILL_ROOT / "bin" / "ffmpeg.exe"
    if bundled.is_file():
        out.append((bundled, "bin/ffmpeg.exe (bundled)"))
    cfg = SKILL_ROOT / "config" / "ffmpeg_path.txt"
    if cfg.is_file():
        raw = cfg.read_text(encoding="utf-8").strip().strip('"')
        if raw:
            p = Path(raw).expanduser()
            if not p.is_absolute():
                p = SKILL_ROOT / p
            if p.is_file():
                out.append((p, "config/ffmpeg_path.txt"))
    on_path = shutil.which("ffmpeg")
    if on_path:
        out.append((Path(on_path), "PATH"))
    try:
        import imageio_ffmpeg

        exe = imageio_ffmpeg.get_ffmpeg_exe()
        if exe and Path(exe).is_file():
            out.append((Path(exe), "imageio_ffmpeg"))
    except Exception:
        pass
    return out


def can_demux_audio(exe: Path, timeout: float = 10.0) -> bool:
    """A build reporting 'ffmpeg version ...' but listing no audio demuxer is unusable.

    按行解析 `-demuxers` 输出的首列格式名，避免把 "mov,mp4,m4a" 误当成 "mp4" 命中。
    """
    try:
        r = subprocess.run(
            [str(exe), "-hide_banner", "-demuxers"],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    text = (r.stdout or "") + (r.stderr or "")
    for line in text.splitlines():
        parts = line.split()
        # 形如: " D  wav" / "D  mov,mp4,m4a,3gp,3g2,mj2"
        if len(parts) < 2 or not parts[0].startswith("D"):
            continue
        names = {n.strip() for n in parts[1].split(",")}
        if REQUIRED_DEMUXERS <= names:
            return True
    return False


@lru_cache(maxsize=1)
def find_ffmpeg() -> str:
    global last_reason
    cands = _candidates()
    if not cands:
        raise SystemExit(
            "找不到 ffmpeg。按顺序查过：LUZZY_FFMPEG、bin/ffmpeg.exe、"
            "config/ffmpeg_path.txt、PATH、imageio_ffmpeg。"
        )
    rejected: list[str] = []
    for exe, src in cands:
        if can_demux_audio(exe):
            if rejected:
                last_reason = "skipped (no audio demuxer): " + "; ".join(rejected)
            return str(exe)
        rejected.append(f"{src}={exe}")
    first, src = cands[0]
    last_reason = "no candidate can demux audio: " + "; ".join(rejected)
    return str(first)


def describe() -> dict:
    exe = find_ffmpeg()
    return {
        "ffmpeg": exe,
        "usable": can_demux_audio(Path(exe)),
        "reason": last_reason or "ok",
    }


if __name__ == "__main__":
    import json

    print(json.dumps(describe(), ensure_ascii=False, indent=2))
