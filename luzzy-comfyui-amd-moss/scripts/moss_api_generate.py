#!/usr/bin/env python3
"""Generate an image through the ComfyUI HTTP API using MOSS-Image.

Only the Python standard library is required, so it can run with the ComfyUI
venv Python or any Python 3.10+ interpreter.

Examples:
    python moss_api_generate.py --prompt "a cat on a rainy cafe window sill"
    python moss_api_generate.py --prompt "..." --width 1344 --height 768 --steps 25
    python moss_api_generate.py --prompt "..." --lora BunnySlop_MOSS.safetensors:0.4
    python moss_api_generate.py --prompt "..." --dry-run
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


def post_json(url: str, payload: dict, timeout: float = 30.0) -> dict:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_json(url: str, timeout: float = 30.0) -> dict:
    with urllib.request.urlopen(url, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def build_workflow(args) -> dict:
    if args.gguf:
        wf = {
            "1": {
                "class_type": "RebelMossGGUFV4",
                "inputs": {
                    "gguf": args.unet,
                    "compute_precision": args.compute_precision,
                },
            },
            "2": {
                "class_type": "RebelMossEncoderV4",
                "inputs": {"encoder": args.clip, "device": args.clip_device},
            },
            "3": {
                "class_type": "RebelMossVAEV4",
                "inputs": {"vae": args.vae},
            },
            "4": {
                "class_type": "ModelSamplingSD3",
                "inputs": {"model": ["1", 0], "shift": args.shift},
            },
        }
    else:
        wf = {
            "1": {
                "class_type": "UNETLoader",
                "inputs": {"unet_name": args.unet, "weight_dtype": "default"},
            },
            "2": {
                "class_type": "CLIPLoader",
                "inputs": {"clip_name": args.clip, "type": "moss_image"},
            },
            "3": {
                "class_type": "VAELoader",
                "inputs": {"vae_name": args.vae},
            },
            "4": {
                "class_type": "ModelSamplingAuraFlow",
                "inputs": {"model": ["1", 0], "shift": args.shift},
            },
        }

    wf["5"] = {
        "class_type": "CLIPTextEncode",
        "inputs": {"text": args.prompt, "clip": ["2", 0]},
    }
    wf["6"] = {
        "class_type": "CLIPTextEncode",
        "inputs": {"text": args.negative, "clip": ["2", 0]},
    }
    wf["7"] = {
        "class_type": "EmptyFlux2LatentImage" if args.gguf else "EmptyLatentImage",
        "inputs": {"width": args.width, "height": args.height, "batch_size": 1},
    }
    wf["10"] = {
        "class_type": "SaveImage",
        "inputs": {"images": ["9", 0], "filename_prefix": args.filename_prefix},
    }

    model_ref = ["4", 0]
    if args.slg:
        wf["4a"] = {
            "class_type": "SkipLayerGuidanceDiTSimple",
            "inputs": {
                "model": ["4", 0],
                "double_layers": "",
                "single_layers": str(args.slg),
                "start_percent": 0.0,
                "end_percent": 1.0 if args.gguf else 0.5,
            },
        }
        model_ref = ["4a", 0]

    next_id = 20
    for spec in args.lora or []:
        if ":" not in spec:
            raise SystemExit(f"--lora must be NAME:STRENGTH, got: {spec}")
        name, strength = spec.rsplit(":", 1)
        node_id = str(next_id)
        next_id += 1
        wf[node_id] = {
            "class_type": "RebelMossLoRAModelOnly" if args.gguf else "LoraLoaderModelOnly",
            "inputs": {
                "model": model_ref,
                "lora_name": name,
                "strength_model": float(strength),
            },
        }
        model_ref = [node_id, 0]

    wf["8"] = {
        "class_type": "KSampler",
        "inputs": {
            "model": model_ref,
            "positive": ["5", 0],
            "negative": ["6", 0],
            "latent_image": ["7", 0],
            "seed": args.seed,
            "steps": args.steps,
            "cfg": args.cfg,
            "sampler_name": args.sampler,
            "scheduler": args.scheduler,
            "denoise": 1.0,
        },
    }
    wf["9"] = {
        "class_type": "VAEDecode",
        "inputs": {"samples": ["8", 0], "vae": ["3", 0]},
    }
    return wf


def submit(base: str, workflow: dict) -> str:
    body = {"prompt": workflow, "client_id": "luzzy-comfyui-amd-moss-skill"}
    try:
        result = post_json(base + "/prompt", body)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"HTTP {exc.code} from /prompt:\n{detail}") from exc
    if result.get("node_errors"):
        raise SystemExit("node_errors:\n" + json.dumps(result["node_errors"], ensure_ascii=False, indent=2))
    prompt_id = result.get("prompt_id")
    if not prompt_id:
        raise SystemExit("no prompt_id in response:\n" + json.dumps(result, ensure_ascii=False, indent=2))
    return prompt_id


def wait(base: str, prompt_id: str, timeout: float) -> dict:
    deadline = time.time() + timeout
    last_status = None
    while time.time() < deadline:
        try:
            history = get_json(base + f"/history/{urllib.parse.quote(prompt_id)}")
        except Exception as exc:
            print(f"[poll] {type(exc).__name__}: {exc}", file=sys.stderr)
            time.sleep(2)
            continue
        entry = history.get(prompt_id)
        if entry:
            status = entry.get("status") or {}
            status_str = status.get("status_str", "?")
            if status_str != last_status:
                print(f"[status] {status_str}", file=sys.stderr)
                last_status = status_str
            if status.get("completed"):
                return entry
            if status_str == "error":
                return entry
        time.sleep(2)
    raise SystemExit(f"timeout after {timeout}s waiting for {prompt_id}")


def download_images(base: str, entry: dict, output_dir: Path) -> list[Path]:
    paths = []
    outputs = entry.get("outputs") or {}
    for node_output in outputs.values():
        for image in node_output.get("images") or []:
            filename = image.get("filename")
            if not filename:
                continue
            query = urllib.parse.urlencode(
                {
                    "filename": filename,
                    "subfolder": image.get("subfolder", ""),
                    "type": image.get("type", "output"),
                }
            )
            url = base + "/view?" + query
            dest = output_dir / Path(filename).name
            with urllib.request.urlopen(url, timeout=60) as resp:
                dest.write_bytes(resp.read())
            paths.append(dest)
    return paths


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate an image with MOSS-Image via ComfyUI API")
    parser.add_argument("--base-url", default="http://127.0.0.1:8188")
    parser.add_argument("--gguf", action="store_true", help="use the Rebel MOSS GGUF nodes")
    parser.add_argument("--unet", default=None)
    parser.add_argument("--clip", default=None)
    parser.add_argument("--vae", default=None)
    parser.add_argument("--compute-precision", default="bf16", choices=["bf16", "fp32"])
    parser.add_argument("--clip-device", default="default", choices=["default", "cpu"])
    parser.add_argument("--prompt", required=True)
    parser.add_argument(
        "--negative",
        default="worst quality, bad anatomy, watermark, text, jpeg artifact",
    )
    parser.add_argument("--width", type=int, default=1024)
    parser.add_argument("--height", type=int, default=1024)
    parser.add_argument("--steps", type=int, default=25)
    parser.add_argument("--cfg", type=float, default=2.5)
    parser.add_argument("--shift", type=float, default=5.0)
    parser.add_argument("--sampler", default="er_sde")
    parser.add_argument("--scheduler", default="simple")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--slg", type=int, default=0, help="SLG skip layer, e.g. 22; 0 disables")
    parser.add_argument("--lora", action="append", help="NAME:STRENGTH, repeatable")
    parser.add_argument("--filename-prefix", default="moss_api")
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    parser.add_argument("--timeout", type=float, default=600.0)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if args.gguf:
        args.unet = args.unet or "diffusion_models/MOSS-Image-Base-Q4_K_S.gguf"
        args.clip = args.clip or "text_encoders/moss/qwen3.5_9b_int8_convrot.safetensors"
        args.vae = args.vae or "vae/flux2-vae.safetensors"
    else:
        args.unet = args.unet or "moss_image_base_bf16.safetensors"
        args.clip = args.clip or "moss/qwen3.5_9b_int8_convrot.safetensors"
        args.vae = args.vae or "flux2-vae.safetensors"

    if args.width % 16 or args.height % 16:
        raise SystemExit("width and height must be multiples of 16")

    workflow = build_workflow(args)
    if args.dry_run:
        print(json.dumps(workflow, ensure_ascii=False, indent=2))
        return 0

    base = args.base_url.rstrip("/")
    prompt_id = submit(base, workflow)
    print(f"prompt_id: {prompt_id}")
    entry = wait(base, prompt_id, args.timeout)

    status = entry.get("status") or {}
    if status.get("status_str") != "success":
        for msg in status.get("messages") or []:
            if msg and msg[0] == "execution_error":
                print(json.dumps(msg[1], ensure_ascii=False, indent=2), file=sys.stderr)
        raise SystemExit("generation failed; see execution_error above")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    paths = download_images(base, entry, args.output_dir)
    if not paths:
        raise SystemExit("success but no images in outputs")
    print("saved:")
    for path in paths:
        print(f"  {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
