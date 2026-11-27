#!/usr/bin/env python3
"""Task-routed stem separation. One entry point, the model is chosen for you.

    python scripts/sep/separate.py --task vocals       --input song.wav
    python scripts/sep/separate.py --task four_stems   --input song.wav --quality
    python scripts/sep/separate.py --task backing_vocals --input song.wav
    python scripts/sep/separate.py --list-tasks

Design notes:
  * Two engines. `roformer` (audio-separator) is the quality path and needs the
    ROCm torch from ComfyUI's venv. `demucs` is the speed path and uses the
    demucs source vendored under vendor/pysep.
  * This script must be launched with an interpreter that can import torch.
    `--engine auto` picks the best *available* option and says why.
  * Every run prints one JSON line to stdout so the caller can parse results.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent.parent
TABLE = Path(__file__).resolve().parent / "models.json"
VENDOR_SEP = SKILL / "vendor" / "pysep"
AUDIO_SEP_SP = Path(r"D:\.Luzzy\Tool\venvs\audio-sep\Lib\site-packages")
FFMPEG_BIN = SKILL / "bin"


def emit(payload: dict) -> None:
    print(json.dumps(payload, ensure_ascii=False))


def load_table() -> dict:
    return json.loads(TABLE.read_text(encoding="utf-8"))


def ensure_ffmpeg_on_path() -> None:
    """audio-separator/demucs shell out to ffmpeg; the PATH one may be truncated."""
    exe = FFMPEG_BIN / "ffmpeg.exe"
    if exe.exists():
        os.environ["PATH"] = f"{FFMPEG_BIN}{os.pathsep}" + os.environ.get("PATH", "")


def torch_state() -> dict:
    try:
        import torch

        return {
            "available": True,
            "version": torch.__version__,
            "cuda": bool(torch.cuda.is_available()),
            "device": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu",
        }
    except Exception as exc:
        return {"available": False, "error": f"{type(exc).__name__}: {exc}"}


def run_demucs(model: str, src: Path, out: Path, device: str) -> dict:
    sys.path.append(str(VENDOR_SEP))
    import numpy as np
    import scipy.io.wavfile as wavfile
    import torch

    from demucs.apply import apply_model
    from demucs.audio import convert_audio
    from demucs.pretrained import get_model

    sample_rate, arr = wavfile.read(str(src))
    if arr.dtype.kind == "i":
        arr = arr.astype("float32") / np.iinfo(arr.dtype).max
    else:
        arr = arr.astype("float32")
    if arr.ndim == 1:
        arr = arr[:, None]

    net = get_model(model).eval()
    use = device if (device == "cpu" or torch.cuda.is_available()) else "cpu"
    x = convert_audio(
        torch.from_numpy(arr.T.copy()), sample_rate, net.samplerate, net.audio_channels
    ).to(use)
    ref = x.mean(0)
    x = (x - ref.mean()) / ref.std()

    if use != "cpu":
        torch.cuda.reset_peak_memory_stats()
    t0 = time.perf_counter()
    with torch.no_grad():
        sources = apply_model(net, x[None], device=use, shifts=1, split=True,
                              overlap=0.25, progress=False)[0]
    elapsed = time.perf_counter() - t0
    peak = (
        round(torch.cuda.max_memory_allocated() / 1024**2)
        if use != "cpu" else None
    )

    out.mkdir(parents=True, exist_ok=True)
    written = []
    for name, src_t in zip(net.sources, sources):
        dest = out / f"{name}.wav"
        y = src_t.cpu().numpy().T
        wavfile.write(str(dest), net.samplerate, np.clip(y, -1, 1).astype("float32"))
        written.append({"stem": name, "path": str(dest), "bytes": dest.stat().st_size})

    dur = len(arr) / sample_rate
    return {
        "engine": "demucs",
        "model": model,
        "device": use,
        "duration_s": round(dur, 2),
        "elapsed_s": round(elapsed, 2),
        "realtime_x": round(dur / elapsed, 2) if elapsed else None,
        "peak_vram_mb": peak,
        "stems": written,
    }


def run_roformer(model: str, src: Path, out: Path) -> dict:
    # 必须 append：venv 里那份 cpu torch 不能覆盖宿主 ROCm torch
    if str(AUDIO_SEP_SP) not in sys.path:
        sys.path.append(str(AUDIO_SEP_SP))
    import torch

    from audio_separator.separator import Separator

    out.mkdir(parents=True, exist_ok=True)

    # 权重按引擎分子目录存放；audio-separator 只认单个目录，所以先找 roformer/
    model_root = Path(os.environ.get("LUZZY_SEP_MODELS", SKILL / "models"))
    for cand in (model_root / "roformer", model_root):
        if (cand / model).exists():
            model_root = cand
            break

    sep = Separator(
        output_dir=str(out),
        output_format="wav",
        model_file_dir=str(model_root),
        use_soundfile=True,
    )
    sep.load_model(model_filename=model)

    if torch.cuda.is_available():
        torch.cuda.reset_peak_memory_stats()
    t0 = time.perf_counter()
    files = sep.separate(str(src))
    elapsed = time.perf_counter() - t0
    peak = (
        round(torch.cuda.max_memory_allocated() / 1024**2)
        if torch.cuda.is_available() else None
    )

    import soundfile as sf

    dur = sf.info(str(src)).duration
    stems = []
    for name in files:
        stem = "Vocals" if "Vocals" in name and "Instrumental" not in name else "Instrumental"
        p = out / name
        stems.append({"stem": stem, "path": str(p), "bytes": p.stat().st_size})
    return {
        "engine": "roformer",
        "model": model,
        "device": "cuda" if torch.cuda.is_available() else "cpu",
        "duration_s": round(dur, 2),
        "elapsed_s": round(elapsed, 2),
        "realtime_x": round(dur / elapsed, 2) if elapsed else None,
        "peak_vram_mb": peak,
        "stems": stems,
    }


def run_roformer_two_pass(task: dict, src: Path, out: Path) -> dict:
    """人声二次提取：先把人声抽出来，再在干声上分主唱/和声。

    关键点：第二遍的输入已经没有人声以外的音乐，所以它的 "Instrumental"
    输出就是和声（backing vocals），不是伴奏。
    """
    if str(AUDIO_SEP_SP) not in sys.path:
        sys.path.append(str(AUDIO_SEP_SP))
    import shutil

    import torch

    from audio_separator.separator import Separator

    entry = task["primary"]
    model_root = Path(os.environ.get("LUZZY_SEP_MODELS", SKILL / "models"))
    if (model_root / "roformer").is_dir():
        model_root = model_root / "roformer"

    out.mkdir(parents=True, exist_ok=True)
    stage1 = out / "_stage1"
    stage1.mkdir(exist_ok=True)

    def _load(model: str, outdir: Path):
        sep = Separator(output_dir=str(outdir), output_format="wav",
                        model_file_dir=str(model_root), use_soundfile=True)
        sep.load_model(model_filename=model)
        return sep

    if torch.cuda.is_available():
        torch.cuda.reset_peak_memory_stats()
    t0 = time.perf_counter()

    # 第一遍：整曲 -> 人声
    sep1 = _load(entry["pass1_model"], stage1)
    f1 = sep1.separate(str(src))
    vocals = next(
        stage1 / n for n in f1
        if "Vocals" in n and "Instrumental" not in n
    )
    t1 = time.perf_counter()

    # 第二遍：人声干声 -> 主唱 / 和声
    # 注意：output_dir 在构造时绑定，事后赋值不生效，必须新建实例
    sep2 = _load(entry["pass2_model"], out)
    f2 = sep2.separate(str(vocals))
    t2 = time.perf_counter()

    lead = next(out / n for n in f2 if "Vocals" in n and "Instrumental" not in n)
    backing = next(out / n for n in f2 if "Instrumental" in n)

    # 重命名成直观名字，并清掉中间产物
    lead_final = out / "lead.wav"
    backing_final = out / "backing.wav"
    shutil.move(str(lead), lead_final)
    shutil.move(str(backing), backing_final)
    shutil.rmtree(stage1, ignore_errors=True)

    peak = (
        round(torch.cuda.max_memory_allocated() / 1024**2)
        if torch.cuda.is_available() else None
    )
    import soundfile as sf

    dur = sf.info(str(src)).duration
    elapsed = t2 - t0
    return {
        "engine": "roformer_two_pass",
        "model": f"{entry['pass1_model']} -> {entry['pass2_model']}",
        "device": "cuda" if torch.cuda.is_available() else "cpu",
        "duration_s": round(dur, 2),
        "elapsed_s": round(elapsed, 2),
        "realtime_x": round(dur / elapsed, 2) if elapsed else None,
        "peak_vram_mb": peak,
        "pass1_s": round(t1 - t0, 1),
        "pass2_s": round(t2 - t1, 1),
        "stems": [
            {"stem": "lead", "path": str(lead_final), "bytes": lead_final.stat().st_size},
            {"stem": "backing", "path": str(backing_final),
             "bytes": backing_final.stat().st_size},
        ],
        "quality_note": "backing 轨会混有主唱残留；主唱轨较干净（实测 r2=73%/24%）",
    }


def pick_engine(task: dict, prefer: str, force_quality: bool) -> tuple[str, str, str]:
    """Return (engine, model, reason)."""
    if force_quality and "quality" in task:
        entry = task["quality"]
        return entry["engine"], entry["model"], "请求 quality 档"

    if prefer == "auto":
        prefer = "primary"

    entry = task.get(prefer) or task.get("primary") or task.get("fast")
    if not entry:
        entry = next(v for v in task.values() if isinstance(v, dict) and "engine" in v)

    reason = f"任务默认 {prefer} 档"
    if entry.get("status", "").startswith("NOT_RUN"):
        # 该档在本机跑不了，退到 primary
        alt = task.get("primary")
        if alt and alt is not entry:
            return alt["engine"], alt["model"], f"{prefer} 档在本机不可用（{entry.get('blocker','')}），退到 primary"

    # 两遍流程没有单一 model 字段，用一句话描述
    model = entry.get("model")
    if not model and "pass1_model" in entry:
        model = f"{entry['pass1_model']} -> {entry['pass2_model']}"
    return entry["engine"], model or "", reason


def main() -> int:
    ap = argparse.ArgumentParser(description="Task-routed stem separation")
    ap.add_argument("--task", help="vocals / instrumental / karaoke / backing_vocals / four_stems / six_stems")
    ap.add_argument("--input", help="input audio file")
    ap.add_argument("--output-dir", help="output directory (default: <input>_stems)")
    ap.add_argument("--engine", default="auto", choices=["auto", "primary", "fast", "quality"])
    ap.add_argument("--device", default="cuda", choices=["cuda", "cpu"])
    ap.add_argument("--list-tasks", action="store_true")
    ap.add_argument("--state", action="store_true", help="print environment/model state and exit")
    args = ap.parse_args()

    table = load_table()
    tasks = table["tasks"]

    if args.list_tasks:
        emit({
            "status": "MEASURED",
            "tasks": [
                {
                    "task": k,
                    "label": v.get("label", ""),
                    "primary": v.get("primary", {}).get("model"),
                    "engine": v.get("primary", {}).get("engine"),
                }
                for k, v in tasks.items()
            ],
        })
        return 0

    if args.state:
        emit({
            "status": "MEASURED",
            "torch": torch_state(),
            "audio_sep_present": AUDIO_SEP_SP.exists(),
            "vendor_demucs_present": VENDOR_SEP.exists(),
            "ffmpeg": str(FFMPEG_BIN / "ffmpeg.exe"),
        })
        return 0

    if not args.task or not args.input:
        emit({"status": "NOT_RUN", "error": "--task and --input are required"})
        return 2

    if args.task not in tasks:
        emit({"status": "NOT_RUN", "error": f"unknown task: {args.task}",
              "available": list(tasks)})
        return 2

    src = Path(args.input).expanduser().resolve()
    if not src.is_file():
        emit({"status": "NOT_RUN", "error": f"input not found: {src}"})
        return 2

    ensure_ffmpeg_on_path()
    task = tasks[args.task]
    engine, model, reason = pick_engine(task, args.engine, args.engine == "quality")
    out = Path(args.output_dir) if args.output_dir else src.with_name(src.stem + "_stems")

    t0 = time.perf_counter()
    try:
        if engine == "demucs":
            result = run_demucs(model, src, out, args.device)
        elif engine == "roformer_two_pass":
            result = run_roformer_two_pass(task, src, out)
        elif engine == "roformer":
            result = run_roformer(model, src, out)
        elif engine == "msst":
            emit({
                "status": "NOT_RUN",
                "task": args.task,
                "engine": engine,
                "model": model,
                "blocker": task.get("quality", {}).get("blocker", ""),
                "reason": "该引擎在本机不可用，未执行",
            })
            return 3
        else:
            emit({"status": "NOT_RUN", "error": f"unknown engine: {engine}"})
            return 2
    except Exception as exc:
        emit({
            "status": "NOT_RUN",
            "task": args.task,
            "engine": engine,
            "model": model,
            "error": f"{type(exc).__name__}: {exc}",
            "elapsed_s": round(time.perf_counter() - t0, 2),
        })
        return 1

    result.update({
        "status": "MEASURED",
        "task": args.task,
        "task_label": task.get("label", ""),
        "reason": reason,
        "output_dir": str(out),
    })
    emit(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
