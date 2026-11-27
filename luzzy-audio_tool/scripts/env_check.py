#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""env_check.py — 跑模型前的环境自检。只读，不改任何东西。

检查项：python / torch / torchaudio(可用但不依赖其 IO) / GPU / ffmpeg / 权重 / 写权限。
任何一项失败都以非零码退出，并把原因与解法写在对应行里（给 agent 看，不用猜）。
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

SKILL_ROOT = Path(__file__).resolve().parent.parent
VENDOR = SKILL_ROOT / "vendor" / "smule-renaissance"
WEIGHTS = VENDOR / "weights" / "smule-renaissance-small.pt"
EXPECT_BYTES = 42064415
rows = []
ok = True


def add(name, passed, detail):
    global ok
    ok = ok and passed
    rows.append((name, "PASS" if passed else "FAIL", detail))


add("python", sys.version_info >= (3, 10), sys.version.split()[0])

try:
    import torch

    add("torch", True, f"{torch.__version__}")
    cuda = bool(torch.cuda.is_available())
    if cuda:
        name = torch.cuda.get_device_name(0)
        free, total = torch.cuda.mem_get_info(0)
        add("gpu", True, f"{name} | {total / 1024 ** 3:.1f} GiB 总 / {free / 1024 ** 3:.1f} GiB 空闲")
    else:
        add("gpu", False, "torch.cuda 不可用 -> 会退回 CPU（约 3x 实时，长文件很慢）")
except Exception as exc:
    add("torch", False, f"{type(exc).__name__}: {exc}")

try:
    import torchaudio

    add("torchaudio", True, f"{torchaudio.__version__}（只用到 DSP 函数，不用其文件 IO）")
except Exception as exc:
    add("torchaudio", False, f"{type(exc).__name__}: {exc}")

try:
    import scipy

    add("scipy", True, scipy.__version__)
except Exception as exc:
    add("scipy", False, f"{type(exc).__name__}: {exc}")

# ffmpeg：与 restore_vocal.find_ffmpeg 同序，但会跳过「有版本号却解不了 wav」的裁剪构建
cand, src = None, None
try:
    sys.path.insert(0, str(SKILL_ROOT / "scripts"))
    import ffmpeg_locator

    cand = ffmpeg_locator.find_ffmpeg()
    src = "locator"
    if ffmpeg_locator.last_reason:
        src = "locator; " + ffmpeg_locator.last_reason
except Exception:
    cand = None
if not cand:
    bundled = SKILL_ROOT / "bin" / "ffmpeg.exe"
    if bundled.exists():
        cand, src = str(bundled), "bin/ffmpeg.exe (技能自带)"
if cand:
    try:
        ver = subprocess.run([cand, "-version"], capture_output=True, text=True).stdout.splitlines()[0]
    except Exception:
        ver = "版本未知"
    usable = True
    try:
        from ffmpeg_locator import can_demux_audio

        usable = can_demux_audio(Path(cand))
    except Exception:
        pass
    note = "" if usable else "（无 wav demuxer，不能用于音频）"
    add("ffmpeg", usable, f"{ver} | {src}{note}")
else:
    add("ffmpeg", False, "未找到（装 ffmpeg 到 PATH，或写 config/ffmpeg_path.txt）")

if WEIGHTS.exists():
    size = WEIGHTS.stat().st_size
    add("weights", size == EXPECT_BYTES, f"{size} B（期望 {EXPECT_BYTES}）{WEIGHTS.name}")
else:
    add("weights", False, f"缺失: {WEIGHTS}")

for f in ("model.py", "spectral_ops.py", "main.py", "LICENSE"):
    p = VENDOR / f
    add(f"vendor/{f}", p.exists(), f"{p.stat().st_size} B" if p.exists() else "缺失")

try:
    probe = SKILL_ROOT / ".env_check.tmp"
    probe.write_bytes(b"ok")
    probe.unlink()
    add("write", True, str(SKILL_ROOT))
except Exception as exc:
    add("write", False, f"{type(exc).__name__}: {exc}")

width = max(len(r[0]) for r in rows) + 1
for name, status, detail in rows:
    print(f"{name.ljust(width)} {status}  {detail}")
print()
print("SELF CHECK:", "OK" if ok else "FAILED")
sys.exit(0 if ok else 1)
