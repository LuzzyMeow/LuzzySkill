#!/usr/bin/env python3
"""Check a ComfyUI UI workflow for missing node types, broken links, and models.

Usage:
    python check_workflow_nodes.py --workflow ./workflows/quick.json
    python check_workflow_nodes.py --workflow ./workflows/quick.json \
        --comfy-root ./app/ComfyUI_windows_portable/ComfyUI \
        --base-url http://127.0.0.1:8188
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

FRONTEND_ONLY = {
    "Fast Groups Bypasser (rgthree)",
    "Note",
    "MarkdownNote",
    "Reroute",
    "PrimitiveNode",
}

MODEL_WIDGET_NODES = {
    "UNETLoader": ("diffusion_models", 0),
    "CLIPLoader": ("text_encoders", 0),
    "VAELoader": ("vae", 0),
    "LoraLoaderModelOnly": ("loras", 0),
}


def load_workflow(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def check_links(wf: dict) -> list[str]:
    errors = []
    nodes = {n.get("id"): n for n in wf.get("nodes", [])}
    for link in wf.get("links") or []:
        if len(link) < 6:
            errors.append(f"malformed link: {link!r}")
            continue
        lid, src, src_slot, dst, dst_slot, _ = link[:6]
        if src not in nodes:
            errors.append(f"link {lid}: source node {src} missing")
            continue
        if dst not in nodes:
            errors.append(f"link {lid}: target node {dst} missing")
            continue
        outs = nodes[src].get("outputs") or []
        ins = nodes[dst].get("inputs") or []
        if src_slot >= len(outs):
            errors.append(f"link {lid}: source slot {src_slot} out of range on {nodes[src].get('type')}")
        if dst_slot >= len(ins):
            errors.append(f"link {lid}: target slot {dst_slot} out of range on {nodes[dst].get('type')}")
    return errors


def collect_types(wf: dict) -> set[str]:
    return {n.get("type") for n in wf.get("nodes", []) if n.get("type")}


def check_server(base: str, types: set[str]) -> list[str]:
    url = base.rstrip("/") + "/object_info"
    with urllib.request.urlopen(url, timeout=30) as resp:
        info = json.loads(resp.read().decode("utf-8"))
    missing = []
    for node_type in sorted(types):
        if node_type in FRONTEND_ONLY:
            continue
        if node_type not in info:
            missing.append(node_type)
    return missing


def check_models(wf: dict, comfy_root: Path) -> list[str]:
    errors = []
    for node in wf.get("nodes", []):
        node_type = node.get("type")
        if node_type not in MODEL_WIDGET_NODES:
            continue
        # mode 4 = bypass, mode 2 = mute; bypassed LoRAs are not loaded.
        if node_type == "LoraLoaderModelOnly" and node.get("mode", 0) != 0:
            continue
        kind, index = MODEL_WIDGET_NODES[node_type]
        widgets = node.get("widgets_values") or []
        if len(widgets) <= index:
            continue
        name = widgets[index]
        if not isinstance(name, str) or not name:
            continue
        path = comfy_root / "models" / kind / name.replace("\\", "/")
        if not path.exists():
            errors.append(f"{node_type} model missing: models/{kind}/{name}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Static checks for a ComfyUI UI workflow")
    parser.add_argument("--workflow", type=Path, required=True)
    parser.add_argument("--comfy-root", type=Path, default=None)
    parser.add_argument("--base-url", default=None)
    args = parser.parse_args()

    wf = load_workflow(args.workflow)
    nodes = wf.get("nodes") or []
    types = collect_types(wf)
    print(f"workflow: {args.workflow}")
    print(f"nodes: {len(nodes)}  links: {len(wf.get('links') or [])}  types: {len(types)}")

    errors = check_links(wf)
    if args.comfy_root:
        errors.extend(check_models(wf, args.comfy_root.resolve()))

    missing = []
    if args.base_url:
        try:
            missing = check_server(args.base_url, types)
        except Exception as exc:
            errors.append(f"cannot query /object_info: {type(exc).__name__}: {exc}")

    print("\nnode types:")
    for node_type in sorted(t for t in types if t):
        flag = " (frontend-only)" if node_type in FRONTEND_ONLY else ""
        print(f"  {node_type}{flag}")

    if missing:
        print("\nmissing on server:")
        for node_type in missing:
            print(f"  {node_type}")

    print("\nresult:")
    for err in errors:
        print("  FAIL:", err)
    if missing:
        for node_type in missing:
            print("  FAIL: missing node type:", node_type)
    if not errors and not missing:
        print("  PASS: links, models, and node types look consistent")
    return 0 if not errors and not missing else 1


if __name__ == "__main__":
    raise SystemExit(main())
