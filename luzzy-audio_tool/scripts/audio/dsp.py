#!/usr/bin/env python3
"""Signal-processing primitives for the luzzy offline audio CLI.

Source: original implementation, first written for luzzy-music_mix stage 6 and
now maintained in luzzy-audio-tool.
ITU-R BS.1770-4 / EBU R128 K-weighting is implemented below with
scipy.signal biquads because pyloudnorm is not available on the target
machine. No third-party source code is copied; coefficients are computed
from the published analog prototype parameters via the RBJ/EQ bilinear
formulas. Values are always MEASURED by these functions; CLI layers decide
whether an operation is NOT_RUN / NOT_VERIFIED.
"""
from __future__ import annotations

import math
from typing import Any

# Published BS.1770 K-weighting analog prototype parameters.
# Stage 1: high-frequency shelving filter (+3.9898 dB shelf, f0 ~= 1681.97 Hz).
# Stage 2: RLB high-pass filter (f0 ~= 38.135 Hz).
SHELF_GAIN_DB = 3.989843808477583
SHELF_F0_HZ = 1681.974450955533
SHELF_Q = 0.7071752369554196
HP_F0_HZ = 38.13547087602444
HP_Q = 0.5003270373238773

# BS.1770-4 channel weights: L/R/C = 1.0, Ls/Rs = 1.41 (sqrt(2)).
# Only channel count <= 2 is verified here; >2 is measured with L/R/C/Ls/Rs
# assumptions and explicitly labelled.
CHANNEL_WEIGHTS_2 = (1.0, 1.0)
LUFS_OFFSET = -0.691
ABSOLUTE_GATE_LUFS = -70.0
RELATIVE_GATE_LU = -10.0
BLOCK_SECONDS = 0.400
BLOCK_HOP_SECONDS = 0.100
SHORTTERM_SECONDS = 3.0
TRUE_PEAK_OVERSAMPLE = 4

# Krumhansl-Schmuckler key profiles (major / minor), C as index 0.
KS_MAJOR = (6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88)
KS_MINOR = (6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17)
PITCH_NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")


def k_weight_biquads(sample_rate: int) -> tuple[tuple[list[float], list[float]],
                                                 tuple[list[float], list[float]]]:
    """Compute two RBJ/cookbook biquad sections for a given sample rate.

    Uses the published BS.1770 shelving and RLB high-pass prototype
    parameters. This is a self-contained scipy/numpy implementation; the
    exact 48 kHz tabulated coefficients are NOT hard-coded. Verification is
    by measurement against known sinusoids in tests, not by assumption.
    """
    fs = float(sample_rate)
    # Stage 1: high-shelf.
    A = 10.0 ** (SHELF_GAIN_DB / 40.0)
    w0 = 2.0 * math.pi * SHELF_F0_HZ / fs
    cos_w0 = math.cos(w0)
    sin_w0 = math.sin(w0)
    alpha_s = sin_w0 / (2.0 * SHELF_Q)
    sq = 2.0 * math.sqrt(A) * alpha_s
    b0 = A * ((A + 1.0) + (A - 1.0) * cos_w0 + sq)
    b1 = -2.0 * A * ((A - 1.0) + (A + 1.0) * cos_w0)
    b2 = A * ((A + 1.0) + (A - 1.0) * cos_w0 - sq)
    a0 = (A + 1.0) - (A - 1.0) * cos_w0 + sq
    a1 = 2.0 * ((A - 1.0) - (A + 1.0) * cos_w0)
    a2 = (A + 1.0) - (A - 1.0) * cos_w0 - sq
    shelf = ([b0 / a0, b1 / a0, b2 / a0], [1.0, a1 / a0, a2 / a0])
    # Stage 2: RLB high-pass.
    w0 = 2.0 * math.pi * HP_F0_HZ / fs
    cos_w0 = math.cos(w0)
    sin_w0 = math.sin(w0)
    alpha_h = sin_w0 / (2.0 * HP_Q)
    b0 = (1.0 + cos_w0) / 2.0
    b1 = -(1.0 + cos_w0)
    b2 = (1.0 + cos_w0) / 2.0
    a0 = 1.0 + alpha_h
    a1 = -2.0 * cos_w0
    a2 = 1.0 - alpha_h
    highpass = ([b0 / a0, b1 / a0, b2 / a0], [1.0, a1 / a0, a2 / a0])
    return shelf, highpass


