#!/usr/bin/env python3
"""Real end-to-end tests for scripts/audio/audio_cli.py.

All audio fixtures are generated in-memory at run time with numpy + soundfile;
no binary fixture is stored in the repository. Every generated file lives under
the --work-dir directory (system temp directory when omitted).

    python scripts/audio/tests/test_audio_cli.py --work-dir <temporary-directory>
"""
from __future__ import annotations

import ast
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLI_DIR = HERE.parent
CLI = CLI_DIR / "audio_cli.py"
SOURCES = ("audio_cli.py", "common.py", "dsp.py")

EXPECTED_COMMANDS = ("env", "probe", "analyze", "loudness", "transcribe", "tts",
                     "cut", "concat", "extract-audio", "denoise")
ENVELOPE_KEYS = {"schema", "command", "status", "tool_version", "input_sha256",
                 "parameters", "result", "output_sha256", "evidence", "warnings", "error"}

WORK = Path(tempfile.mkdtemp(prefix="luzzy-audio-cli-tests-"))
FIX = WORK / "fixtures"
OUT = WORK / "out"
COMMAND_LOG: list[dict[str, object]] = []


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def make_fixtures() -> dict[str, Path]:
    import numpy as np
    import soundfile as sf

    FIX.mkdir(parents=True, exist_ok=True)
    # Repeated runs must start from an empty output set: the CLI intentionally
    # refuses to overwrite an existing output without --overwrite.
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)
    paths: dict[str, Path] = {}
    sr = 48000

    t = np.arange(3 * sr, dtype=np.float64) / sr
    sine = 0.5 * np.sin(2.0 * np.pi * 1000.0 * t)
    p = FIX / "sine_1k.wav"
    sf.write(str(p), sine, sr, subtype="PCM_16")
    paths["sine"] = p

    p = FIX / "sine_025.wav"
    sf.write(str(p), 0.25 * np.sin(2.0 * np.pi * 1000.0 * t), sr, subtype="PCM_16")
    paths["sine_025"] = p

    p = FIX / "dual_mono.wav"
    sf.write(str(p), np.column_stack([sine, sine]), sr, subtype="PCM_16")
    paths["dual_mono"] = p

    p = FIX / "silence.wav"
    sf.write(str(p), np.zeros(int(1.5 * sr), dtype=np.float64), sr, subtype="PCM_16")
    paths["silence"] = p

    rng = np.random.default_rng(20261113)
    p = FIX / "noise.wav"
    sf.write(str(p), 0.2 * rng.standard_normal((2 * sr, 2)), sr, subtype="PCM_16")
    paths["noise"] = p

    t1 = np.arange(sr, dtype=np.float64) / sr
    tone = 0.5 * np.sin(2.0 * np.pi * 440.0 * t1)
    p = FIX / "antiphase.wav"
    sf.write(str(p), np.column_stack([tone, -tone]), sr, subtype="PCM_16")
    paths["antiphase"] = p

    sr2 = 44100
    p = FIX / "tone_44100.wav"
    t2 = np.arange(sr2, dtype=np.float64) / sr2
    sf.write(str(p), 0.4 * np.sin(2.0 * np.pi * 880.0 * t2), sr2, subtype="PCM_16")
    paths["tone_44100"] = p

    p = FIX / "beats_120bpm.wav"
    beats = np.zeros(4 * sr2, dtype=np.float64)
    for k in range(8):
        start = int(round(k * 0.5 * sr2))
        length = int(round(0.02 * sr2))
        env = np.exp(-np.arange(length, dtype=np.float64) / (0.004 * sr2))
        tt = np.arange(length, dtype=np.float64) / sr2
        beats[start:start + length] += 0.8 * env * np.sin(2.0 * np.pi * 1000.0 * tt)
    sf.write(str(p), beats, sr2, subtype="PCM_16")
    paths["beats"] = p

    p = FIX / "中文 空格 音频.wav"
    shutil.copyfile(paths["sine"], p)
    paths["chinese"] = p

    p = FIX / "fake_video.mp4"
    p.write_bytes(bytes((0, 0, 0, 24)) + b"ftypmp42" + bytes((i * 37 + 11) % 256 for i in range(4096)))
    paths["fake_video"] = p
    return paths


