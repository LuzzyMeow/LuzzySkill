#!/usr/bin/env python3
"""Shared, dependency-light helpers for the luzzy offline audio CLI.

Source: original implementation, first written for luzzy-music_mix stage 6 and
now maintained in luzzy-audio-tool. No upstream code is copied here.
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterator, Sequence

VERSION = "0.1.0"
SCHEMA = "luzzy.audio-cli/v1"
EXIT_OK = 0
EXIT_USAGE = 2
EXIT_DEPENDENCY = 3
EXIT_PROCESSING = 4
EXIT_REVIEW = 5
DEFAULT_TIMEOUT_SECONDS = 300.0


class CliError(Exception):
    def __init__(self, message: str, *, exit_code: int = EXIT_PROCESSING,
                 error_code: str = "processing_failed", status: str = "NOT_RUN",
                 details: dict[str, Any] | None = None):
        super().__init__(message)
        self.exit_code = exit_code
        self.error_code = error_code
        self.status = status
        self.details = details or {}


class UsageError(CliError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None):
        super().__init__(message, exit_code=EXIT_USAGE, error_code="invalid_input",
                         status="NOT_RUN", details=details)


class DependencyError(CliError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None):
        super().__init__(message, exit_code=EXIT_DEPENDENCY,
                         error_code="dependency_unavailable", status="NOT_RUN",
                         details=details)


class ProcessingError(CliError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None):
        super().__init__(message, exit_code=EXIT_PROCESSING,
                         error_code="processing_failed", status="NOT_RUN",
                         details=details)


class ReviewError(CliError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None):
        super().__init__(message, exit_code=EXIT_REVIEW, error_code="verification_failed",
                         status="NOT_RUN", details=details)


class CancelledError(CliError):
    def __init__(self):
        super().__init__("操作已取消；未确认完成的输出不应视为有效。",
                         exit_code=EXIT_PROCESSING, error_code="cancelled", status="NOT_RUN")


@dataclass
class Deadline:
    seconds: float
    started: float

    @classmethod
    def start(cls, seconds: float | None) -> "Deadline":
        return cls(seconds if seconds is not None else DEFAULT_TIMEOUT_SECONDS, time.monotonic())

    def remaining(self) -> float:
        return max(0.0, self.seconds - (time.monotonic() - self.started))

    def check(self) -> None:
        if self.remaining() <= 0:
            raise ProcessingError("操作超时。", details={"timeout_seconds": self.seconds})


def import_optional(name: str) -> Any | None:
    try:
        return importlib.import_module(name)
    except (ImportError, OSError):
        return None


def module_version(module_name: str, distribution_name: str | None = None) -> str | None:
    module = import_optional(module_name)
    if module is None:
        return None
    try:
        return importlib.metadata.version(distribution_name or module_name)
    except importlib.metadata.PackageNotFoundError:
        return str(getattr(module, "__version__", "installed; version unavailable"))


def resolve_program(env_name: str, program: str) -> tuple[str | None, str]:
    explicit = os.environ.get(env_name)
    if explicit:
        candidate = Path(explicit).expanduser()
        if candidate.is_file():
            return str(candidate.resolve()), "environment"
        found = shutil.which(explicit)
        return (found, "environment") if found else (None, "environment_unavailable")
    found = shutil.which(program)
    return (found, "PATH") if found else (None, "PATH_unavailable")


def program_version(executable: str | None, args: Sequence[str], timeout: float = 8.0) -> str | None:
    if not executable:
        return None
    try:
        result = subprocess.run([executable, *args], capture_output=True, text=True,
                                timeout=timeout, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return None
    text = (result.stdout or result.stderr).strip().splitlines()
    return text[0].strip()[:200] if result.returncode == 0 and text else None


def require_numpy_scipy_soundfile() -> tuple[Any, Any, Any]:
    numpy = import_optional("numpy")
    scipy_signal = import_optional("scipy.signal")
    soundfile = import_optional("soundfile")
    missing = [name for name, module in (("numpy", numpy), ("scipy", scipy_signal), ("soundfile", soundfile)) if module is None]
    if missing:
        raise DependencyError("缺少运行所需的 Python 音频库；请由用户按环境策略安装后重试。",
                             details={"missing": missing, "repair": "检查当前 Python 环境中的 numpy、scipy、soundfile；本 CLI 不会自动安装。"})
    return numpy, scipy_signal, soundfile


def validate_input(raw: str | os.PathLike[str]) -> Path:
    if not str(raw).strip():
        raise UsageError("输入路径不能为空。")
    try:
        path = Path(raw).expanduser().resolve(strict=True)
    except (OSError, RuntimeError, ValueError) as exc:
        raise UsageError("输入路径不存在或无法解析。", details={"input": str(raw), "reason": str(exc)}) from exc
    if not path.is_file():
        raise UsageError("输入路径必须是普通文件。", details={"input": str(raw)})
    return path


def hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    try:
        with path.open("rb") as stream:
            while True:
                block = stream.read(1024 * 1024)
                if not block:
                    break
                digest.update(block)
    except OSError as exc:
        raise UsageError("无法读取输入文件以计算 SHA-256。", details={"reason": str(exc)}) from exc
    return digest.hexdigest()


def prepare_output(*, input_paths: Sequence[Path], output: str | None,
                   output_dir: str | None, default_name: str,
                   overwrite: bool) -> Path:
    if output and output_dir:
        raise UsageError("--output 与 --output-dir 不能同时使用。")
    if output:
        target = Path(output).expanduser()
        if not target.is_absolute():
            target = Path.cwd() / target
        target = target.resolve(strict=False)
    else:
        base = Path(output_dir).expanduser() if output_dir else input_paths[0].parent / "audio-output"
        if not base.is_absolute():
            base = Path.cwd() / base
        base = base.resolve(strict=False)
        try:
            base.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            raise UsageError("无法创建输出目录。", details={"reason": str(exc)}) from exc
        if not base.is_dir():
            raise UsageError("输出目录不是目录。", details={"output_dir": str(base)})
        target = base / default_name
    if not target.name or target.name in (".", ".."):
        raise UsageError("输出路径必须指向文件。")
    target = target.resolve(strict=False)
    norm_target = os.path.normcase(str(target))
    for source in input_paths:
        if norm_target == os.path.normcase(str(source.resolve(strict=False))):
            raise UsageError("拒绝将输出写到任何输入文件本身。", details={"output": str(target)})
    if target.exists() and not overwrite:
        raise UsageError("输出已存在；如确需覆盖，请显式传入 --overwrite。", details={"output": str(target)})
    if target.exists() and not target.is_file():
        raise UsageError("输出目标已存在但不是普通文件。", details={"output": str(target)})
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise UsageError("无法创建输出文件的父目录。", details={"reason": str(exc)}) from exc
    return target


@contextlib.contextmanager
def atomic_output(target: Path, *, overwrite: bool) -> Iterator[Path]:
    """Yield a same-directory temporary path and commit atomically after validation.

    Without --overwrite, a hard-link commit gives an atomic no-clobber operation.
    The temp has the target suffix so format autodetection remains correct.
    """
    suffix = target.suffix or ".tmp"
    temp = target.parent / ("." + target.stem + "." + uuid.uuid4().hex + suffix)
    try:
        yield temp
        if not temp.is_file() or temp.stat().st_size <= 0:
            raise ReviewError("处理未产生非空临时文件；保留目标文件不变。")
        if overwrite:
            os.replace(temp, target)
        else:
            try:
                os.link(temp, target)
            except FileExistsError as exc:
                raise UsageError("输出目标在处理期间已被创建；未覆盖现有文件。", details={"output": str(target)}) from exc
            except OSError as exc:
                raise ProcessingError("无法安全地原子提交输出文件；目标文件未替换。",
                                      details={"reason": str(exc), "target": str(target)}) from exc
            else:
                temp.unlink()
    finally:
        try:
            if temp.exists():
                temp.unlink()
        except OSError:
            pass


def run_process(executable: str, args: Sequence[str], *, deadline: Deadline,
                purpose: str, cwd: str | None = None) -> subprocess.CompletedProcess[str]:
    deadline.check()
    try:
        result = subprocess.run([executable, *map(str, args)], capture_output=True, text=True,
                                encoding="utf-8", errors="replace", timeout=deadline.remaining(),
                                cwd=cwd, check=False)
    except subprocess.TimeoutExpired as exc:
        raise ProcessingError(f"{purpose} 超时。", details={"timeout_seconds": deadline.seconds}) from exc
    except KeyboardInterrupt as exc:
        raise CancelledError() from exc
    except OSError as exc:
        raise DependencyError(f"无法启动 {purpose} 工具。", details={"reason": str(exc)}) from exc
    if result.returncode != 0:
        message = (result.stderr or result.stdout or "无诊断输出").strip()
        raise ProcessingError(f"{purpose} 执行失败。", details={"returncode": result.returncode,
                                                                  "diagnostic": message[-3000:]})
    deadline.check()
    return result


def ffmpeg_tools() -> dict[str, Any]:
    ffmpeg, ffmpeg_source = resolve_program("LUZZY_FFMPEG", "ffmpeg")
    ffprobe, ffprobe_source = resolve_program("LUZZY_FFPROBE", "ffprobe")
    return {
        "ffmpeg": {"executable": ffmpeg, "source": ffmpeg_source,
                   "version": program_version(ffmpeg, ["-version"])},
        "ffprobe": {"executable": ffprobe, "source": ffprobe_source,
                   "version": program_version(ffprobe, ["-version"])},
    }


def ffprobe_json(path: Path, *, deadline: Deadline) -> dict[str, Any]:
    probe, _ = resolve_program("LUZZY_FFPROBE", "ffprobe")
    if not probe:
        raise DependencyError("该媒体容器需要 ffprobe，但当前未找到；没有按扩展名猜测媒体信息。",
                             details={"repair": "由用户安装/提供 ffprobe，并设置 LUZZY_FFPROBE 或加入 PATH；本 CLI 不会自动安装。"})
    proc = run_process(probe, ["-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
                       deadline=deadline, purpose="ffprobe")
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        raise ProcessingError("ffprobe 返回了无法解析的 JSON。", details={"reason": str(exc)}) from exc


def load_audio(path: Path, *, deadline: Deadline | None = None, max_seconds: float = 1800.0) -> tuple[Any, int]:
    numpy, _, soundfile = require_numpy_scipy_soundfile()
    if deadline:
        deadline.check()
    try:
        info = soundfile.info(str(path))
        if info.duration > max_seconds:
            raise UsageError("输入音频超过单次内存处理上限。", details={"duration_seconds": info.duration,
                                                                     "max_seconds": max_seconds,
                                                                     "repair": "先切分为较短片段后再处理。"})
        audio, sample_rate = soundfile.read(str(path), dtype="float64", always_2d=True)
    except UsageError:
        raise
    except Exception as exc:
        raise UsageError("输入不是当前 soundfile/libsndfile 可解码的音频；该操作未执行。",
                         details={"reason": str(exc), "repair": "检查实际容器/编码；对非 WAV/FLAC/OGG 等格式可由用户提供 ffmpeg 转换后的 WAV。"}) from exc
    if audio.ndim != 2 or audio.shape[1] < 1 or sample_rate <= 0:
        raise UsageError("输入音频的采样形状或采样率无效。")
    if not numpy.isfinite(audio).all():
        raise UsageError("输入音频包含 NaN 或无穷值，拒绝继续处理。")
    if deadline:
        deadline.check()
    return audio, int(sample_rate)


def soundfile_probe(path: Path) -> dict[str, Any]:
    _, _, soundfile = require_numpy_scipy_soundfile()
    try:
        info = soundfile.info(str(path))
    except Exception as exc:
        raise UsageError("soundfile 无法读取真实音频容器/头信息。", details={"reason": str(exc)}) from exc
    duration = float(info.duration)
    size = path.stat().st_size
    return {
        "container": info.format,
        "audio_stream_count": 1,
        "streams": [{"index": 0, "type": "audio", "codec": info.subtype,
                     "sample_rate_hz": int(info.samplerate), "channels": int(info.channels),
                     "duration_seconds": duration, "frames": int(info.frames)}],
        "duration_seconds": duration,
        "sample_rate_hz": int(info.samplerate),
        "channels": int(info.channels),
        "codec": info.subtype,
        "bitrate_bps_estimate": int(size * 8 / duration) if duration > 0 else None,
        "file_size_bytes": size,
        "metadata_source": "soundfile/libsndfile actual decoder metadata",
        "limitations": ["soundfile 只暴露音频轨；不报告容器中的视频轨、额外数据轨或精确容器码率。"],
    }


def jsonable(value: Any) -> Any:
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, dict):
        return {str(k): jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [jsonable(v) for v in value]
    return value


def envelope(command: str, *, status: str = "NOT_RUN", input_sha256: Any = None,
             parameters: dict[str, Any] | None = None, result: Any = None,
             output_sha256: Any = None, evidence: Any = None,
             warnings: Sequence[str] | None = None,
             error: dict[str, Any] | None = None) -> dict[str, Any]:
    return {
        "schema": SCHEMA,
        "command": command,
        "status": status,
        "tool_version": VERSION,
        "input_sha256": jsonable(input_sha256),
        "parameters": jsonable(parameters or {}),
        "result": jsonable(result),
        "output_sha256": jsonable(output_sha256),
        "evidence": jsonable(evidence if evidence is not None else {}),
        "warnings": list(warnings or []),
        "error": jsonable(error),
    }


def emit(payload: dict[str, Any], *, exit_code: int = EXIT_OK) -> int:
    evidence = payload.setdefault("evidence", {})
    if isinstance(evidence, dict):
        evidence.setdefault("cli_exit_code", exit_code)
    # Python on Windows may default piped stdout/stderr to a legacy code page.
    # JSON is a UTF-8 interface: preserve Chinese paths/text instead of mojibake.
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8")
    sys.stdout.write(json.dumps(payload, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n")
    sys.stdout.flush()
    if payload.get("error"):
        sys.stderr.write("audio_cli: " + str(payload["error"].get("message", "操作失败")) + "\n")
    return exit_code


def error_envelope(command: str, exc: CliError, *, input_sha256: Any = None,
                   parameters: dict[str, Any] | None = None) -> dict[str, Any]:
    return envelope(command, status=exc.status, input_sha256=input_sha256,
                    parameters=parameters,
                    error={"code": exc.error_code, "message": str(exc), **exc.details})


def package_capability(name: str, version: str | None, repair: str) -> dict[str, Any]:
    return {"state": "ready" if version else "unavailable", "version": version,
            "repair": None if version else repair}


# Keep an explicit system-temp helper so all command-owned intermediates are
# automatically removed even on failure or cancellation.
@contextlib.contextmanager
def temporary_directory(prefix: str = "luzzy-audio-") -> Iterator[Path]:
    with tempfile.TemporaryDirectory(prefix=prefix) as temp_dir:
        yield Path(temp_dir)
