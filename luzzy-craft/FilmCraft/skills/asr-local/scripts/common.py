"""Shared helpers for the FilmCraft local-media skills.

All paths are resolved at runtime. Never hardcode a drive letter in this file.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

# Windows consoles default to GBK; keep every script's stdout/stderr UTF-8 so
# Chinese transcripts and speaker labels survive pipes and log files.
for _stream in (sys.stdout, sys.stderr):
    try:
        if _stream is not None and _stream.encoding and _stream.encoding.lower() not in ("utf-8", "utf8"):
            _stream.reconfigure(encoding="utf-8")
    except Exception:
        pass

TICKS_PER_SECOND = 254_016_000_000


def find_filmcraft() -> Path:
    """Locate filmcraft-cli.exe: env FILMCRAFT_CLI, then FilmCraft root, then parents."""
    import os

    env = os.environ.get("FILMCRAFT_CLI")
    if env and Path(env).is_file():
        return Path(env)
    here = Path(__file__).resolve()
    for parent in here.parents:
        for name in ("filmcraft-cli.exe", "filmcraft-cli"):
            p = parent / name
            if p.is_file():
                return p
    found = shutil.which("filmcraft-cli")
    if found:
        return Path(found)
    raise SystemExit("filmcraft-cli not found. Set FILMCRAFT_CLI=/path/to/filmcraft-cli.exe")


def ticks(seconds: float) -> int:
    """Seconds -> FilmCraft ticks (254,016,000,000 per second)."""
    return int(round(float(seconds) * TICKS_PER_SECOND))


def find_sibling_skill(*keywords: str) -> Path | None:
    """Locate another skill directory by name keyword, without hardcoding paths.

    Searches LUZZY_SKILLS_DIR (if set), then each ancestor of this skill's
    skills/ directory. A match is a directory containing SKILL.md whose name
    contains every keyword (case-insensitive).
    """
    import os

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
    seen: set[Path] = set()
    for root in roots:
        if not root.is_dir() or root in seen:
            continue
        seen.add(root)
        try:
            candidates = sorted(root.iterdir())
        except OSError:
            continue
        for child in candidates:
            if not child.is_dir() or not (child / "SKILL.md").is_file():
                continue
            name = child.name.lower()
            if all(k.lower() in name for k in keywords):
                return child
    return None


def skill_root() -> Path:
    return Path(__file__).resolve().parents[1]


def skills_root() -> Path:
    """.../FilmCraft/skills"""
    return skill_root().parents[1]


def find_ffmpeg() -> str:
    """Find an ffmpeg executable: env FFMPEG > PATH > imageio-ffmpeg bundle."""
    env = os.environ.get("FFMPEG")
    if env and Path(env).is_file():
        return env
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg  # type: ignore

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        pass
    # Common local layout: a sibling audio skill may bundle ffmpeg.
    for parent in [skills_root(), *skills_root().parents]:
        for candidate in parent.glob("*/**/ffmpeg*/bin/ffmpeg*.exe"):
            if candidate.is_file():
                return str(candidate)
    raise SystemExit(
        "ffmpeg not found. Set FFMPEG=/path/to/ffmpeg.exe or install imageio-ffmpeg."
    )


def run(cmd: list[str], *, check: bool = True, capture: bool = True) -> subprocess.CompletedProcess:
    proc = subprocess.run(
        cmd,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if check and proc.returncode != 0:
        tail = (proc.stderr or proc.stdout or "")[-4000:]
        raise RuntimeError(f"command failed ({proc.returncode}): {' '.join(map(str, cmd))}\n{tail}")
    return proc


def write_json(path: str | Path, data) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, p)


def read_json(path: str | Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def probe_media(path: str | Path) -> dict:
    """Probe a media file with PyAV (bundled with faster-whisper)."""
    import av  # type: ignore

    p = Path(path)
    with av.open(str(p)) as container:
        duration = None
        if container.duration is not None:
            duration = float(container.duration / av.time_base)
        video = next((s for s in container.streams if s.type == "video"), None)
        audio = next((s for s in container.streams if s.type == "audio"), None)
        info: dict = {
            "path": str(p.resolve()),
            "name": p.name,
            "size_bytes": p.stat().st_size,
            "container": container.format.name if container.format else None,
            "duration_s": round(duration, 3) if duration else None,
        }
        if video is not None:
            ctx = video.codec_context
            rate = video.average_rate or video.guessed_rate
            def _s(name):
                value = getattr(ctx, name, None)
                return str(value) if value is not None else None

            info["video"] = {
                "codec": ctx.name,
                "profile": _s("profile"),
                "width": ctx.width,
                "height": ctx.height,
                "fps": [rate.numerator, rate.denominator] if rate else None,
                "fps_float": round(float(rate), 6) if rate else None,
                "bitrate_bps": int(video.bit_rate) if video.bit_rate else None,
                "pix_fmt": _s("pix_fmt"),
                "color_primaries": _s("color_primaries"),
                "color_transfer": _s("color_transfer"),
                "color_space": _s("colorspace"),
            }
        if audio is not None:
            ctx = audio.codec_context
            info["audio"] = {
                "codec": ctx.name,
                "sample_rate": ctx.sample_rate,
                "channels": ctx.channels,
                "bitrate_bps": int(audio.bit_rate) if audio.bit_rate else None,
            }
        return info


def fmt_srt_time(seconds: float) -> str:
    if seconds < 0:
        seconds = 0.0
    ms = int(round(seconds * 1000))
    h, rem = divmod(ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def wrap_cjk(text: str, limit: int = 20) -> list[str]:
    """Wrap a caption line, preferring CJK character counts and latin words."""
    text = text.strip()
    if not text:
        return []
    # If mostly CJK, count characters; otherwise count words.
    cjk = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")
    if cjk >= max(1, len(text) // 3):
        return [text[i : i + limit] for i in range(0, len(text), limit)]
    words = text.split()
    lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + 1 > limit * 2:
            if cur:
                lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def srt_from_cues(cues: list[dict], path: str | Path, line_limit: int = 20) -> None:
    """cues: [{start,end,text}] in seconds."""
    out = []
    for i, cue in enumerate(cues, 1):
        lines = wrap_cjk(cue["text"], line_limit)
        if not lines:
            continue
        out.append(str(i))
        out.append(f"{fmt_srt_time(cue['start'])} --> {fmt_srt_time(cue['end'])}")
        out.extend(lines)
        out.append("")
    Path(path).write_text("\n".join(out), encoding="utf-8")


def ensure_wav16k(src: str | Path, dst: str | Path, *, mode: str = "mix", start: float | None = None, duration: float | None = None) -> Path:
    """Extract 16 kHz mono PCM WAV using ffmpeg. mode=mid takes (L+R)/2 for stereo."""
    src, dst = Path(src), Path(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    channels = None
    try:
        info = probe_media(src)
        channels = (info.get("audio") or {}).get("channels")
    except Exception:
        pass
    cmd = [find_ffmpeg(), "-y", "-hide_banner", "-loglevel", "error"]
    if start is not None:
        cmd += ["-ss", str(start)]
    if duration is not None:
        cmd += ["-t", str(duration)]
    cmd += ["-i", str(src), "-vn", "-sn", "-dn", "-map", "0:a:0"]
    if mode == "mid" and (channels or 2) >= 2:
        cmd += ["-af", "pan=mono|c0=0.5*c0+0.5*c1"]
    elif mode in ("left", "right") and (channels or 2) >= 2:
        cmd += ["-af", f"pan=mono|c0=c{0 if mode == 'left' else 1}"]
    else:
        cmd += ["-ac", "1"]
    cmd += ["-ar", "16000", "-c:a", "pcm_s16le", str(dst)]
    run(cmd)
    return dst


def parse_time(value: str) -> float:
    """Accept 12.5, 00:01:02.5, or HH:MM:SS."""
    if ":" not in value:
        return float(value)
    parts = [float(x) for x in value.split(":")]
    total = 0.0
    for p in parts:
        total = total * 60 + p
    return total
