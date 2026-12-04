"""Draw a handwritten, gravy-stained recipe card with a known ground truth (Day 8).

The text is exact, so the OCR score is fair; the stains are random but seeded, so every run is repeatable.
Handwriting font: Caveat (SIL Open Font License, see fonts/OFL-Caveat.txt).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = Path(__file__).resolve().parent / "fonts" / "Caveat.ttf"
STAINS = {"clean": 0, "gravy": 6, "disaster": 14}


def card_lines(card: dict) -> list[tuple[str, str]]:
    lines = [("title", card["title"]), ("note", card["subtitle"]), ("head", "Ingredients")]
    lines += [("item", f"- {i}") for i in card["ingredients"]]
    lines += [("head", "Steps")]
    lines += [("item", f"{n}. {s}") for n, s in enumerate(card["steps"], 1)]
    lines += [("note", card["footer"])]
    return lines


def draw_card(card: dict, out: Path, stain: str = "gravy", seed: int = 4) -> Path:
    rng = np.random.default_rng(seed)
    width, height = 1400, 1480
    paper = Image.new("RGB", (width, height), (247, 239, 220))
    grain = (rng.normal(0, 6, (height, width, 1)) * np.ones(3)).astype(np.int16)
    paper = Image.fromarray(np.clip(np.asarray(paper, np.int16) + grain, 0, 255).astype(np.uint8))
    ink = ImageDraw.Draw(paper)
    for y in range(240, height - 60, 62):
        ink.line([(60, y), (width - 60, y)], fill=(176, 196, 222), width=2)
    ink.line([(150, 0), (150, height)], fill=(222, 140, 140), width=3)

    sizes = {"title": 86, "head": 64, "item": 52, "note": 46}
    y = 70
    for kind, text in card_lines(card):
        font = ImageFont.truetype(str(FONT), sizes[kind])
        x = 180 + int(rng.integers(-6, 7))
        layer = Image.new("RGBA", (width, 140), (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((x, 10), text, font=font, fill=(32, 44, 92, 255))
        layer = layer.rotate(float(rng.uniform(-0.8, 0.8)), resample=Image.BICUBIC, center=(x, 70))
        paper.paste(layer, (0, y), layer)
        y += {"title": 120, "head": 86, "item": 62, "note": 70}[kind]

    stains = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    paint = ImageDraw.Draw(stains)
    for _ in range(STAINS[stain]):
        cx, cy = rng.integers(100, width - 100), rng.integers(200, height - 100)
        rx, ry = rng.integers(40, 190), rng.integers(30, 150)
        strength = (60, 120) if stain != "disaster" else (110, 200)
        tone = tuple(int(v) for v in rng.integers([120, 70, 25], [170, 110, 55])) + (int(rng.integers(*strength)),)
        if rng.random() < 0.35:  # a mug ring
            paint.ellipse([cx - rx, cy - rx, cx + rx, cy + rx], outline=tone[:3] + (150,), width=int(rng.integers(6, 14)))
        else:
            paint.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=tone)
    stains = stains.filter(ImageFilter.GaussianBlur(10))
    paper = Image.alpha_composite(paper.convert("RGBA"), stains).convert("RGB")
    if stain == "disaster":
        ink = ImageDraw.Draw(paper)
        for _ in range(2):  # a fold crease
            x0 = int(rng.integers(200, width - 200))
            ink.line([(x0, 0), (x0 + int(rng.integers(-80, 80)), height)], fill=(205, 196, 176), width=5)
        paper = paper.filter(ImageFilter.GaussianBlur(1.6))
    paper = paper.rotate(float(rng.uniform(-2.5, 2.5)), resample=Image.BICUBIC, expand=True, fillcolor=(84, 62, 44))
    paper.save(out, quality=90)
    return out
