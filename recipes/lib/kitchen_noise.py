"""Synthetic holiday-kitchen noise, mixed at a known signal-to-noise ratio (SNR).

Everything is generated with numpy (no sound files to license): a blender, a pressure-cooker whistle,
a sizzling pan, clinking dishes, and optional background chatter (other voices you pass in).
"""

from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

RATE = 24000


def read_wav(path: Path) -> np.ndarray:
    with wave.open(str(path)) as w:
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
    return data.astype(np.float32) / 32768


def save_wav(path: Path, audio: np.ndarray) -> Path:
    pcm = (np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes()
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm)
    return path


def _rms(x: np.ndarray) -> float:
    return float(np.sqrt(np.mean(x ** 2)) + 1e-9)


def _fit(x: np.ndarray, n: int) -> np.ndarray:
    return np.tile(x, int(np.ceil(n / len(x))))[:n] if len(x) else np.zeros(n)


def blender(n: int, rng) -> np.ndarray:
    t = np.arange(n) / RATE
    motor = sum(np.sin(2 * np.pi * f * t * (1 + 0.01 * np.sin(2 * np.pi * 3 * t))) / k for k, f in enumerate([180, 360, 540, 720], 1))
    grind = np.convolve(rng.standard_normal(n), np.ones(8) / 8, mode="same")
    return motor * 0.5 + grind


def whistle(n: int, rng) -> np.ndarray:
    t = np.arange(n) / RATE
    tone = np.sin(2 * np.pi * (2800 + 150 * np.sin(2 * np.pi * 0.7 * t)) * t)
    gate = (np.sin(2 * np.pi * 0.25 * t) > 0.3).astype(np.float32)
    return tone * gate + 0.2 * rng.standard_normal(n) * gate


def sizzle(n: int, rng) -> np.ndarray:
    hiss = rng.standard_normal(n) - np.convolve(rng.standard_normal(n), np.ones(4) / 4, mode="same")
    pops = (rng.random(n) > 0.9993) * rng.standard_normal(n) * 8
    return hiss + np.convolve(pops, np.exp(-np.arange(200) / 30), mode="same")


def clinks(n: int, rng) -> np.ndarray:
    out = np.zeros(n)
    ring = np.sin(2 * np.pi * 3200 * np.arange(2400) / RATE) * np.exp(-np.arange(2400) / 400)
    for start in rng.integers(0, max(1, n - 2400), size=max(1, n // RATE)):
        out[start:start + 2400] += ring * rng.uniform(0.5, 1.5)
    return out


SOURCES = {"blender": blender, "pressure_cooker": whistle, "sizzle": sizzle, "dishes": clinks}


def kitchen(n: int, recipe: dict[str, float], chatter: list[np.ndarray] | None = None, seed: int = 7) -> np.ndarray:
    """recipe = {"blender": 1.0, "pressure_cooker": 0.5, ...} relative loudness; chatter = other voices."""
    rng = np.random.default_rng(seed)
    mix = np.zeros(n)
    for source, level in recipe.items():
        part = SOURCES[source](n, rng)
        mix += level * part / _rms(part)
    for voice in chatter or []:
        part = _fit(voice, n)
        mix += 0.8 * part / _rms(part)
    return mix / _rms(mix)


def mix_at(speech: np.ndarray, noise: np.ndarray, snr_db: float) -> np.ndarray:
    """Speech + noise scaled so the mix has exactly `snr_db` (lower = louder kitchen)."""
    noise = _fit(noise, len(speech))
    noise = noise * _rms(speech) / _rms(noise) / (10 ** (snr_db / 20))
    out = speech + noise
    return out / max(1.0, float(np.max(np.abs(out))) / 0.95)
