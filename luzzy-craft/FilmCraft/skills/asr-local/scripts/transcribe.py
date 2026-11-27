#!/usr/bin/env python
"""Local word-level ASR for long game recordings (faster-whisper, CPU int8).

The model directory ships inside this skill (models/faster-whisper-medium), so
the skill works offline after copying the folder.

Outputs:
  <out-dir>/transcript.json   segments[] -> words[] with start/end seconds
  <out-dir>/transcript.srt    word-grouped subtitles
  <out-dir>/transcript.txt    plain text

Long files are cut into overlapping chunks; each chunk is cached, so an
interrupted 3-5 hour job resumes where it stopped.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ensure_wav16k, probe_media, probe_media as _probe, srt_from_cues, skill_root, write_json  # noqa: E402


def group_words(words: list[dict], max_gap: float = 0.9, max_duration: float = 14.0, max_chars: int = 90) -> list[dict]:
    segments: list[dict] = []
    cur: list[dict] = []

    def flush() -> None:
        if not cur:
            return
        text = "".join(w["text"] for w in cur).strip()
        segments.append({
            "start": round(cur[0]["start"], 3),
            "end": round(cur[-1]["end"], 3),
            "text": text,
            "words": cur[:],
        })
        cur.clear()

    for w in words:
        if cur:
            gap = w["start"] - cur[-1]["end"]
            length = w["end"] - cur[0]["start"]
            chars = sum(len(x["text"]) for x in cur)
            if gap > max_gap or length > max_duration or chars + len(w["text"]) > max_chars:
                flush()
        cur.append(w)
    flush()
    return segments


def main() -> None:
    ap = argparse.ArgumentParser(description="Word-level local transcription.")
    ap.add_argument("--input", required=True, help="video/audio file, or an existing 16k wav")
    ap.add_argument("--out-dir", required=True, help="directory for transcript.json/.srt/.txt and chunk cache")
    ap.add_argument("--model", default=None, help="faster-whisper model directory (default: skill models/faster-whisper-medium)")
    ap.add_argument("--language", default="auto", help="'auto' or zh/en/ja/...")
    ap.add_argument("--chunk-seconds", type=float, default=900.0, help="chunk length (default 900 = 15 min)")
    ap.add_argument("--overlap-seconds", type=float, default=4.0, help="chunk overlap")
    ap.add_argument("--threads", type=int, default=0, help="CPU threads (0 = all cores - 1)")
    ap.add_argument("--compute-type", default="int8", help="faster-whisper compute type")
    ap.add_argument("--beam-size", type=int, default=5)
    ap.add_argument("--vad-min-silence-ms", type=int, default=500)
    ap.add_argument("--resume", action="store_true", help="reuse cached chunk results (default: on)")
    ap.add_argument("--no-resume", action="store_true", help="ignore cache and redo every chunk")
    args = ap.parse_args()

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    chunks_dir = out_dir / "chunks"
    chunks_dir.mkdir(exist_ok=True)

    src = Path(args.input).resolve()
    if src.suffix.lower() == ".wav":
        wav = src
    else:
        wav = out_dir / "audio16k.wav"
        if not wav.exists():
            print(f"[audio] extracting 16 kHz mono from {src.name} ...", flush=True)
            ensure_wav16k(src, wav, mode="mid")
        else:
            print(f"[audio] reuse {wav.name}", flush=True)

    import numpy as np
    import soundfile as sf
    from faster_whisper import WhisperModel

    info = sf.info(str(wav))
    sample_rate = info.samplerate
    duration = info.frames / sample_rate if sample_rate else 0.0
    if sample_rate != 16000:
        raise SystemExit(f"expected 16 kHz wav, got {sample_rate}: {wav}")

    model_dir = Path(args.model) if args.model else skill_root() / "models" / "faster-whisper-medium"
    if not model_dir.exists():
        raise SystemExit(f"model not found: {model_dir}")

    threads = args.threads or max(1, (os_cpu_count() or 4) - 1)
    print(f"[model] {model_dir.name} | cpu_threads={threads} | compute_type={args.compute_type}", flush=True)
    t_load = time.time()
    model = WhisperModel(str(model_dir), device="cpu", compute_type=args.compute_type, cpu_threads=threads)
    print(f"[model] loaded in {time.time() - t_load:.1f}s", flush=True)

    # Read once; slice chunks in memory and write small wavs.
    data, sr = sf.read(str(wav), dtype="float32", always_2d=True)
    mono = data.mean(axis=1) if data.shape[1] > 1 else data[:, 0]

    chunk = max(60.0, float(args.chunk_seconds))
    overlap = max(0.0, min(float(args.overlap_seconds), chunk / 2))
    step = chunk - overlap
    starts: list[float] = []
    t = 0.0
    while t < duration - 0.001:
        starts.append(round(t, 3))
        if t + chunk >= duration:
            break
        t += step

    # Language detection on a short head sample.
    language = None if args.language.lower() == "auto" else args.language
    if language is None:
        head_seconds = min(30.0, duration)
        head = mono[: int(head_seconds * sr)]
        _, det = model.transcribe(head, language=None, vad_filter=True, without_timestamps=True)
        language = det.language
        print(f"[lang] detected {language} (p={det.language_probability:.2f})", flush=True)

    all_words: list[dict] = []
    total = len(starts)
    for idx, start in enumerate(starts):
        end = min(start + chunk, duration)
        core_end = duration if idx == total - 1 else min(start + step, duration)
        cache = chunks_dir / f"chunk_{idx:04d}.json"
        if cache.exists() and not args.no_resume:
            payload = json.loads(cache.read_text(encoding="utf-8"))
            words = payload["words"]
            print(f"[chunk {idx + 1}/{total}] cached  {start:.0f}-{end:.0f}s  words={len(words)}", flush=True)
        else:
            seg_audio = mono[int(start * sr): int(end * sr)]
            # Pass a float32 numpy array (16 kHz mono). faster-whisper 1.2.x
            # calls av.open(..., metadata_errors=...) which PyAV >= 14 rejects,
            # so never hand it a path here.
            t0 = time.time()
            segments, info2 = model.transcribe(
                seg_audio,
                language=language,
                beam_size=args.beam_size,
                vad_filter=True,
                vad_parameters={"min_silence_duration_ms": args.vad_min_silence_ms, "speech_pad_ms": 200},
                word_timestamps=True,
                condition_on_previous_text=False,
                temperature=0.0,
            )
            words = []
            for seg in segments:
                if not seg.words:
                    continue
                for w in seg.words:
                    text = (w.word or "").strip()
                    if not text:
                        continue
                    ws = round(start + float(w.start), 3)
                    we = round(start + float(w.end), 3)
                    if we <= ws:
                        we = round(ws + 0.02, 3)
                    words.append({"text": text, "start": ws, "end": we})
            payload = {"index": idx, "start": start, "end": end, "core_end": core_end, "words": words}
            cache.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            print(f"[chunk {idx + 1}/{total}] {time.time() - t0:.1f}s  {start:.0f}-{end:.0f}s  words={len(words)}", flush=True)
        for w in words:
            mid = (w["start"] + w["end"]) / 2
            if mid >= start - 0.001 and (idx == total - 1 or mid < core_end - 0.001):
                all_words.append(w)

    all_words.sort(key=lambda w: (w["start"], w["end"]))
    # de-duplicate near-identical words inside the overlap region
    dedup: list[dict] = []
    for w in all_words:
        if dedup and w["text"] == dedup[-1]["text"] and abs(w["start"] - dedup[-1]["start"]) < 0.4:
            continue
        dedup.append(w)
    all_words = dedup

    segments = group_words(all_words)
    for i, seg in enumerate(segments):
        seg["id"] = i
    transcript = {
        "source": str(src),
        "audio": str(wav),
        "model": model_dir.name,
        "language": language,
        "duration_s": round(duration, 3),
        "segment_count": len(segments),
        "word_count": len(all_words),
        "segments": segments,
    }
    write_json(out_dir / "transcript.json", transcript)
    cues = [{"start": s["start"], "end": s["end"], "text": s["text"]} for s in segments]
    srt_from_cues(cues, out_dir / "transcript.srt")
    (out_dir / "transcript.txt").write_text("\n".join(s["text"] for s in segments), encoding="utf-8")
    print(json.dumps({
        "transcript": str((out_dir / "transcript.json").resolve()),
        "srt": str((out_dir / "transcript.srt").resolve()),
        "txt": str((out_dir / "transcript.txt").resolve()),
        "language": language,
        "segments": len(segments),
        "words": len(all_words),
        "duration_s": round(duration, 2),
    }, ensure_ascii=False, indent=2))


def os_cpu_count():
    import os
    return os.cpu_count()


if __name__ == "__main__":
    main()
