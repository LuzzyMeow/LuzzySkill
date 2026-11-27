#!/usr/bin/env python3
"""Dump input schemas for selected tools.

Usage: python mcp_schema.py <exe> <arg...> -- tool1 tool2 ...
"""
import json
import sys
from mcp_handshake import McpClient


def main():
    argv = sys.argv[1:]
    sep = argv.index("--")
    exe, args, wanted = argv[0], argv[1:sep], set(argv[sep + 1:])
    client = McpClient([exe] + args)
    try:
        client.request(
            "initialize",
            {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "schema-dump", "version": "1"}},
        )
        client.notify("notifications/initialized")
        tools = client.request("tools/list", {}).get("result", {}).get("tools", [])
        out = {t["name"]: t.get("inputSchema", {}) for t in tools if not wanted or t["name"] in wanted}
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return 0
    finally:
        client.close()


if __name__ == "__main__":
    sys.exit(main())
