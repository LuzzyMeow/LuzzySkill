#!/usr/bin/env python3
"""Handshake a Craft MCP server over stdio and print tools/list summary.

Usage: python mcp_handshake.py <exe> [args...]
"""
import json
import subprocess
import sys
import threading
import queue


class McpClient:
    def __init__(self, argv):
        self.proc = subprocess.Popen(
            argv,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
        )
        self.q = queue.Queue()
        self.next_id = 0
        threading.Thread(target=self._reader, daemon=True).start()
        threading.Thread(target=self._drain_err, daemon=True).start()

    def _reader(self):
        for line in self.proc.stdout:
            line = line.strip()
            if not line:
                continue
            try:
                self.q.put(json.loads(line))
            except json.JSONDecodeError:
                self.q.put({"raw": line})

    def _drain_err(self):
        for _ in self.proc.stderr:
            pass

    def send(self, obj):
        self.proc.stdin.write(json.dumps(obj, ensure_ascii=False) + "\n")
        self.proc.stdin.flush()

    def request(self, method, params=None, timeout=90):
        self.next_id += 1
        rid = self.next_id
        msg = {"jsonrpc": "2.0", "id": rid, "method": method}
        if params is not None:
            msg["params"] = params
        self.send(msg)
        while True:
            item = self.q.get(timeout=timeout)
            if item.get("id") == rid:
                return item
            # ignore notifications and server-initiated requests

    def notify(self, method, params=None):
        msg = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            msg["params"] = params
        self.send(msg)

    def close(self):
        try:
            self.proc.stdin.close()
        except Exception:
            pass
        try:
            self.proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.proc.kill()


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    client = McpClient(sys.argv[1:])
    try:
        init = client.request(
            "initialize",
            {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "luzzy-update-check", "version": "1.0"},
            },
        )
        client.notify("notifications/initialized")
        tools = client.request("tools/list", {})
        info = init.get("result", {}).get("serverInfo", {})
        names = [t["name"] for t in tools.get("result", {}).get("tools", [])]
        print(json.dumps({"server": info, "toolCount": len(names), "tools": names}, ensure_ascii=False))
        return 0
    finally:
        client.close()


if __name__ == "__main__":
    sys.exit(main())
