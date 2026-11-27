#!/usr/bin/env python3
"""Run a sequence of MCP tool calls against a Craft server over stdio.

Usage: python mcp_call.py <spec.json>
Spec: {"exe": "...", "args": ["mcp"], "calls": [{"name": "...", "arguments": {...}}, ...]}
Each call's result is written to stdout as one JSON line.
"""
import json
import sys
from mcp_handshake import McpClient


def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    client = McpClient([spec["exe"]] + spec.get("args", []))
    try:
        init = client.request(
            "initialize",
            {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "luzzy-update-check", "version": "1.0"},
            },
        )
        if "error" in init:
            print(json.dumps({"stage": "initialize", **init}, ensure_ascii=False))
            return 1
        client.notify("notifications/initialized")
        rc = 0
        for call in spec["calls"]:
            resp = client.request("tools/call", {"name": call["name"], "arguments": call.get("arguments", {})}, timeout=180)
            result = resp.get("result", {})
            text = []
            for item in result.get("content", []):
                if item.get("type") == "text":
                    text.append(item.get("text", ""))
            out = {
                "tool": call["name"],
                "isError": bool(result.get("isError") or resp.get("error")),
                "text": "\n".join(text)[:4000],
            }
            if resp.get("error"):
                out["error"] = resp["error"]
            print(json.dumps(out, ensure_ascii=False))
            if out["isError"]:
                rc = 1
                break
        return rc
    finally:
        client.close()


if __name__ == "__main__":
    sys.exit(main())