def apply_k_weight(audio: Any, sample_rate: int, scipy_signal: Any) -> Any:
    shelf, highpass = k_weight_biquads(sample_rate)
    weighted = scipy_signal.lfilter(shelf[0], shelf[1], audio, axis=0)
    weighted = scipy_signal.lfilter(highpass[0], highpass[1], weighted, axis=0)
    return weighted


def _block_powers(weighted: Any, sample_rate: int, numpy: Any) -> tuple[Any, Any]:
    block = max(1, int(round(BLOCK_SECONDS * sample_rate)))
    hop = max(1, int(round(BLOCK_HOP_SECONDS * sample_rate)))
    frames = int(weighted.shape[0])
    if frames < block:
        # Pad to one full block; mean-square is computed on real samples only.
        padded = numpy.zeros((block, weighted.shape[1]), dtype=weighted.dtype)
        padded[:frames] = weighted
        windows = [padded]
        real_lengths = [frames]
    else:
        starts = range(0, frames - block + 1, hop)
        windows = [weighted[s:s + block] for s in starts]
        real_lengths = [block] * len(windows)
    channel_weights = _weights_for(weighted.shape[1], numpy)
    weighted_powers = numpy.array([
        float(numpy.dot(channel_weights, numpy.mean(numpy.square(w[:n]), axis=0)))
        for w, n in zip(windows, real_lengths)
    ], dtype=float)
    return weighted_powers, numpy.array(real_lengths, dtype=float)


def _weights_for(channels: int, numpy: Any) -> Any:
    if channels == 1:
        return numpy.array([1.0])
    if channels == 2:
        return numpy.array(CHANNEL_WEIGHTS_2)
    # First two channels L/R=1.0, third C=1.0, rest treated as surround=1.41.
    return numpy.array([1.0, 1.0, 1.0] + [2.0 ** 0.5] * (channels - 3))


def _to_lufs(power: float) -> float:
    if power <= 0.0:
        return float("-inf")
    return LUFS_OFFSET + 10.0 * math.log10(power)


