#!/usr/bin/env python3
"""Offline audio utilities for luzzy-audio-tool.

Source: original implementation for the audio CLI contract (first written in
the luzzy-music_mix stage 6, now maintained here). Uses only the
Python standard library at startup; numpy, scipy and soundfile are optional
until an audio operation actually needs them. No upstream source copied.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import common
import dsp

COMMANDS = ("env", "probe", "analyze", "loudness", "transcribe", "tts",
            "cut", "concat", "extract-audio", "denoise")


class JsonArgumentParser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        raise common.UsageError(message)


def _add_timeout(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--timeout", type=float, default=common.DEFAULT_TIMEOUT_SECONDS,
                        help="每条命令的总时间上限（秒；默认 300）")


def _add_output(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--output", help="输出文件；省略时写入默认输出目录")
    parser.add_argument("--output-dir", help="输出目录；省略时为首个输入文件旁的 audio-output")
    parser.add_argument("--overwrite", action="store_true", help="显式允许原子替换已存在的非输入文件")
    _add_timeout(parser)


def build_parser() -> JsonArgumentParser:
    parser = JsonArgumentParser(prog="audio_cli.py", description="离线音频分析与处理；stdout 仅输出一条 JSON。", add_help=False)
    sub = parser.add_subparsers(dest="command", metavar="{env,probe,analyze,loudness,transcribe,tts,cut,concat,extract-audio,denoise}")

    sub.add_parser("env", help="检查依赖与工具版本", add_help=False)

    p = sub.add_parser("probe", help="读取实际媒体容器/轨道信息", add_help=False)
    p.add_argument("input", help="媒体文件路径")
    _add_timeout(p)

    p = sub.add_parser("analyze", help="分析节拍/调性/频谱/分段电平", add_help=False)
    p.add_argument("input", help="音频文件路径")
    p.add_argument("--segment-seconds", type=float, default=1.0, help="RMS/peak/crest 分段长度（秒）")
    _add_timeout(p)

    p = sub.add_parser("loudness", help="测量 integrated/short-term LUFS、LRA 与峰值", add_help=False)
    p.add_argument("input", help="音频文件路径")
    _add_timeout(p)

    p = sub.add_parser("transcribe", help="检查转写后端；不调用云服务", add_help=False)
    p.add_argument("input", help="音频文件路径")
    p.add_argument("--backend", choices=("local", "external"), default="local")
    p.add_argument("--model", help="本地模型名称（仅记录，不会自动下载或执行）")
    p.add_argument("--language", default="auto", help="语言标签；默认 auto")
    _add_timeout(p)

    p = sub.add_parser("tts", help="检查 TTS 配置；不合成音频", add_help=False)
    p.add_argument("text", help="待合成文本")
    p.add_argument("--backend", choices=("local", "external"), default="local")
    p.add_argument("--voice", help="请求的音色标识（仅记录）")
    p.add_argument("--rate", default="1.0", help="语速比例（仅记录）")
    p.add_argument("--format", choices=("wav", "mp3", "ogg"), default="wav")
    _add_timeout(p)

    p = sub.add_parser("cut", help="按秒精确切割并重编码音频", add_help=False)
    p.add_argument("input", help="音频文件路径")
    p.add_argument("--start", type=float, required=True, help="起始秒（包含）")
    p.add_argument("--end", type=float, required=True, help="结束秒（不包含）")
    _add_output(p)

    p = sub.add_parser("concat", help="拼接采样率/声道一致的音频", add_help=False)
    p.add_argument("inputs", nargs="+", help="按顺序排列的至少两个音频文件")
    _add_output(p)

    p = sub.add_parser("extract-audio", help="从真实媒体音频轨抽取 PCM WAV", add_help=False)
    p.add_argument("input", help="视频或媒体文件路径")
    _add_output(p)

    p = sub.add_parser("denoise", help="使用 ffmpeg afftdn/anlmdn/arnndn 降噪", add_help=False)
    p.add_argument("input", help="媒体/音频文件路径")
    p.add_argument("--filter", choices=("afftdn", "anlmdn", "arnndn"), default="afftdn")
    p.add_argument("--nr", type=float, default=12.0, help="afftdn 降噪量，0–97，默认 12")
    p.add_argument("--noise-floor", type=float, default=-50.0, help="afftdn nf，-80 至 -20 dB，默认 -50")
    p.add_argument("--gain-smoothing", type=int, default=0, help="afftdn gs，0–32，默认 0")
    p.add_argument("--strength", type=float, default=0.00001, help="anlmdn 强度，0.00001–10")
    p.add_argument("--patch", type=int, default=8, help="anlmdn patch，1–100")
    p.add_argument("--research", type=int, default=15, help="anlmdn research，1–100")
    p.add_argument("--smooth", type=int, choices=(0, 1), default=1, help="anlmdn 平滑模式，0/1")
    p.add_argument("--model", help="arnndn 模型文件路径；仅 arnndn 必填")
    p.add_argument("--mix", type=float, default=1.0, help="arnndn 干湿混合，-1 至 1")
    p.add_argument("--highpass-hz", type=float, help="可选高通截止频率；可能损失低频")
    _add_output(p)
    return parser


def _params(args: argparse.Namespace) -> dict[str, Any]:
    return {k: v for k, v in vars(args).items() if k != "command" and not k.startswith("_internal")}


def _check_timeout(value: float) -> common.Deadline:
    if not math.isfinite(value) or value <= 0:
        raise common.UsageError("--timeout 必须是有限正数。")
    return common.Deadline.start(value)


def _input(raw: str, ctx: dict[str, Any], *, key: str | None = None) -> Path:
    path = common.validate_input(raw)
    digest = common.hash_file(path)
    if key is None and ctx.get("input_sha256") is None:
        ctx["input_sha256"] = digest
    else:
        hashes = ctx.get("input_sha256")
        if not isinstance(hashes, dict):
            hashes = {} if hashes is None else {"input": hashes}
            ctx["input_sha256"] = hashes
        hashes[key or str(raw)] = digest
    return path


def _numpy_audio(path: Path, deadline: common.Deadline) -> tuple[Any, int, Any, Any, Any]:
    numpy, scipy_signal, soundfile = common.require_numpy_scipy_soundfile()
    audio, sample_rate = common.load_audio(path, deadline=deadline)
    return audio, sample_rate, numpy, scipy_signal, soundfile


def _output_path(args: argparse.Namespace, inputs: list[Path], name: str) -> Path:
    return common.prepare_output(input_paths=inputs, output=args.output,
                                 output_dir=args.output_dir, default_name=name,
                                 overwrite=args.overwrite)


def _write_audio_temp(path: Path, audio: Any, sample_rate: int, soundfile: Any) -> dict[str, Any]:
    suffix = path.suffix.lower()
    subtype = {".wav": "PCM_24", ".flac": "PCM_24", ".ogg": "VORBIS",
               ".aiff": "PCM_24", ".aif": "PCM_24"}.get(suffix)
    if subtype is None:
        raise common.UsageError("输出音频格式仅支持 WAV、FLAC、OGG/Vorbis、AIFF。",
                                details={"extension": suffix, "repair": "使用 .wav 输出可获得无损 PCM。"})
    try:
        soundfile.write(str(path), audio, sample_rate, subtype=subtype)
        info = soundfile.info(str(path))
    except Exception as exc:
        raise common.ProcessingError("写入或复核输出音频失败。", details={"reason": str(exc)}) from exc
    if int(info.frames) != len(audio) or int(info.samplerate) != sample_rate or int(info.channels) != audio.shape[1]:
        raise common.ReviewError("输出音频的帧数/采样率/声道与预期不一致。",
                                 details={"expected_frames": len(audio), "actual_frames": int(info.frames),
                                          "expected_sample_rate_hz": sample_rate, "actual_sample_rate_hz": int(info.samplerate),
                                          "expected_channels": audio.shape[1], "actual_channels": int(info.channels)})
    return {"container": info.format, "codec": info.subtype,
            "frames": int(info.frames), "sample_rate_hz": int(info.samplerate),
            "channels": int(info.channels), "duration_seconds": float(info.duration),
            "file_size_bytes": path.stat().st_size}


def _normalize_ffprobe(data: dict[str, Any], path: Path) -> dict[str, Any]:
    fmt = data.get("format") or {}
    streams = []
    for item in data.get("streams") or []:
        stream = {
            "index": item.get("index"), "type": item.get("codec_type"),
            "codec": item.get("codec_name"), "codec_long_name": item.get("codec_long_name"),
            "sample_rate_hz": _maybe_int(item.get("sample_rate")),
            "channels": _maybe_int(item.get("channels")), "channel_layout": item.get("channel_layout"),
            "duration_seconds": _maybe_float(item.get("duration")),
            "bitrate_bps": _maybe_int(item.get("bit_rate")),
            "width": _maybe_int(item.get("width")), "height": _maybe_int(item.get("height")),
        }
        streams.append(stream)
    duration = _maybe_float(fmt.get("duration"))
    size = path.stat().st_size
    return {
        "container": fmt.get("format_name"), "container_long_name": fmt.get("format_long_name"),
        "audio_stream_count": sum(1 for s in streams if s["type"] == "audio"),
        "streams": streams, "duration_seconds": duration,
        "bitrate_bps": _maybe_int(fmt.get("bit_rate")),
        "bitrate_bps_estimate": (int(size * 8 / duration) if duration and duration > 0 else None),
        "file_size_bytes": size, "metadata_source": "ffprobe -show_format -show_streams",
    }


def _maybe_int(value: Any) -> int | None:
    try:
        return int(value) if value not in (None, "") else None
    except (TypeError, ValueError, OverflowError):
        return None


def _maybe_float(value: Any) -> float | None:
    try:
        result = float(value) if value not in (None, "") else None
        return result if result is None or math.isfinite(result) else None
    except (TypeError, ValueError, OverflowError):
        return None


def command_env(args: argparse.Namespace, ctx: dict[str, Any]) -> tuple[dict[str, Any], int]:
    numpy_v = common.module_version("numpy")
    scipy_v = common.module_version("scipy")
    soundfile_v = common.module_version("soundfile", "soundfile")
    ff = common.ffmpeg_tools()
    ffmpeg_state = "ready" if ff["ffmpeg"]["version"] else "unavailable"
    ffprobe_state = "ready" if ff["ffprobe"]["version"] else "unavailable"
    python_cap = {"state": "ready", "version": sys.version.split()[0], "source": "current Python interpreter"}
    tools_status = {
        "python": python_cap,
        "numpy": common.package_capability("numpy", numpy_v, "检查当前 Python 环境；CLI 不会自动安装依赖。"),
        "scipy": common.package_capability("scipy", scipy_v, "检查当前 Python 环境；CLI 不会自动安装依赖。"),
        "soundfile": common.package_capability("soundfile", soundfile_v, "检查当前 Python 环境；CLI 不会自动安装依赖。"),
        "ffmpeg": {"state": ffmpeg_state, "version": ff["ffmpeg"]["version"], "source": ff["ffmpeg"]["source"],
                   "repair": None if ffmpeg_state == "ready" else "由用户提供 ffmpeg，设置 LUZZY_FFMPEG 或加入 PATH；不会自动安装。"},
        "ffprobe": {"state": ffprobe_state, "version": ff["ffprobe"]["version"], "source": ff["ffprobe"]["source"],
                    "repair": None if ffprobe_state == "ready" else "由用户提供 ffprobe，设置 LUZZY_FFPROBE 或加入 PATH；不会自动安装。"},
        "transcription_backend": {"state": "NOT_RUN", "backend": None, "model": None,
                                  "repair": "未配置受支持的本地 ASR 后端/模型；不会上传文件或自动下载模型。"},
        "tts_backend": {"state": "NOT_RUN", "backend": None, "voice": None,
                        "repair": "未配置受支持的 TTS 引擎；不会自动合成或调用云服务。"},
    }
    result = {"capabilities": tools_status,
              "environment_variables": {
                  "LUZZY_FFMPEG": {"set": bool(os.environ.get("LUZZY_FFMPEG")), "purpose": "ffmpeg executable override"},
                  "LUZZY_FFPROBE": {"set": bool(os.environ.get("LUZZY_FFPROBE")), "purpose": "ffprobe executable override"},
              },
              "auto_install": False,
              "privacy": {"transcription_upload": False, "tts_cloud_request": False}}
    return common.envelope("env", status="MEASURED", parameters={}, result=result,
                           evidence={"probe": "runtime import/version and executable discovery; no install attempted"}), common.EXIT_OK


def command_probe(args: argparse.Namespace, ctx: dict[str, Any]) -> tuple[dict[str, Any], int]:
    path = _input(args.input, ctx)
    deadline = _check_timeout(args.timeout)
    ffprobe, _ = common.resolve_program("LUZZY_FFPROBE", "ffprobe")
    warnings: list[str] = []
    if ffprobe:
        try:
            raw = common.ffprobe_json(path, deadline=deadline)
            result = _normalize_ffprobe(raw, path)
            tool_version = common.program_version(ffprobe, ["-version"])
            return common.envelope("probe", status="MEASURED", input_sha256=ctx["input_sha256"],
                                   parameters={"input": str(path), "metadata_source": "ffprobe"}, result=result,
                                   evidence={"ffprobe_version": tool_version, "method": "ffprobe reads container and stream metadata"}), common.EXIT_OK
        except common.CliError as exc:
            warnings.append("ffprobe 读取失败，尝试 soundfile 的实际音频解码器元数据；回退范围不包含视频/附加轨道。")
            try:
                result = common.soundfile_probe(path)
                result["ffprobe_failure"] = str(exc)
            except common.CliError:
                raise
    else:
        try:
            result = common.soundfile_probe(path)
        except common.CliError as soundfile_error:
            raise common.DependencyError("当前无法真实探测该容器：soundfile/libsndfile 无法读取，且未找到 ffprobe；未按扩展名推测。",
                                         details={"soundfile_error": soundfile_error.details.get("reason", str(soundfile_error)),
                                                  "repair": "由用户提供 ffprobe（LUZZY_FFPROBE 或 PATH），或将媒体转换为 soundfile 可解码的音频容器；CLI 不会自动安装。"}) from soundfile_error
    return common.envelope("probe", status="MEASURED", input_sha256=ctx["input_sha256"],
                           parameters={"input": str(path), "metadata_source": "soundfile"}, result=result,
                           evidence={"method": "soundfile/libsndfile real decoder metadata", "limitations": result.get("limitations", [])},
                           warnings=warnings), common.EXIT_OK


def command_analyze(args: argparse.Namespace, ctx: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not math.isfinite(args.segment_seconds) or args.segment_seconds <= 0 or args.segment_seconds > 60:
        raise common.UsageError("--segment-seconds 必须在 (0, 60] 范围内。")
    path = _input(args.input, ctx)
    deadline = _check_timeout(args.timeout)
    audio, sample_rate, numpy, scipy_signal, _ = _numpy_audio(path, deadline)
    result = dsp.analyze_features(audio, sample_rate, numpy, scipy_signal, args.segment_seconds)
    result["input_file"] = str(path)
    result["input_codec"] = common.soundfile_probe(path).get("codec")
    return common.envelope("analyze", status="MEASURED", input_sha256=ctx["input_sha256"],
                           parameters={"segment_seconds": args.segment_seconds}, result=result,
                           evidence={"python_packages": {"numpy": common.module_version("numpy"),
                                                         "scipy": common.module_version("scipy"),
                                                         "soundfile": common.module_version("soundfile", "soundfile")},
                                     "tempo_confidence": result["tempo"].get("confidence_0_to_1"),
                                     "key_confidence": result["key"].get("confidence_0_to_1"),
                                     "measurement_scope": "signal features only; no instrument recognition"}), common.EXIT_OK


def command_loudness(args: argparse.Namespace, ctx: dict[str, Any]) -> tuple[dict[str, Any], int]:
    path = _input(args.input, ctx)
    deadline = _check_timeout(args.timeout)
    audio, sample_rate, numpy, scipy_signal, _ = _numpy_audio(path, deadline)
    result = dsp.loudness_metrics(audio, sample_rate, numpy, scipy_signal)
    result.update({"duration_seconds": round(len(audio) / sample_rate, 6),
                   "sample_rate_hz": sample_rate, "channels": int(audio.shape[1])})
    warnings = []
    if result["integrated_lufs"] is None:
        warnings.append("输入静音或低于绝对门限；integrated LUFS 未定义。")
    if result["lra_lu"] is None:
        warnings.append("短时样本不足以计算可靠 LRA；结果为 null。")
    return common.envelope("loudness", status="MEASURED", input_sha256=ctx["input_sha256"],
                           parameters={"sample_rate_hz": sample_rate}, result=result,
                           evidence={"numpy": common.module_version("numpy"),
                                     "scipy": common.module_version("scipy"),
                                     "measurement_algorithm": result["algorithm"]["standard"],
                                     "calibration": "NOT_VERIFIED against an independent reference meter"},
                           warnings=warnings), common.EXIT_OK


def command_transcribe(args: argparse.Namespace, ctx: dict[str, Any]) -> tuple[dict[str, Any], int]:
    path = _input(args.input, ctx)
    result = {
        "performed": False, "input": str(path), "backend_requested": args.backend,
        "backend": None, "model": args.model or "NOT_CONFIGURED", "language": args.language,
        "network_required_if_invoked": args.backend == "external",
        "file_sent_to_service": False,
        "reason": "未实现/配置可执行转写后端或模型；本次不调用外部服务、不下载模型、不产生转写文本。",
        "repair": "由用户配置并验证本地 ASR 后端与模型后再扩展；当前调用保持 NOT_RUN。",
    }
    error = {"code": "backend_not_configured", "message": result["reason"]}
    return common.envelope("transcribe", status="NOT_RUN", input_sha256=ctx["input_sha256"],
                           parameters={"backend": args.backend, "model": args.model, "language": args.language},
                           result=result, evidence={"network_request": False, "file_upload": False},
                           error=error), common.EXIT_DEPENDENCY


def command_tts(args: argparse.Namespace, ctx: dict[str, Any]) -> tuple[dict[str, Any], int]:
    rate = _maybe_float(args.rate)
    if rate is None or rate <= 0 or rate > 4:
        raise common.UsageError("--rate 必须是大于 0 且不超过 4 的有限数值。")
    result = {
        "performed": False, "backend_requested": args.backend, "engine": None,
        "voice_requested": args.voice or "NOT_CONFIGURED", "model": "NOT_CONFIGURED",
        "rate_requested": rate, "format_requested": args.format,
        "network_required_if_invoked": args.backend == "external",
        "text_sent_to_service": False, "output_file": None,
        "reason": "未实现/配置可执行 TTS 引擎；没有生成语音，也没有调用云服务。",
        "repair": "由用户配置并验证本地 TTS 引擎/音色后再扩展；当前调用保持 NOT_RUN。",
    }
    return common.envelope("tts", status="NOT_RUN", parameters={"backend": args.backend,
                           "voice": args.voice, "rate": rate, "format": args.format,
                           "text_characters": len(args.text)}, result=result,
                           evidence={"network_request": False, "text_upload": False, "audition": "NOT_RUN"},
                           error={"code": "backend_not_configured", "message": result["reason"]}), common.EXIT_DEPENDENCY


def command_cut(args: argparse.Namespace, ctx: dict[str, Any]) -> tuple[dict[str, Any], int]:
    path = _input(args.input, ctx)
    deadline = _check_timeout(args.timeout)
    audio, sample_rate, numpy, _, soundfile = _numpy_audio(path, deadline)
    try:
        segment, cut_info = dsp.compute_cut(audio, sample_rate, args.start, args.end, numpy)
    except ValueError as exc:
        raise common.UsageError(str(exc), details={"duration_seconds": len(audio) / sample_rate}) from exc
    target = _output_path(args, [path], path.stem + "-cut.wav")
    with common.atomic_output(target, overwrite=args.overwrite) as staging:
        output_info = _write_audio_temp(staging, segment, sample_rate, soundfile)
        deadline.check()
        output_digest = common.hash_file(staging)
    return common.envelope("cut", status="MEASURED", input_sha256=ctx["input_sha256"],
                           parameters={"start_seconds": args.start, "end_seconds": args.end,
                                       "output": str(target), "overwrite": args.overwrite},
                           result={"output": str(target), **cut_info, "audio": output_info},
                           output_sha256=output_digest,
                           evidence={"method": "decode to float64 -> round requested boundaries to nearest sample -> PCM re-encode",
                                     "output_validation": "soundfile read-back frame/rate/channel check", "external_process_returncodes": []}), common.EXIT_OK


def command_concat(args: argparse.Namespace, ctx: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if len(args.inputs) < 2:
        raise common.UsageError("concat 至少需要两个输入文件。")
    deadline = _check_timeout(args.timeout)
    paths = [_input(raw, ctx, key=raw) for raw in args.inputs]
    numpy, _, soundfile = common.require_numpy_scipy_soundfile()
    audio_parts = []
    for path in paths:
        data, sr = common.load_audio(path, deadline=deadline)
        audio_parts.append((data, sr))
    try:
        joined, sample_rate, segments = dsp.compute_concat(audio_parts, numpy)
    except ValueError as exc:
        raise common.UsageError(str(exc)) from exc
    target = _output_path(args, paths, "concat.wav")
    with common.atomic_output(target, overwrite=args.overwrite) as staging:
        output_info = _write_audio_temp(staging, joined, sample_rate, soundfile)
        deadline.check()
        output_digest = common.hash_file(staging)
    return common.envelope("concat", status="MEASURED", input_sha256=ctx["input_sha256"],
                           parameters={"inputs": [str(p) for p in paths], "output": str(target),
                                       "overwrite": args.overwrite},
                           result={"output": str(target), "segments": segments,
                                   "frames": len(joined), "duration_seconds": len(joined) / sample_rate,
                                   "sample_rate_hz": sample_rate, "channels": int(joined.shape[1]),
                                   "audio": output_info}, output_sha256=output_digest,
                           evidence={"method": "decode to float64 -> concatenate without hidden resampling/channel conversion -> PCM re-encode",
                                     "output_validation": "soundfile read-back frame/rate/channel check", "external_process_returncodes": []}), common.EXIT_OK


def _require_ffmpeg(deadline: common.Deadline) -> tuple[str, str]:
    ffmpeg, _ = common.resolve_program("LUZZY_FFMPEG", "ffmpeg")
    ffprobe, _ = common.resolve_program("LUZZY_FFPROBE", "ffprobe")
    if not ffprobe:
        raise common.DependencyError("需要 ffprobe 才能确认真实媒体音频轨；此命令返回 NOT_RUN。",
                                     details={"repair": "由用户提供 ffprobe 并设置 LUZZY_FFPROBE 或 PATH；不按扩展名猜测、不自动安装。"})
    if not ffmpeg:
        raise common.DependencyError("需要 ffmpeg 才能处理媒体音频轨；此命令返回 NOT_RUN。",
                                     details={"repair": "由用户提供 ffmpeg 并设置 LUZZY_FFMPEG 或 PATH；不自动安装。"})
    return ffmpeg, ffprobe


def _verify_wav(path: Path, expected_sr: int | None = None) -> dict[str, Any]:
    _, _, sf = common.require_numpy_scipy_soundfile()
    try:
        info = sf.info(str(path))
    except Exception as exc:
        raise common.ReviewError("输出 WAV 无法由 soundfile 回读验证。", details={"reason": str(exc)}) from exc
    if info.frames <= 0 or info.channels <= 0 or info.samplerate <= 0:
        raise common.ReviewError("输出 WAV 缺少有效帧/声道/采样率。")
    if expected_sr and info.samplerate != expected_sr:
        raise common.ReviewError("输出采样率与输入音轨不一致；未接受隐式重采样。",
                                 details={"expected_sample_rate_hz": expected_sr, "actual_sample_rate_hz": info.samplerate})
    return {"container": info.format, "codec": info.subtype, "frames": int(info.frames),
            "sample_rate_hz": int(info.samplerate), "channels": int(info.channels),
            "duration_seconds": float(info.duration), "file_size_bytes": path.stat().st_size}


def command_extract_audio(args: argparse.Namespace, ctx: dict[str, Any]) -> tuple[dict[str, Any], int]:
    path = _input(args.input, ctx)
    deadline = _check_timeout(args.timeout)
    ffmpeg, ffprobe = _require_ffmpeg(deadline)
    raw = common.ffprobe_json(path, deadline=deadline)
    streams = raw.get("streams") or []
    audio_streams = [s for s in streams if s.get("codec_type") == "audio"]
    if not audio_streams:
        raise common.UsageError("ffprobe 确认输入容器中没有音频轨；未创建输出。",
                                details={"stream_count": len(streams)})
    stream = audio_streams[0]
    stream_index = _maybe_int(stream.get("index"))
    if stream_index is None:
        raise common.ReviewError("ffprobe 音频轨缺少真实 stream index。")
    target = _output_path(args, [path], path.stem + "-audio.wav")
    if target.suffix.lower() != ".wav":
        raise common.UsageError("extract-audio 的输出必须是 .wav PCM 文件。")
    with common.atomic_output(target, overwrite=args.overwrite) as staging:
        common.run_process(ffmpeg, ["-nostdin", "-y", "-hide_banner", "-v", "error", "-i", str(path),
                                    "-map", f"0:{stream_index}", "-vn", "-c:a", "pcm_s24le", str(staging)],
                           deadline=deadline, purpose="ffmpeg extract-audio")
        output_info = _verify_wav(staging, _maybe_int(stream.get("sample_rate")))
        output_digest = common.hash_file(staging)
    return common.envelope("extract-audio", status="MEASURED", input_sha256=ctx["input_sha256"],
                           parameters={"input": str(path), "output": str(target), "audio_stream_index": stream_index,
                                       "overwrite": args.overwrite},
                           result={"output": str(target), "selected_stream": {"index": stream_index,
                                   "codec": stream.get("codec_name"), "sample_rate_hz": _maybe_int(stream.get("sample_rate")),
                                   "channels": _maybe_int(stream.get("channels"))},
                                   "audio": output_info, "resampling": "none requested; output verified against reported source sample rate"},
                           output_sha256=output_digest,
                           evidence={"ffprobe_version": common.program_version(ffprobe, ["-version"]),
                                     "ffmpeg_version": common.program_version(ffmpeg, ["-version"]),
                                     "external_process_returncodes": [0], "output_validation": "WAV read-back by soundfile"}), common.EXIT_OK


DENOISE_SCHEMAS = {
    "afftdn": {"nr": {"type": "float", "min": 0, "max": 97, "default": 12},
               "noise_floor_db": {"type": "float", "min": -80, "max": -20, "default": -50},
               "gain_smoothing": {"type": "integer", "min": 0, "max": 32, "default": 0}},
    "anlmdn": {"strength": {"type": "float", "min": 0.00001, "max": 10, "default": 0.00001},
               "patch": {"type": "integer", "min": 1, "max": 100, "default": 8},
               "research": {"type": "integer", "min": 1, "max": 100, "default": 15},
               "smooth": {"type": "integer", "allowed": [0, 1], "default": 1}},
    "arnndn": {"model": {"type": "file path", "required": True, "description": "RNNoise model required; model is not bundled or downloaded"},
               "mix": {"type": "float", "min": -1, "max": 1, "default": 1}},
}


def _denoise_filter(args: argparse.Namespace) -> tuple[str, list[str]]:
    warnings = []
    if args.filter == "afftdn":
        if not (0 <= args.nr <= 97 and math.isfinite(args.nr)):
            raise common.UsageError("afftdn --nr 必须在 0–97。")
        if not (-80 <= args.noise_floor <= -20 and math.isfinite(args.noise_floor)):
            raise common.UsageError("afftdn --noise-floor 必须在 -80 至 -20 dB。")
        if not (0 <= args.gain_smoothing <= 32):
            raise common.UsageError("afftdn --gain-smoothing 必须在 0–32。")
        parts = [f"afftdn=nr={args.nr:g}:nf={args.noise_floor:g}:gs={args.gain_smoothing}"]
    elif args.filter == "anlmdn":
        if not (0.00001 <= args.strength <= 10 and math.isfinite(args.strength)):
            raise common.UsageError("anlmdn --strength 必须在 0.00001–10。")
        if not (1 <= args.patch <= 100 and 1 <= args.research <= 100):
            raise common.UsageError("anlmdn --patch/--research 必须在 1–100。")
        parts = [f"anlmdn=s={args.strength:g}:p={args.patch}:r={args.research}:m={args.smooth}"]
    else:
        if not (math.isfinite(args.mix) and -1 <= args.mix <= 1):
            raise common.UsageError("arnndn --mix 必须在 -1 至 1。")
        if not args.model:
            raise common.UsageError("arnndn 必须用 --model 指定 RNNoise 模型文件。")
        model = common.validate_input(args.model)
        escaped_model = str(model).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
        parts = [f"arnndn=m='{escaped_model}':mix={args.mix:g}"]
    if args.highpass_hz is not None:
        if not math.isfinite(args.highpass_hz) or args.highpass_hz <= 0 or args.highpass_hz >= 20000:
            raise common.UsageError("--highpass-hz 必须在 0–20000 Hz 内。")
        parts.append(f"highpass=f={args.highpass_hz:g}")
        if args.highpass_hz > 20:
            warnings.append(f"显式 high-pass 截止频率为 {args.highpass_hz:g} Hz；其下方低频会被衰减，低频损失风险已提示。")
    return ",".join(parts), warnings


def _loudness_from_temp(path: Path, deadline: common.Deadline) -> dict[str, Any]:
    audio, sample_rate = common.load_audio(path, deadline=deadline)
    numpy, scipy_signal, _ = common.require_numpy_scipy_soundfile()
    return dsp.loudness_metrics(audio, sample_rate, numpy, scipy_signal)


def command_denoise(args: argparse.Namespace, ctx: dict[str, Any]) -> tuple[dict[str, Any], int]:
    path = _input(args.input, ctx)
    deadline = _check_timeout(args.timeout)
    filter_text, warnings = _denoise_filter(args)
    ffmpeg, ffprobe = _require_ffmpeg(deadline)
    raw = common.ffprobe_json(path, deadline=deadline)
    streams = [s for s in (raw.get("streams") or []) if s.get("codec_type") == "audio"]
    if not streams:
        raise common.UsageError("ffprobe 确认输入中没有音频轨；未创建输出。")
    expected_sr = _maybe_int(streams[0].get("sample_rate"))
    target = _output_path(args, [path], path.stem + "-denoised.wav")
    if target.suffix.lower() != ".wav":
        raise common.UsageError("denoise 的输出必须是 .wav PCM 文件。")
    with common.temporary_directory(prefix="luzzy-audio-denoise-") as work:
        before_path = work / "before.wav"
        common.run_process(ffmpeg, ["-nostdin", "-y", "-hide_banner", "-v", "error", "-i", str(path),
                                    "-map", "0:a:0", "-vn", "-c:a", "pcm_s24le", str(before_path)],
                           deadline=deadline, purpose="ffmpeg decode for loudness evidence")
        before_loudness = _loudness_from_temp(before_path, deadline)
        with common.atomic_output(target, overwrite=args.overwrite) as staging:
            common.run_process(ffmpeg, ["-nostdin", "-y", "-hide_banner", "-v", "error", "-i", str(path),
                                        "-map", "0:a:0", "-vn", "-af", filter_text,
                                        "-c:a", "pcm_s24le", str(staging)],
                               deadline=deadline, purpose="ffmpeg denoise")
            audio_info = _verify_wav(staging, expected_sr)
            after_loudness = _loudness_from_temp(staging, deadline)
            output_digest = common.hash_file(staging)
    warnings.append("音频降噪处理成功仅证明文件已处理并可解码；没有试听/A-B证据，不表示主观听感改善。")
    result = {"output": str(target), "filter": args.filter, "filter_parameters": filter_text,
              "parameter_schema": DENOISE_SCHEMAS[args.filter], "audio": audio_info,
              "before_loudness": before_loudness, "after_loudness": after_loudness,
              "subjective_quality": "NOT_VERIFIED", "highpass_hz": args.highpass_hz}
    return common.envelope("denoise", status="MEASURED", input_sha256=ctx["input_sha256"],
                           parameters={"filter": args.filter, "filter_text": filter_text,
                                       "output": str(target), "overwrite": args.overwrite},
                           result=result, output_sha256=output_digest,
                           evidence={"ffprobe_version": common.program_version(ffprobe, ["-version"]),
                                     "ffmpeg_version": common.program_version(ffmpeg, ["-version"]),
                                     "external_process_returncodes": [0, 0],
                                     "before_after_loudness": "same scipy.signal BS.1770-4-style implementation; no reference-meter calibration",
                                     "output_validation": "PCM WAV read-back by soundfile"}, warnings=warnings), common.EXIT_OK


HANDLERS = {
    "env": command_env, "probe": command_probe, "analyze": command_analyze,
    "loudness": command_loudness, "transcribe": command_transcribe, "tts": command_tts,
    "cut": command_cut, "concat": command_concat, "extract-audio": command_extract_audio,
    "denoise": command_denoise,
}


def _help_payload(parser: JsonArgumentParser, argv: list[str]) -> int:
    command = next((token for token in argv if token in COMMANDS), None)
    if command:
        for action in parser._actions:
            if isinstance(action, argparse._SubParsersAction) and command in action.choices:
                help_text = action.choices[command].format_help()
                break
        else:
            help_text = parser.format_help()
    else:
        help_text = parser.format_help()
    return common.emit(common.envelope(command or "help", status="MEASURED",
                                        result={"help": help_text}, evidence={"operation": "help only"}))


def main(argv: list[str] | None = None) -> int:
    actual = list(sys.argv[1:] if argv is None else argv)
    parser = build_parser()
    if "--version" in actual or "-V" in actual:
        return common.emit(common.envelope("version", status="MEASURED",
                                           result={"version": common.VERSION}, evidence={"operation": "version only"}))
    if "--help" in actual or "-h" in actual:
        return _help_payload(parser, actual)
    command = next((token for token in actual if token in COMMANDS), "cli")
    context: dict[str, Any] = {}
    try:
        args = parser.parse_args(actual)
        if not args.command:
            raise common.UsageError("必须指定一个子命令。", details={"commands": list(COMMANDS)})
        command = args.command
        context["parameters"] = _params(args)
        if command != "env" and getattr(args, "timeout", None) is not None:
            _check_timeout(args.timeout)
        payload, exit_code = HANDLERS[command](args, context)
        return common.emit(payload, exit_code=exit_code)
    except common.CliError as exc:
        payload = common.error_envelope(command, exc, input_sha256=context.get("input_sha256"),
                                        parameters=context.get("parameters", {}))
        return common.emit(payload, exit_code=exc.exit_code)
    except KeyboardInterrupt:
        exc = common.CancelledError()
        return common.emit(common.error_envelope(command, exc, input_sha256=context.get("input_sha256"),
                                                  parameters=context.get("parameters", {})), exit_code=exc.exit_code)
    except Exception as exc:
        error = common.ProcessingError("未预期的处理错误。", details={"exception_type": type(exc).__name__, "reason": str(exc)})
        return common.emit(common.error_envelope(command, error, input_sha256=context.get("input_sha256"),
                                                  parameters=context.get("parameters", {})), exit_code=error.exit_code)


if __name__ == "__main__":
    raise SystemExit(main())
