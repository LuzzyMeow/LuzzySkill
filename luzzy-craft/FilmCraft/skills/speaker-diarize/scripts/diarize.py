#!/usr/bin/env python
"""Offline speaker diarization with sherpa-onnx (pyannote segmentation + CAM++ embedding).

Works entirely offline. Model weights ship inside this skill:
  skills/speaker-diarize/models/
      pyannote-segmentation-3-0/model.onnx
      3dspeaker_speech_campplus_sv_zh-cn_16k-common.onnx

For game recordings, run this on a vocals-isolated track (audio skill -> separate
--task vocals). On the raw mixed track, music and effects create many false
clusters; raise --threshold (0.75-0.85) and cap --max-speakers.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "asr-local" / "scripts"))
from common import probe_media, write_json  # noqa: E402


def default_model_dir() -> Path:
    return Path(__file__).resolve().parents[1] / "models"


def load_wav(path: Path):
    import soundfile as sf
    data, sr = sf.read(str(path), dtype="float32", always_2d=True)
    mono = data.mean(axis=1) if data.shape[1] > 1 else data[:, 0]
    if sr != 16000:
        raise SystemExit(f"expected 16 kHz wav, got {sr}: {path}")
    return mono, sr


def build(sherpa, seg_model: Path, emb_model: Path, threads: int, threshold: float,
          num_clusters: int, min_on: float, min_off: float):
    cfg = sherpa.OfflineSpeakerDiarizationConfig(
        segmentation=sherpa.OfflineSpeakerSegmentationModelConfig(
            pyannote=sherpa.OfflineSpeakerSegmentationPyannoteModelConfig(model=str(seg_model)),
            num_threads=threads,
        ),
        embedding=sherpa.SpeakerEmbeddingExtractorConfig(model=str(emb_model), num_threads=threads),
        clustering=sherpa.FastClusteringConfig(num_clusters=num_clusters, threshold=threshold),
        min_duration_on=min_on,
        min_duration_off=min_off,
    )
    return sherpa.OfflineSpeakerDiarization(cfg)


def main() -> None:
    ap = argparse.ArgumentParser(description="Offline speaker diarization (sherpa-onnx).")
    ap.add_argument("wav", help="16 kHz mono wav")
    ap.add_argument("out", help="output diarization.json")
    ap.add_argument("--model-dir", default=None, help="directory holding the two ONNX models")
    ap.add_argument("--max-speakers", type=int, default=4, help="hard cap; 0 = no cap")
    ap.add_argument("--threshold", type=float, default=0.75, help="clustering threshold (higher = fewer speakers)")
    ap.add_argument("--threads", type=int, default=0)
    ap.add_argument("--min-duration-on", type=float, default=0.3)
    ap.add_argument("--min-duration-off", type=float, default=0.5)
    args = ap.parse_args()

    import sherpa_onnx as sherpa

    model_dir = Path(args.model_dir) if args.model_dir else default_model_dir()
    seg = model_dir / "pyannote-segmentation-3-0" / "model.onnx"
    seg_int8 = model_dir / "pyannote-segmentation-3-0" / "model.int8.onnx"
    if seg_int8.exists():
        seg = seg_int8
    emb = model_dir / "3dspeaker_speech_campplus_sv_zh-cn_16k-common.onnx"
    for p in (seg, emb):
        if not p.exists():
            raise SystemExit(f"missing model: {p}")

    threads = args.threads or 4
    data, sr = load_wav(Path(args.wav))
    duration = len(data) / sr
    print(f"[diarize] {duration:.1f}s audio | threads={threads} | threshold={args.threshold}", flush=True)

    t0 = time.time()
    sd = build(sherpa, seg, emb, threads, args.threshold, -1, args.min_duration_on, args.min_duration_off)
    result = sd.process(data)
    print(f"[diarize] pass 1: {result.num_speakers} speakers in {time.time() - t0:.1f}s", flush=True)

    if args.max_speakers and result.num_speakers > args.max_speakers:
        print(f"[diarize] over cap ({result.num_speakers} > {args.max_speakers}); forcing {args.max_speakers} clusters", flush=True)
        t0 = time.time()
        sd = build(sherpa, seg, emb, threads, args.threshold, args.max_speakers, args.min_duration_on, args.min_duration_off)
        result = sd.process(data)
        print(f"[diarize] pass 2: {result.num_speakers} speakers in {time.time() - t0:.1f}s", flush=True)

    raw = [{"start": round(float(s.start), 3), "end": round(float(s.end), 3), "speaker": int(s.speaker)}
           for s in result.sort_by_start_time()]
    totals: dict[int, float] = {}
    for s in raw:
        totals[s["speaker"]] = totals.get(s["speaker"], 0.0) + (s["end"] - s["start"])
    order = sorted(totals, key=lambda k: -totals[k])
    mapping = {old: i + 1 for i, old in enumerate(order)}
    for s in raw:
        s["speaker_id"] = s["speaker"]
        s["speaker"] = f"说话人{mapping[s['speaker']]}"
    summary = {
        "wav": str(Path(args.wav).resolve()),
        "duration_s": round(duration, 3),
        "speaker_count": len(order),
        "speaker_map": {str(mapping[k]): round(totals[k], 1) for k in order},
        "segments": raw,
    }
    write_json(args.out, summary)
    print(json.dumps({
        "out": str(Path(args.out).resolve()),
        "speaker_count": len(order),
        "speakers": {f"说话人{i + 1}": round(totals[k], 1) for i, k in enumerate(order)},
        "segments": len(raw),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