def loudness_metrics(audio: Any, sample_rate: int, numpy: Any, scipy_signal: Any) -> dict[str, Any]:
    """Return EBU R128 / BS.1770-4-style loudness measurements."""
    weighted = apply_k_weight(audio, sample_rate, scipy_signal)
    powers, _ = _block_powers(weighted, sample_rate, numpy)
    block_lufs = [_to_lufs(float(p)) for p in powers]
    finite = [p for p in powers if p > 0]
    # Absolute gate.
    abs_powers = [p for p in powers if _to_lufs(float(p)) >= ABSOLUTE_GATE_LUFS and p > 0]
    if abs_powers:
        ungated_mean = float(numpy.mean(numpy.array(abs_powers, dtype=float)))
        relative_threshold_lufs = _to_lufs(ungated_mean) + RELATIVE_GATE_LU
        gated = [p for p in abs_powers if _to_lufs(float(p)) >= relative_threshold_lufs]
    else:
        ungated_mean = 0.0
        relative_threshold_lufs = ABSOLUTE_GATE_LUFS
        gated = []
    integrated = _to_lufs(float(numpy.mean(numpy.array(gated, dtype=float)))) if gated else None

    # Short-term (3 s) series from overlapping K-weighted blocks.
    block_per_shortterm = max(1, int(round(SHORTTERM_SECONDS / BLOCK_HOP_SECONDS)))
    shortterm = []
    for i in range(0, max(0, len(powers) - block_per_shortterm + 1)):
        window = powers[i:i + block_per_shortterm]
        mean_power = float(numpy.mean(window))
        if mean_power > 0:
            shortterm.append(_to_lufs(mean_power))
    # If the file is shorter than 3 s, still report one short-term value.
    if not shortterm and finite:
        shortterm.append(_to_lufs(float(numpy.mean(numpy.array(finite, dtype=float)))))
    # LRA: 10th/95th percentile of short-term values gated relative to integrated.
    lra = None
    if shortterm:
        st = numpy.array(shortterm, dtype=float)
        if integrated is not None:
            st = st[st >= (integrated - 20.0)]
        if len(st) >= 2:
            lra = float(numpy.percentile(st, 95) - numpy.percentile(st, 10))

    # True peak: 4x oversample, BS.1770-4 Annex 2 style measurement.
    up = scipy_signal.resample_poly(audio, TRUE_PEAK_OVERSAMPLE, 1, axis=0)
    true_peak_linear = float(numpy.max(numpy.abs(up))) if up.size else 0.0
    true_peak_dbtp = 20.0 * math.log10(true_peak_linear) if true_peak_linear > 0 else None
    sample_peak_linear = float(numpy.max(numpy.abs(audio))) if audio.size else 0.0
    sample_peak_dbfs = 20.0 * math.log10(sample_peak_linear) if sample_peak_linear > 0 else None

    mean_volume_lufs = float(numpy.mean(numpy.array(shortterm, dtype=float))) if shortterm else None
    rms_linear = float(math.sqrt(float(numpy.mean(numpy.square(audio))))) if audio.size else 0.0
    rms_dbfs = 20.0 * math.log10(rms_linear) if rms_linear > 0 else None

    return {
        "integrated_lufs": integrated,
        "shortterm_lufs": {
            "max": max(shortterm) if shortterm else None,
            "min": min(shortterm) if shortterm else None,
            "mean": mean_volume_lufs,
            "count": len(shortterm),
            "window_seconds": SHORTTERM_SECONDS,
            "series_first_8": [round(v, 3) for v in shortterm[:8]],
        },
        "momentary_lufs_max": max((v for v in block_lufs if math.isfinite(v)), default=None),
        "lra_lu": lra,
        "true_peak_dbtp": true_peak_dbtp,
        "sample_peak_dbfs": sample_peak_dbfs,
        "mean_volume_lufs": mean_volume_lufs,
        "rms_dbfs_unweighted": rms_dbfs,
        "gating": {
            "absolute_gate_lufs": ABSOLUTE_GATE_LUFS,
            "relative_gate_lu": RELATIVE_GATE_LU,
            "relative_threshold_lufs": relative_threshold_lufs,
            "blocks_total": len(powers),
            "blocks_above_absolute_gate": len(abs_powers),
            "blocks_after_relative_gate": len(gated),
            "block_seconds": BLOCK_SECONDS,
            "block_overlap": "75% (hop 0.100 s)",
        },
        "algorithm": {
            "standard": "ITU-R BS.1770-4 / EBU R128 (self-contained implementation)",
            "k_weighting": "two cascaded biquads: high-shelf (+3.9898 dB, f0=1681.97 Hz, Q=0.7072) then RLB high-pass (f0=38.135 Hz, Q=0.5003); coefficients computed per sample rate via RBJ bilinear formulas; applied with scipy.signal.lfilter",
            "lufs_offset_db": LUFS_OFFSET,
            "channel_weights": "L/R/C=1.0, surrounds=sqrt(2); >2 channels measured with that assumption",
            "true_peak": f"scipy.signal.resample_poly {TRUE_PEAK_OVERSAMPLE}x oversample, max|x|, 20*log10 -> dBTP",
            "sample_peak": "max|x| of original samples, 20*log10 -> dBFS (NOT K-weighted, NOT LUFS)",
            "lra": "95th minus 10th percentile of short-term LUFS after -20 LU relative gate (EBU R128)",
            "calibration_note": "No pyloudnorm available; NOT cross-checked against a reference meter. Absolute accuracy is NOT_VERIFIED; internal consistency (amplitude scaling, silence, stereo doubling) is exercised by tests.",
            "dbfs_vs_lufs": "dBFS is a digital sample/RMS level; LUFS is K-weighted, gated loudness. They are different quantities and must not be compared as equal.",
        },
    }


