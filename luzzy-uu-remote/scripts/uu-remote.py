#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""UU远程终端驱动：通过 uuyc-cli 的 term/lterm 在另一台电脑执行 PowerShell 命令。

用法:
    python uu-remote.py <设备ID|local> <会话名> "<PowerShell 命令>" [超时秒数]

原理:
    1. uuyc-cli term/lterm has 判断会话是否存在，决定 new 还是 attach（以退出码为准）
    2. term/lterm new|attach 要求交互式 TTY，用 pywinpty 建立 ConPTY 伪终端
    3. 命令输出在被控端转成 UTF-8 再 Base64 回传，本地解码，绕开被控端代码页（GBK）乱码
    4. 用随机 marker 回收输出与 $LASTEXITCODE

环境变量:
    UUYC_CLI  指定 uuyc-cli.exe 的完整路径（默认自动探测）
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import time
import uuid
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

DEFAULT_TIMEOUT = 120.0
PROMPT_WAIT = 100.0
HAS_RETRIES = 4
HAS_RETRY_WAIT = 12.0


def eprint(*args: object) -> None:
    sys.stderr.write("[driver] " + " ".join(str(a) for a in args) + "\n")
    sys.stderr.flush()


def find_cli(explicit: str | None = None) -> str:
    """按 环境变量 → PATH → 注册表 → 常见安装目录 的顺序定位 uuyc-cli。"""
    candidates: list[str] = []
    if explicit:
        candidates.append(explicit)
    env = os.environ.get("UUYC_CLI", "").strip().strip('"')
    if env:
        candidates.append(env)
    for name in ("uuyc-cli.exe", "uuyc-cli"):
        found = shutil.which(name)
        if found:
            candidates.append(found)
    if os.name == "nt":
        try:
            import winreg

            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Netease\GameViewerSetup") as key:
                inst_dir, _ = winreg.QueryValueEx(key, "instDir")
                candidates.append(str(Path(inst_dir) / "bin" / "uuyc-cli.exe"))
        except OSError:
            pass
        for base in filter(None, [os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)"), os.environ.get("LOCALAPPDATA")]):
            candidates.append(str(Path(base) / "NetEase" / "GameViewer" / "bin" / "uuyc-cli.exe"))
            candidates.append(str(Path(base) / "UU Desktop" / "GameViewer" / "bin" / "uuyc-cli.exe"))
    for c in candidates:
        if c and Path(c).is_file():
            return str(Path(c))
    raise SystemExit(
        "找不到 uuyc-cli.exe。请安装并启动 UU远程，或用 --cli 或环境变量 UUYC_CLI 指定完整路径。"
    )


def run_cli(cli: str, args: list[str], timeout: float = 30.0) -> tuple[int, dict | None, str]:
    """调用 CLI 并把 stdout 解析为 JSON（若可解析）。返回 (退出码, JSON, 原始输出)。"""
    try:
        proc = subprocess.run([cli, *args], capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 124, None, "timeout"
    raw = proc.stdout.decode("utf-8", "replace")
    obj = None
    text = raw.strip()
    if text:
        try:
            obj = json.loads(text)
        except json.JSONDecodeError:
            start, end = text.find("{"), text.rfind("}")
            if 0 <= start < end:
                try:
                    obj = json.loads(text[start : end + 1])
                except json.JSONDecodeError:
                    obj = None
    return proc.returncode, obj, raw


def session_exists(cli: str, device: str, session: str) -> bool:
    """用 has 判断会话是否存在。退出码 0=存在，1=不存在；105 等错误重试。"""
    base = ["lterm"] if device == "local" else ["term", "-d", device]
    last: tuple[int, dict | None] | None = None
    for attempt in range(1, HAS_RETRIES + 1):
        rc, obj, _ = run_cli(cli, base + ["has", session, "--json"])
        last = (rc, obj)
        if rc == 0:
            return True
        if rc == 1:
            return False
        code = ((obj or {}).get("error") or {}).get("code")
        if code in (105, 102) or rc == 124:
            eprint(f"has 查询暂不可用（{code or rc}），{int(HAS_RETRY_WAIT)} 秒后重试 {attempt}/{HAS_RETRIES}")
            time.sleep(HAS_RETRY_WAIT)
            continue
        break
    rc, obj = last or (1, None)
    eprint(f"has 查询失败：rc={rc} obj={json.dumps(obj, ensure_ascii=False)[:400] if obj else 'None'}")
    raise SystemExit(5)


def strip_ansi(text: str) -> str:
    text = re.sub(r"\x1b\][^\x07\x1b]*(\x07|\x1b\\)", "", text)
    text = re.sub(r"\x1b\[[0-9;?]*[a-zA-Z]", "", text)
    text = re.sub(r"\x1b[()][A-Z0-9]", "", text)
    text = re.sub(r"\x1b[=>]", "", text)
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description="通过 UU远程 CLI 在远程电脑执行 PowerShell 命令")
    parser.add_argument("device", help="设备 ID；填 local 表示本机 lterm")
    parser.add_argument("session", help="终端会话名（不存在会自动创建）")
    parser.add_argument("command", help="要执行的 PowerShell 命令")
    parser.add_argument("timeout", nargs="?", type=float, default=DEFAULT_TIMEOUT, help="等待命令完成秒数（默认 120）")
    parser.add_argument("--cli", dest="cli", default=None, help="uuyc-cli.exe 完整路径")
    args = parser.parse_args()

    cli = find_cli(args.cli)
    if device_is_local := (args.device.lower() == "local"):
        base = ["lterm"]
    else:
        base = ["term", "-d", args.device]

    exists = session_exists(cli, args.device, args.session)
    sub = "attach" if exists else "new"
    eprint(f"{args.device} / {args.session}: {sub}")

    try:
        from winpty import PtyProcess
    except ImportError:
        eprint("缺少 pywinpty：请执行 python -m pip install pywinpty")
        return 6

    proc = PtyProcess.spawn([cli, *base, sub, args.session], dimensions=(50, 240))
    output_queue: queue.Queue[bytes | None] = queue.Queue()
    stop = threading.Event()

    def reader() -> None:
        while not stop.is_set():
            try:
                if not proc.isalive():
                    output_queue.put(None)
                    return
                data = proc.read(4096)
            except Exception:
                output_queue.put(None)
                return
            if data:
                output_queue.put(data.encode("utf-8", "replace") if isinstance(data, str) else data)

    threading.Thread(target=reader, daemon=True).start()
    chunks: list[bytes] = []

    def wait_for(predicate, limit: float) -> bool:
        deadline = time.time() + limit
        while time.time() < deadline:
            try:
                item = output_queue.get(timeout=0.3)
            except queue.Empty:
                continue
            if item is None:
                return False
            chunks.append(item)
            if predicate(strip_ansi(b"".join(chunks).decode("utf-8", "replace"))):
                return True
        return False

    prompt_re = re.compile(r"(?:PS\s+)?[A-Za-z]:\\[^>\r\n]*>\s*$")

    def tail_text() -> str:
        return strip_ansi(b"".join(chunks).decode("utf-8", "replace"))

    if not wait_for(lambda t: bool(prompt_re.search(strip_ansi(t)[-800:])), PROMPT_WAIT):
        tail = tail_text()[-500:].replace("\n", " | ")
        if re.search(r"password|密码|Passcode", tail, re.IGNORECASE):
            eprint("被控端处于锁屏状态，需要系统账户密码。请先在 UU远程客户端完成验证或解锁被控端。")
        else:
            eprint(f"终端没有稳定输出；输出尾部：{tail}")
        try:
            proc.terminate(force=True)
        except Exception:
            pass
        return 3
    chunks.clear()

    token = uuid.uuid4().hex[:10]
    begin = "__LEADB64_" + token + "_"
    payload = (
        '$__cp = (chcp) -replace "[^0-9]", "";'
        'try { [Console]::OutputEncoding = [Text.Encoding]::GetEncoding([int]$__cp) } catch { };'
        '$ProgressPreference = "SilentlyContinue";'
        '$__o = (& { %s } 2>&1 | Out-String);'
        '$__c = $LASTEXITCODE;'
        '$__b = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($__o));'
        'Write-Host ("__LEADB64_" + "%s" + "_START");'
        'for ($__i = 0; $__i -lt $__b.Length; $__i += 20) { Write-Host $__b.Substring($__i, [Math]::Min(20, $__b.Length - $__i)); Start-Sleep -Milliseconds 120 }'
        'Write-Host ("__LEADB64_" + "%s" + "_END_" + $__c)'
    ) % (args.command, token, token)
    proc.write(payload + "\r")
    end_marker_re = re.compile(re.escape(begin) + r"END_(-?\d+)")
    captured = wait_for(
        lambda t: bool(end_marker_re.search(strip_ansi(t))), args.timeout
    )
    time.sleep(0.4)
    stop.set()
    try:
        proc.terminate(force=True)
    except Exception:
        pass

    text = strip_ansi(b"".join(chunks).decode("utf-8", "replace")).replace("\r\n", "\n").replace("\r", "\n")
    payload_out, exit_code = None, "?"
    start_marker = begin + "START"
    index = text.rfind(start_marker)
    if index >= 0:
        end_match = end_marker_re.search(text, index + len(start_marker))
        if end_match:
            raw = text[index + len(start_marker) : end_match.start()]
            payload_out = re.sub(r"[^A-Za-z0-9+/=]", "", raw)
            payload_out += "=" * (-len(payload_out) % 4)
            exit_code = end_match.group(1)
    if payload_out is None:
        tail = text[-600:].replace("\n", " | ")
        eprint(f"未捕获到结束标记（captured={captured}）；输出尾部：{tail}")
        return 4
    try:
        decoded = base64.b64decode(payload_out).decode("utf-8", "replace")
    except Exception as exc:  # noqa: BLE001
        decoded = f"<decode failed: {exc!r}; raw={payload_out!r}>"
    if "\ufffd" in decoded:
        eprint(f"DECODE_DIRTY raw_len={len(payload_out)} raw={payload_out!r}")
    sys.stdout.buffer.write((decoded.rstrip("\n") + f"\n__EXIT__:{exit_code}\n").encode("utf-8"))
    sys.stdout.flush()
    eprint(f"ok exit={exit_code} bytes={len(decoded)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