def run_cli(*args: object, timeout: int = 300) -> tuple[int, dict, str, str]:
    argv = [sys.executable, str(CLI), *(str(a) for a in args)]
    proc = subprocess.run(argv, cwd=str(CLI_DIR), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=timeout)
    raw = proc.stdout.decode("utf-8")
    lines = [line for line in raw.splitlines() if line.strip()]
    if len(lines) != 1:
        raise AssertionError("CLI stdout 不是单条 JSON: %r / stderr=%r" % (raw[:2000], proc.stderr[:500]))
    payload = json.loads(lines[0])
    stderr = proc.stderr.decode("utf-8", "replace")
    COMMAND_LOG.append({"args": [str(a) for a in args], "exit": proc.returncode,
                        "status": payload.get("status"), "command": payload.get("command")})
    print("EVIDENCE " + json.dumps({"argv": [str(a) for a in args], "exit": proc.returncode,
                                    "status": payload.get("status"), "error": (payload.get("error") or {}).get("code")},
                                   ensure_ascii=False))
    return proc.returncode, payload, stderr, raw


class AudioCliTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.files = make_fixtures()

    def assert_envelope(self, payload: dict, command: str, exit_code: int, status: str) -> None:
        self.assertEqual(set(payload), ENVELOPE_KEYS, "JSON 包络字段集合不符")
        self.assertEqual(payload["schema"], "luzzy.audio-cli/v1")
        self.assertEqual(payload["command"], command)
        self.assertEqual(payload["status"], status)
        self.assertEqual(payload["evidence"].get("cli_exit_code"), exit_code)
        self.assertEqual(payload["tool_version"], "0.1.0")
        self.assertIsInstance(payload["warnings"], list)
        if status == "NOT_RUN":
            self.assertIsInstance(payload["error"], dict)
            self.assertTrue(payload["error"].get("code"))

    def test_00_source_compiles_and_is_portable(self) -> None:
        for name in SOURCES:
            source = (CLI_DIR / name).read_text(encoding="utf-8")
            compile(source, str(CLI_DIR / name), "exec")
            for machine_path in (os.sep.join(("D:", ".Luzzy")),
                                 os.sep.join(("C:", "Users", "Administrator"))):
                self.assertNotIn(machine_path, source, name + " 含本机绝对路径")
            self.assertNotIn("\u200b", source, name + " 含零宽字符")
        tree = ast.parse((CLI_DIR / "audio_cli.py").read_text(encoding="utf-8"))
        found = {}
        for node in tree.body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id in ("COMMANDS", "HANDLERS"):
                        found[target.id] = node.value
        self.assertIn("COMMANDS", found)
        self.assertEqual(ast.literal_eval(found["COMMANDS"]), EXPECTED_COMMANDS)
        self.assertEqual(tuple(k.value for k in found["HANDLERS"].keys), EXPECTED_COMMANDS)
        print("EVIDENCE " + json.dumps({"compile": list(SOURCES), "commands": list(EXPECTED_COMMANDS),
                                        "machine_paths": 0, "zero_width_chars": 0}, ensure_ascii=False))

    def test_01_version_and_help_are_single_json(self) -> None:
        for flag in ("--version", "--help"):
            proc = subprocess.run([sys.executable, str(CLI), flag], cwd=str(CLI_DIR),
                                  capture_output=True, timeout=120)
            raw = proc.stdout.decode("utf-8")
            self.assertEqual(proc.returncode, 0, raw + proc.stderr.decode("utf-8", "replace"))
            self.assertEqual(len([l for l in raw.splitlines() if l.strip()]), 1, raw[:500])
            payload = json.loads(raw.strip())
            self.assertEqual(set(payload), ENVELOPE_KEYS)
            self.assertEqual(payload["evidence"]["cli_exit_code"], 0)
            self.assertEqual(payload["status"], "MEASURED")
            COMMAND_LOG.append({"args": [flag], "exit": 0, "status": "MEASURED", "command": payload["command"]})
            print("EVIDENCE " + json.dumps({"argv": [flag], "exit": 0, "command": payload["command"]}))

    def test_02_env(self) -> None:
        code, payload, _, _ = run_cli("env")
        self.assert_envelope(payload, "env", 0, "MEASURED")
        caps = payload["result"]["capabilities"]
        self.assertEqual(set(caps), {"python", "numpy", "scipy", "soundfile", "ffmpeg", "ffprobe",
                                     "transcription_backend", "tts_backend"})
        for name in ("numpy", "scipy", "soundfile"):
            self.assertEqual(caps[name]["state"], "ready", name)
            self.assertTrue(caps[name]["version"], name)
        self.assertFalse(payload["result"]["auto_install"])
        self.assertEqual(set(payload["result"]["environment_variables"]), {"LUZZY_FFMPEG", "LUZZY_FFPROBE"})
        self.assertFalse(payload["result"]["privacy"]["transcription_upload"])
        self.assertFalse(payload["result"]["privacy"]["tts_cloud_request"])
        print("EVIDENCE " + json.dumps({"python": caps["python"]["version"], "numpy": caps["numpy"]["version"],
                                        "scipy": caps["scipy"]["version"], "soundfile": caps["soundfile"]["version"],
                                        "ffmpeg": caps["ffmpeg"]["state"], "ffprobe": caps["ffprobe"]["state"],
                                        "transcription_backend": caps["transcription_backend"]["state"],
                                        "tts_backend": caps["tts_backend"]["state"]}, ensure_ascii=False))

    def test_03_probe_wav(self) -> None:
        path = self.files["sine"]
        code, payload, _, _ = run_cli("probe", path)
        self.assert_envelope(payload, "probe", 0, "MEASURED")
        self.assertEqual(payload["input_sha256"], sha256(path))
        result = payload["result"]
        self.assertEqual(result["sample_rate_hz"], 48000)
        self.assertEqual(result["channels"], 1)
        self.assertAlmostEqual(result["duration_seconds"], 3.0, places=6)
        self.assertEqual(result["streams"][0]["frames"], 144000)
        self.assertEqual(result["audio_stream_count"], 1)
        self.assertIn("soundfile", result["metadata_source"])
        print("EVIDENCE " + json.dumps({"sample_rate_hz": result["sample_rate_hz"], "channels": result["channels"],
                                        "duration_seconds": result["duration_seconds"],
                                        "codec": result["codec"], "frames": result["streams"][0]["frames"],
                                        "input_sha256": payload["input_sha256"]}, ensure_ascii=False))

    def test_04_probe_unicode_path(self) -> None:
        path = self.files["chinese"]
        code, payload, _, _ = run_cli("probe", path)
        self.assert_envelope(payload, "probe", 0, "MEASURED")
        self.assertEqual(payload["result"]["sample_rate_hz"], 48000)
        self.assertIn("中文", payload["parameters"]["input"])

    def test_05_probe_unreadable_container_is_not_run(self) -> None:
        path = self.files["fake_video"]
        code, payload, _, _ = run_cli("probe", path)
        self.assert_envelope(payload, "probe", 3, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "dependency_unavailable")
        self.assertIsNone(payload["result"])
        self.assertEqual(payload["output_sha256"], None)

    def test_06_analyze_sine(self) -> None:
        path = self.files["sine"]
        code, payload, _, _ = run_cli("analyze", path, "--segment-seconds", 0.5)
        self.assert_envelope(payload, "analyze", 0, "MEASURED")
        result = payload["result"]
        self.assertEqual(result["duration_seconds"], 3.0)
        self.assertEqual(result["sample_rate_hz"], 48000)
        self.assertEqual(result["channels"], 1)
        self.assertEqual(len(result["segments"]), 6)
        self.assertAlmostEqual(result["spectral"]["centroid_hz_mean"], 1000.0, delta=200.0)
        self.assertIn(result["key"]["status"], ("MEASURED_ESTIMATE", "NOT_VERIFIED"))
        self.assertIn(result["tempo"]["status"], ("MEASURED", "NOT_VERIFIED"))
        self.assertIn("does NOT identify instruments", result["disclaimer"])
        print("EVIDENCE " + json.dumps({"centroid_hz_mean": result["spectral"]["centroid_hz_mean"],
                                        "segments": len(result["segments"]), "tempo": result["tempo"],
                                        "key": result["key"]}, ensure_ascii=False))

    def test_07_analyze_beats(self) -> None:
        path = self.files["beats"]
        code, payload, _, _ = run_cli("analyze", path)
        self.assert_envelope(payload, "analyze", 0, "MEASURED")
        tempo = payload["result"]["tempo"]
        self.assertIsNotNone(tempo["bpm"])
        self.assertGreaterEqual(tempo["bpm"], 55.0)
        self.assertLessEqual(tempo["bpm"], 200.0)
        self.assertIn("Autocorrelation tempo estimate only", " ".join(tempo["caveats"]))
        print("EVIDENCE " + json.dumps({"beats_tempo": tempo}, ensure_ascii=False))

    def test_08_loudness_sine(self) -> None:
        path = self.files["sine"]
        code, payload, _, raw = run_cli("loudness", path)
        self.assert_envelope(payload, "loudness", 0, "MEASURED")
        result = payload["result"]
        self.assertNotIn("NaN", raw)
        self.assertNotIn("Infinity", raw)
        self.assertTrue(math.isfinite(result["integrated_lufs"]))
        self.assertLess(result["integrated_lufs"], 0.0)
        self.assertAlmostEqual(result["sample_peak_dbfs"], -6.0206, delta=0.05)
        self.assertAlmostEqual(result["true_peak_dbtp"], -6.0206, delta=0.15)
        self.assertAlmostEqual(result["rms_dbfs_unweighted"], -9.0309, delta=0.05)
        self.assertEqual(result["gating"]["absolute_gate_lufs"], -70.0)
        self.assertEqual(result["gating"]["relative_gate_lu"], -10.0)
        self.assertEqual(result["gating"]["block_seconds"], 0.4)
        self.assertEqual(result["algorithm"]["lufs_offset_db"], -0.691)
        self.assertNotAlmostEqual(result["sample_peak_dbfs"], result["integrated_lufs"], delta=0.5)
        self.assertIn("BS.1770-4", result["algorithm"]["standard"])
        print("EVIDENCE " + json.dumps({"integrated_lufs": result["integrated_lufs"],
                                        "shortterm_lufs": result["shortterm_lufs"],
                                        "lra_lu": result["lra_lu"],
                                        "momentary_lufs_max": result["momentary_lufs_max"],
                                        "true_peak_dbtp": result["true_peak_dbtp"],
                                        "sample_peak_dbfs": result["sample_peak_dbfs"],
                                        "rms_dbfs_unweighted": result["rms_dbfs_unweighted"],
                                        "gating": result["gating"]}, ensure_ascii=False))

    def _loudness(self, key: str) -> dict:
        code, payload, _, _ = run_cli("loudness", self.files[key])
        self.assert_envelope(payload, "loudness", 0, "MEASURED")
        return payload["result"]

    def test_09_loudness_amplitude_and_channel_consistency(self) -> None:
        loud = self._loudness("sine")
        quiet = self._loudness("sine_025")
        dual = self._loudness("dual_mono")
        d_amp = loud["integrated_lufs"] - quiet["integrated_lufs"]
        d_ch = dual["integrated_lufs"] - loud["integrated_lufs"]
        self.assertAlmostEqual(d_amp, 6.0206, delta=0.2)
        self.assertAlmostEqual(d_ch, 3.0103, delta=0.2)
        print("EVIDENCE " + json.dumps({"amplitude_halved_delta_lu": round(d_amp, 4),
                                        "expected_delta_lu": 6.0206,
                                        "stereo_doubling_delta_lu": round(d_ch, 4),
                                        "expected_stereo_delta_lu": 3.0103}, ensure_ascii=False))

    def test_10_loudness_silence_has_no_nan(self) -> None:
        path = self.files["silence"]
        code, payload, _, raw = run_cli("loudness", path)
        self.assert_envelope(payload, "loudness", 0, "MEASURED")
        result = payload["result"]
        self.assertIsNone(result["integrated_lufs"])
        self.assertIsNone(result["momentary_lufs_max"])
        self.assertIsNone(result["sample_peak_dbfs"])
        self.assertIsNone(result["shortterm_lufs"]["max"])
        self.assertTrue(payload["warnings"])
        self.assertNotIn("NaN", raw)
        self.assertNotIn("Infinity", raw)

    def test_11_transcribe_not_run(self) -> None:
        path = self.files["sine"]
        code, payload, _, _ = run_cli("transcribe", path, "--backend", "local", "--language", "zh")
        self.assert_envelope(payload, "transcribe", 3, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "backend_not_configured")
        result = payload["result"]
        self.assertFalse(result["performed"])
        self.assertFalse(result["file_sent_to_service"])
        self.assertFalse(payload["evidence"]["network_request"])
        self.assertFalse(payload["evidence"]["file_upload"])
        self.assertIsNone(result["backend"])

    def test_12_tts_not_run(self) -> None:
        code, payload, _, _ = run_cli("tts", "测试文本", "--backend", "local", "--rate", "1.0")
        self.assert_envelope(payload, "tts", 3, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "backend_not_configured")
        result = payload["result"]
        self.assertFalse(result["performed"])
        self.assertFalse(result["text_sent_to_service"])
        self.assertFalse(payload["evidence"]["network_request"])
        self.assertIsNone(result["output_file"])
        self.assertEqual(payload["parameters"]["text_characters"], 4)

    def test_13_cut_sample_accurate_and_readback(self) -> None:
        import soundfile as sf
        path = self.files["sine"]
        target = OUT / "cut.wav"
        code, payload, _, _ = run_cli("cut", path, "--start", 0.5, "--end", 1.5, "--output", target)
        self.assert_envelope(payload, "cut", 0, "MEASURED")
        result = payload["result"]
        self.assertEqual(result["start_sample"], 24000)
        self.assertEqual(result["end_sample_exclusive"], 72000)
        self.assertEqual(result["output_frames"], 48000)
        self.assertEqual(result["output_duration_seconds"], 1.0)
        self.assertTrue(result["sample_accurate"])
        self.assertEqual(result["audio"]["codec"], "PCM_24")
        self.assertEqual(payload["input_sha256"], sha256(path))
        self.assertEqual(payload["output_sha256"], sha256(target))
        info = sf.info(str(target))
        self.assertEqual(info.frames, 48000)
        self.assertEqual(info.samplerate, 48000)
        self.assertEqual(info.channels, 1)
        self.assertEqual(info.subtype, "PCM_24")
        data, sr = sf.read(str(target), dtype="float64", always_2d=True)
        self.assertEqual((len(data), sr, data.shape[1]), (48000, 48000, 1))
        self.assertTrue(max(abs(data[:, 0])) > 0.4)
        leftovers = [p.name for p in OUT.iterdir() if p.name.startswith(".")]
        self.assertEqual(leftovers, [], "原子提交后残留临时文件: %r" % leftovers)
        print("EVIDENCE " + json.dumps({"start_sample": result["start_sample"],
                                        "end_sample_exclusive": result["end_sample_exclusive"],
                                        "output_frames": result["output_frames"],
                                        "readback_frames": info.frames, "readback_subtype": info.subtype,
                                        "output_sha256": payload["output_sha256"],
                                        "temp_leftovers": leftovers}, ensure_ascii=False))

    def test_14_cut_invalid_range(self) -> None:
        code, payload, _, _ = run_cli("cut", self.files["sine"], "--start", 2.5, "--end", 4.0)
        self.assert_envelope(payload, "cut", 2, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "invalid_input")

    def test_15_cut_overwrite_and_input_protection(self) -> None:
        path = self.files["sine"]
        before = sha256(path)
        target = OUT / "guarded.wav"
        code, payload, _, _ = run_cli("cut", path, "--start", 0, "--end", 1, "--output", target)
        self.assert_envelope(payload, "cut", 0, "MEASURED")
        digest = sha256(target)
        code, payload, _, _ = run_cli("cut", path, "--start", 0, "--end", 1, "--output", target)
        self.assert_envelope(payload, "cut", 2, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "invalid_input")
        self.assertEqual(sha256(target), digest, "拒绝覆盖时原文件被改动")
        code, payload, _, _ = run_cli("cut", path, "--start", 0, "--end", 1, "--output", target, "--overwrite")
        self.assert_envelope(payload, "cut", 0, "MEASURED")
        code, payload, _, _ = run_cli("cut", path, "--start", 0, "--end", 1, "--output", path, "--overwrite")
        self.assert_envelope(payload, "cut", 2, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "invalid_input")
        self.assertEqual(sha256(path), before, "输入文件被覆盖")
        code, payload, _, _ = run_cli("cut", path, "--start", 0, "--end", 1,
                                      "--output", OUT / "both.wav", "--output-dir", OUT)
        self.assert_envelope(payload, "cut", 2, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "invalid_input")

    def test_16_concat(self) -> None:
        import soundfile as sf
        a, b = self.files["sine"], self.files["silence"]
        target = OUT / "concat.wav"
        code, payload, _, _ = run_cli("concat", a, b, "--output", target)
        self.assert_envelope(payload, "concat", 0, "MEASURED")
        result = payload["result"]
        self.assertEqual(result["frames"], 216000)
        self.assertEqual(result["duration_seconds"], 4.5)
        self.assertEqual(result["sample_rate_hz"], 48000)
        self.assertEqual(result["channels"], 1)
        self.assertEqual(len(result["segments"]), 2)
        self.assertEqual(result["segments"][0]["frames"], 144000)
        self.assertEqual(result["segments"][1]["start_sample"], 144000)
        self.assertEqual(payload["input_sha256"], {str(a.resolve()): sha256(a), str(b.resolve()): sha256(b)})
        self.assertEqual(payload["output_sha256"], sha256(target))
        info = sf.info(str(target))
        self.assertEqual((info.frames, info.samplerate, info.channels, info.subtype),
                         (216000, 48000, 1, "PCM_24"))
        print("EVIDENCE " + json.dumps({"frames": result["frames"], "duration_seconds": result["duration_seconds"],
                                        "segments": result["segments"], "readback_frames": info.frames,
                                        "output_sha256": payload["output_sha256"]}, ensure_ascii=False))

    def test_17_concat_rejects_rate_and_channel_mismatch(self) -> None:
        code, payload, _, _ = run_cli("concat", self.files["sine"], self.files["tone_44100"])
        self.assert_envelope(payload, "concat", 2, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "invalid_input")
        self.assertIn("resampling is NOT silently applied", payload["error"]["message"])
        code, payload, _, _ = run_cli("concat", self.files["sine"], self.files["noise"])
        self.assert_envelope(payload, "concat", 2, "NOT_RUN")
        self.assertIn("channel conversion is NOT silently applied", payload["error"]["message"])

    def test_18_extract_audio_not_run_without_ffmpeg(self) -> None:
        target = OUT / "extracted.wav"
        code, payload, _, _ = run_cli("extract-audio", self.files["fake_video"], "--output", target)
        self.assert_envelope(payload, "extract-audio", 3, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "dependency_unavailable")
        self.assertFalse(target.exists(), "NOT_RUN 却创建了输出文件")

    def test_19_denoise_not_run_without_ffmpeg(self) -> None:
        target = OUT / "denoised.wav"
        code, payload, _, _ = run_cli("denoise", self.files["sine"], "--output", target)
        self.assert_envelope(payload, "denoise", 3, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "dependency_unavailable")
        self.assertFalse(target.exists(), "NOT_RUN 却创建了输出文件")

    def test_20_denoise_arnndn_requires_model(self) -> None:
        code, payload, _, _ = run_cli("denoise", self.files["sine"], "--filter", "arnndn")
        self.assert_envelope(payload, "denoise", 2, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "invalid_input")
        self.assertIn("--model", payload["error"]["message"])

    def test_21_unknown_command_and_missing_input(self) -> None:
        code, payload, _, _ = run_cli("not-a-command")
        self.assert_envelope(payload, "cli", 2, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "invalid_input")
        code, payload, _, _ = run_cli("probe", FIX / "does-not-exist.wav")
        self.assert_envelope(payload, "probe", 2, "NOT_RUN")
        self.assertEqual(payload["error"]["code"], "invalid_input")


def tearDownModule() -> None:
    print("EVIDENCE_SUMMARY " + json.dumps({"work_dir": str(WORK), "command_calls": len(COMMAND_LOG),
                                            "log": COMMAND_LOG}, ensure_ascii=False))


if __name__ == "__main__":
    argv = list(sys.argv)
    if "--work-dir" in argv:
        index = argv.index("--work-dir")
        if index + 1 >= len(argv):
            raise SystemExit("--work-dir 需要一个目录参数")
        WORK = Path(argv[index + 1]).expanduser().resolve(strict=False)
        FIX = WORK / "fixtures"
        OUT = WORK / "out"
        del argv[index:index + 2]
        WORK.mkdir(parents=True, exist_ok=True)
    unittest.main(argv=argv, verbosity=2)