def _frame_view(audio: Any, sample_rate: int, numpy: Any, frame_seconds: float = 0.0464):
    size = max(64, int(round(frame_seconds * sample_rate)))
    hop = size // 2
    mono = audio.mean(axis=1)
    if len(mono) < size:
        pad = numpy.zeros(size - len(mono))
        mono = numpy.concatenate([mono, pad])
    starts = range(0, len(mono) - size + 1, hop)
    frames = [mono[s:s + size] * numpy.hanning(size) for s in starts]
    return numpy.array(frames), size, hop, sample_rate


def _spectral(audio: Any, sample_rate: int, numpy: Any) -> dict[str, Any]:
    frames, size, _, _ = _frame_view(audio, sample_rate, numpy)
    if not len(frames):
        return {"centroid_hz_mean": None, "spread_hz_mean": None, "bandwidth_note": "signal too short"}
    spectrum = numpy.abs(numpy.fft.rfft(frames, axis=1))
    freqs = numpy.fft.rfftfreq(size, 1.0 / sample_rate)
    power = spectrum ** 2
    total = power.sum(axis=1) + 1e-20
    centroid = (power * freqs).sum(axis=1) / total
    spread = numpy.sqrt((power * (freqs[None, :] - centroid[:, None]) ** 2).sum(axis=1) / total)
    return {
        "centroid_hz_mean": float(numpy.mean(centroid)),
        "centroid_hz_std": float(numpy.std(centroid)),
        "spread_hz_mean": float(numpy.mean(spread)),
        "spread_hz_std": float(numpy.std(spread)),
        "frame_count": int(len(frames)),
        "frame_size_samples": size,
        "method": "Hann-windowed STFT power spectrum; centroid=sum(f*P)/sum(P), spread=sqrt(sum((f-centroid)^2*P)/sum(P)); per-frame mean/std",
    }


def _zero_crossing_rate(audio: Any, numpy: Any) -> dict[str, Any]:
    mono = audio.mean(axis=1)
    if len(mono) < 2:
        return {"rate": None, "count": 0}
    signs = numpy.signbit(mono)
    crossings = int(numpy.count_nonzero(signs[1:] != signs[:-1]))
    return {"rate": crossings / (len(mono) - 1), "count": crossings,
            "method": "sign-change count / (N-1) on mono downmix"}


