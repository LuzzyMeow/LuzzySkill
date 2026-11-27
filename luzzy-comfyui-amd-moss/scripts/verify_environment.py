#!/usr/bin/env python3
"""Verify a portable ComfyUI + AMD ROCm environment.

Usage examples:
    python verify_environment.py
    python verify_environment.py --comfy-root ./app/ComfyUI_windows_portable/ComfyUI
    python verify_environment.py --python-exe ./venv/Scripts/python.exe --base-url http://127.0.0.1:8188
    python verify_environment.py --base-url http://127.0.0.1:8188 --check-nodes

The script never hardcodes drive letters or user names.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

REQUIRED_MODELS = {
    "diffusion_models": ["moss_image_base_bf16.safetensors"],
    "text_encoders": ["moss/qwen3.5_9b_int8_convrot.safetensors"],
    "vae": ["flux2-vae.safetensors"],
}

REQUIRED_NODES = [
    "UNETLoader",
    "CLIPLoader",
    "VAELoader",
    "KSampler",
    "CLIPTextEncode",
    "EmptyLatentImage",
    "VAEDecode",
    "SaveImage",
    "ModelSamplingAuraFlow",
    "CR Prompt Text",
    "JoinStringMulti",
    "LCMOSSLayoutPrompt",
    "LCBoundingBoxes",
]

# Frontend-only nodes are expected to be absent from /object_info.
FRONTEND_ONLY = {"Fast Groups Bypasser (rgthree)"}

TORCH_PROBE = r"""
import json
try:
    import torch
    info = {
        "ok": True,
        "torch": torch.__version__,
        "hip": getattr(torch.version, "hip", None),
        "cuda": bool(torch.cuda.is_available()),
        "device": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None,
        "device_count": torch.cuda.device_count() if torch.cuda.is_available() else 0,
    }
except Exception as exc:
    info = {"ok": False, "error": type(exc).__name__ + ": " + str(exc)}
print(json.dumps(info))
"""


def find_comfy_root(start: Path) -> Path | None:
    """Search start and its parents for a ComfyUI root."""
    candidates = [start, *start.parents]
    for base in candidates:
        for rel in (Path("."), Path("ComfyUI"), Path("app/ComfyUI_windows_portable/ComfyUI")):
            root = (base / rel).resolve()
            if (root / "main.py").exists() and (root / "models").exists():
                return root
    return None


def probe_torch(python_exe: str) -> dict:
    try:
        out = subprocess.check_output(
            [python_exe, "-c", TORCH_PROBE],
            stderr=subprocess.STDOUT,
            text=True,
            timeout=120,
        )
        # Take the last JSON-looking line, in case the interpreter prints warnings.
        for line in reversed(out.strip().splitlines()):
            line = line.strip()
            if line.startswith("{") and line.endswith("}"):
                return json.loads(line)
        return {"ok": False, "error": "no JSON in probe output: " + out[-500:]}
    except FileNotFoundError:
        return {"ok": False, "error": f"python executable not found: {python_exe}"}
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "torch probe timed out"}
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


def http_json(url: str, timeout: float = 10.0):
    with urllib.request.urlopen(url, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def check_models(comfy_root: Path) -> list[str]:
    errors = []
    models = comfy_root / "models"
    for kind, names in REQUIRED_MODELS.items():
        for name in names:
            path = models / kind / name
            if not path.exists():
                errors.append(f"missing model: {path.relative_to(comfy_root)}")
            elif path.stat().st_size == 0:
                errors.append(f"zero-byte model: {path.relative_to(comfy_root)}")
    return errors


def check_node_dirs(comfy_root: Path) -> list[str]:
    warnings = []
    expected = [
        "ComfyUI-Manager",
        "ComfyUI_Comfyroll_CustomNodes",
        "ComfyUI-KJNodes",
        "rgthree-comfy",
        "ComfyUI_LC123_nodes",
    ]
    custom = comfy_root / "custom_nodes"
    for name in expected:
        if not (custom / name).is_dir():
            warnings.append(f"missing custom node dir: custom_nodes/{name}")
    return warnings


def check_server(base_url: str, check_nodes: bool) -> list[str]:
    errors = []
    base = base_url.rstrip("/")
    try:
        stats = http_json(base + "/system_stats")
    except Exception as exc:
        return [f"cannot reach {base}/system_stats: {type(exc).__name__}: {exc}"]

    devices = stats.get("devices") or []
    if not devices:
        errors.append("no devices in /system_stats")
    else:
        dev = devices[0]
        name = dev.get("name", "")
        print(f"  server device: {name}")
        if "AMD" not in name and "Radeon" not in name:
            errors.append(f"device does not look like AMD Radeon: {name}")

    system = stats.get("system") or {}
    print(f"  ComfyUI: {system.get('comfyui_version', '?')}")
    print(f"  PyTorch: {system.get('pytorch_version', '?')}")
    if "rocm" not in str(system.get("pytorch_version", "")).lower():
        errors.append("PyTorch does not report ROCm in /system_stats")

    if check_nodes:
        try:
            info = http_json(base + "/object_info", timeout=30.0)
        except Exception as exc:
            errors.append(f"cannot reach /object_info: {exc}")
        else:
            for node in REQUIRED_NODES:
                if node not in info:
                    errors.append(f"missing node type: {node}")
            for node in FRONTEND_ONLY:
                if node in info:
                    print(f"  note: frontend node also exposed by backend: {node}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify ComfyUI + AMD ROCm + MOSS-Image environment")
    parser.add_argument("--comfy-root", type=Path, default=None, help="ComfyUI root containing main.py and models/")
    parser.add_argument("--python-exe", default=sys.executable, help="Python executable to probe (default: current)")
    parser.add_argument("--base-url", default=None, help="e.g. http://127.0.0.1:8188")
    parser.add_argument("--check-nodes", action="store_true", help="also check required node types via /object_info")
    parser.add_argument("--json", action="store_true", help="print a machine-readable summary")
    args = parser.parse_args()

    comfy_root = args.comfy_root.resolve() if args.comfy_root else find_comfy_root(Path.cwd())
    errors: list[str] = []
    warnings: list[str] = []

    print("== Python / torch ==")
    info = probe_torch(args.python_exe)
    print(json.dumps(info, ensure_ascii=False, indent=2))
    if not info.get("ok"):
        errors.append("torch probe failed: " + info.get("error", "unknown"))
    else:
        if not info.get("cuda"):
            errors.append("torch.cuda.is_available() is False")
        if not info.get("hip"):
            errors.append("torch.version.hip is empty (not a ROCm build)")
        if info.get("device") and "AMD" not in str(info.get("device")) and "Radeon" not in str(info.get("device")):
            errors.append("device is not an AMD Radeon: " + str(info.get("device")))

    print("\n== ComfyUI root ==")
    if comfy_root is None:
        errors.append("ComfyUI root not found; pass --comfy-root")
        print("  not found")
    else:
        print(f"  {comfy_root}")
        errors.extend(check_models(comfy_root))
        warnings.extend(check_node_dirs(comfy_root))

    if args.base_url:
        print("\n== Running server ==")
        errors.extend(check_server(args.base_url, args.check_nodes))

    print("\n== Result ==")
    for w in warnings:
        print("  WARN:", w)
    for e in errors:
        print("  FAIL:", e)
    if not errors:
        print("  PASS: environment looks usable")

    if args.json:
        print(json.dumps({"ok": not errors, "errors": errors, "warnings": warnings}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