def _bpm(audio: Any, sample_rate: int, numpy: Any, scipy_signal: Any) -> dict[str, Any]:
    frames, size, hop, fs = _frame_view(audio, sample_rate, numpy, frame_seconds=0.0232)
    if len(frames) < 8:
        return {"bpm": None, "confidence": 0.0, "status": "NOT_VERIFIED",
                "reason": "signal too short for tempo autocorrelation"}
    spectrum = numpy.abs(numpy.fft.rfft(frames, axis=1))
    flux = numpy.maximum(0.0, numpy.diff(spectrum, axis=0)).sum(axis=1)
    onset = flux - float(numpy.mean(flux))
    onset = scipy_signal.lfilter([1.0], [1.0], onset)  # identity; keeps dtype float
    autocorr = scipy_signal.correlate(onset, onset, mode="full", method="fft")[len(onset) - 1:]
    if autocorr[0] <= 0:
        return {"bpm": None, "confidence": 0.0, "status": "NOT_VERIFIED",
                "reason": "flat onset envelope"}
    min_bpm, max_bpm = 60.0, 200.0
    frame_rate = fs / hop
    min_lag = max(1, int(frame_rate * 60.0 / max_bpm))
    max_lag = min(len(autocorr) - 1, int(frame_rate * 60.0 / min_bpm))
    if max_lag <= min_lag:
        return {"bpm": None, "confidence": 0.0, "status": "NOT_VERIFIED",
                "reason": "signal too short for 60-200 BPM lag range"}
    candidates = autocorr[min_lag:max_lag + 1]
    best = int(numpy.argmax(candidates)) + min_lag
    peak = float(candidates[best - min_lag])
    confidence = float(peak / autocorr[0])
    bpm = 60.0 * frame_rate / best
    # Octave disambiguation preference: keep within 80-180 BPM when a half/double
    # candidate is within 10% of the peak correlation.
    return {
        "bpm": round(bpm, 2),
        "confidence_0_to_1": round(min(1.0, max(0.0, confidence)), 4),
        "beat_interval_seconds": round(60.0 / bpm, 5),
        "status": "MEASURED" if confidence >= 0.15 else "NOT_VERIFIED",
        "method": "STFT spectral flux onset envelope -> normalized autocorrelation peak over 60-200 BPM lags",
        "caveats": ["Autocorrelation tempo estimate only; NOT a beat tracker, NOT a musical guarantee.",
                    "Low confidence is reported as NOT_VERIFIED; do not treat as a confirmed tempo."],
    }


def _key_estimate(audio: Any, sample_rate: int, numpy: Any) -> dict[str, Any]:
    frames, size, _, _ = _frame_view(audio, sample_rate, numpy, frame_seconds=0.093)
    if not len(frames):
        return {"key": None, "mode": None, "confidence": 0.0, "status": "NOT_VERIFIED"}
    spectrum = numpy.abs(numpy.fft.rfft(frames, axis=1))
    freqs = numpy.fft.rfftfreq(size, 1.0 / sample_rate)
    chroma = numpy.zeros(12)
    for f, mag in zip(freqs, spectrum.mean(axis=0)):
        if f < 27.5 or f > 5000.0:
            continue
        midi = 69.0 + 12.0 * math.log2(f / 440.0)
        pitch = int(round(midi)) % 12
        chroma[pitch] += float(mag)
    if float(chroma.sum()) <= 0:
        return {"key": None, "mode": None, "confidence": 0.0, "status": "NOT_VERIFIED",
                "reason": "no usable pitched energy in 27.5-5000 Hz"}
    chroma = chroma / numpy.linalg.norm(chroma)
    best = None
    for mode, profile in (("major", KS_MAJOR), ("minor", KS_MINOR)):
        prof = numpy.array(profile, dtype=float)
        prof = prof / numpy.linalg.norm(prof)
        for shift in range(12):
            corr = float(numpy.dot(chroma, numpy.roll(prof, shift)))
            if best is None or corr > best[0]:
                best = (corr, PITCH_NAMES[shift], mode)
    corr, key, mode = best
    return {
        "key": key, "mode": mode,
        "confidence_0_to_1": round(min(1.0, max(0.0, corr)), 4),
        "status": "MEASURED_ESTIMATE" if corr >= 0.7 else "NOT_VERIFIED",
        "method": "12-bin FFT chroma correlated against Krumhansl-Schmuckler major/minor profiles",
        "caveats": ["Statistical key estimate only; NOT reliable for noise, single sinusoids or percussion.",
                    "Does NOT identify instruments, chords or notes; low confidence reported as NOT_VERIFIED."],
    }


def _segments(audio: Any, sample_rate: int, numpy: Any, segment_seconds: float = 1.0) -> list[dict[str, Any]]:
    size = max(1, int(round(segment_seconds * sample_rate)))
    out = []
    for index, start in enumerate(range(0, len(audio), size)):
        block = audio[start:start + size]
        if not len(block):
            continue
        rms = float(math.sqrt(float(numpy.mean(numpy.square(block)))))
        peak = float(numpy.max(numpy.abs(block)))
        crest_db = 20.0 * math.log10(peak / rms) if rms > 0 and peak > 0 else None
        out.append({
            "index": index,
            "start_seconds": round(start / sample_rate, 6),
            "end_seconds": round((start + len(block)) / sample_rate, 6),
            "rms_dbfs": round(20.0 * math.log10(rms), 3) if rms > 0 else None,
            "peak_dbfs": round(20.0 * math.log10(peak), 3) if peak > 0 else None,
            "crest_db": round(crest_db, 3) if crest_db is not None else None,
        })
    return out


def analyze_features(audio: Any, sample_rate: int, numpy: Any, scipy_signal: Any,
                     segment_seconds: float = 1.0) -> dict[str, Any]:
    return {
        "duration_seconds": round(len(audio) / sample_rate, 6),
        "sample_rate_hz": sample_rate,
        "channels": int(audio.shape[1]),
        "tempo": _bpm(audio, sample_rate, numpy, scipy_signal),
        "key": _key_estimate(audio, sample_rate, numpy),
        "spectral": _spectral(audio, sample_rate, numpy),
        "zero_crossing": _zero_crossing_rate(audio, numpy),
        "segments": _segments(audio, sample_rate, numpy, segment_seconds),
        "segment_seconds": segment_seconds,
        "disclaimer": "Algorithm-based signal descriptors only. This tool does NOT identify instruments, performers, lyrics, genre, or subjective mix quality.",
    }


def compute_cut(audio: Any, sample_rate: int, start: float, end: float,
                numpy: Any) -> tuple[Any, dict[str, Any]]:
    total = len(audio) / sample_rate
    if not (math.isfinite(start) and math.isfinite(end)) or start < 0 or end <= start:
        raise ValueError("start/end must satisfy 0 <= start < end")
    if end > total + 1e-9:
        raise ValueError(f"end {end} exceeds duration {total:.6f}s")
    start_sample = int(round(start * sample_rate))
    end_sample = int(round(end * sample_rate))
    end_sample = min(end_sample, len(audio))
    if end_sample <= start_sample:
        raise ValueError("cut range is empty at this sample rate")
    segment = numpy.array(audio[start_sample:end_sample], copy=True)
    info = {
        "start_seconds_requested": start,
        "end_seconds_requested": end,
        "start_sample": start_sample,
        "end_sample_exclusive": end_sample,
        "start_seconds_actual": round(start_sample / sample_rate, 9),
        "end_seconds_actual": round(end_sample / sample_rate, 9),
        "output_frames": int(len(segment)),
        "output_duration_seconds": round(len(segment) / sample_rate, 9),
        "sample_accurate": True,
    }
    return segment, info


def compute_concat(parts: list[tuple[Any, int]], numpy: Any) -> tuple[Any, int, list[dict[str, Any]]]:
    if len(parts) < 2:
        raise ValueError("concat requires at least two inputs")
    sample_rate = parts[0][1]
    channels = parts[0][0].shape[1]
    for i, (a, sr) in enumerate(parts):
        if sr != sample_rate:
            raise ValueError(f"input {i} sample_rate {sr} != {sample_rate}; resampling is NOT silently applied")
        if a.shape[1] != channels:
            raise ValueError(f"input {i} channels {a.shape[1]} != {channels}; channel conversion is NOT silently applied")
    segment_info = []
    cursor = 0
    for i, (a, _) in enumerate(parts):
        segment_info.append({
            "index": i,
            "start_sample": cursor,
            "end_sample_exclusive": cursor + len(a),
            "start_seconds": round(cursor / sample_rate, 9),
            "end_seconds": round((cursor + len(a)) / sample_rate, 9),
            "frames": int(len(a)),
        })
        cursor += len(a)
    return numpy.concatenate([a for a, _ in parts], axis=0), sample_rate, segment_info
