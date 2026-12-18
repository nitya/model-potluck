"""The #ModelPotluck secret evaluator kit.

Every challenge scores an entry in three layers:
  1. checks  - deterministic, cheap, ungameable (0..1 each)
  2. judge   - a rubric scored 1..5 by a model that is NOT the model being judged
  3. panel   - humans pick the Judge's Pick from the top entries (outside this code)

score = 100 * weighted mean of (checks + judge rescaled to 0..1). Weights and judge prompts live in each
challenge's evaluator.py in the private model-potluck-judges repo; criteria names are public in challenge.md.
"""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
JUDGE_MODEL = "gpt-6.2-sol"


def judges_dir() -> Path:
    """Where the secret judges live: $POTLUCK_JUDGES, else a model-potluck-judges clone next to this repo."""
    return Path(os.environ.get("POTLUCK_JUDGES") or HERE.parent.parent / "model-potluck-judges").expanduser().resolve()


def load(challenge_id: str):
    """Import <judges>/<challenge_id>/evaluator.py from the private judges repo as a module."""
    path = judges_dir() / challenge_id / "evaluator.py"
    if not path.exists():
        raise FileNotFoundError(
            f"The secret judge for {challenge_id} isn't available ({path}). Judges live in a private repo so entries "
            "can't be tuned to them. Run the rest of the notebook, then submit your dish with a 'Bring a dish' issue "
            "and a host will score it.")
    spec = importlib.util.spec_from_file_location(f"evaluator_{challenge_id.replace('-', '_')}", path)
    module = importlib.util.module_from_spec(spec)
    module.CHALLENGE_DIR = HERE / challenge_id
    spec.loader.exec_module(module)
    return module


def judge(kitchen, rubric: dict[str, str], context: str, name: str, images: list[Path] | None = None,
          model: str = JUDGE_MODEL, persona: str = "a warm, funny, fair potluck judge") -> dict:
    """Score each rubric item 1..5 and add a one-line verdict. Returns {"scores": {...}, "verdict": str}."""
    items = "\n".join(f'- "{key}": {meaning}' for key, meaning in rubric.items())
    prompt = (
        f"You are {persona}. Score the entry on each criterion from 1 (poor) to 5 (excellent).\n"
        f"Criteria:\n{items}\n\nEntry context:\n{context}\n\n"
        'Return JSON: {"scores": {<criterion>: <int 1-5>}, "reasons": {<criterion>: <short reason>}, '
        '"verdict": "<one kind, funny sentence for social media; never mock a culture, faith, body or accent>"}'
    )
    result = kitchen.chat(model, prompt, name=name, images=images, as_json=True)
    scores = {k: max(1, min(5, int(result.get("scores", {}).get(k, 1)))) for k in rubric}
    return {"scores": scores, "reasons": result.get("reasons", {}), "verdict": result.get("verdict", "")}


def combine(checks: dict[str, float], judge_scores: dict[str, int], weights: dict[str, float],
            pass_mark: float = 60, gates: tuple[str, ...] = ()) -> dict:
    """Weighted 0..100 score. A gate check below 1.0 fails the entry regardless of score."""
    parts = {**{k: float(v) for k, v in checks.items()}, **{k: (v - 1) / 4 for k, v in judge_scores.items()}}
    total = sum(weights.get(k, 0) for k in parts) or 1
    score = 100 * sum(parts[k] * weights.get(k, 0) for k in parts) / total
    failed_gates = [g for g in gates if checks.get(g, 0) < 1]
    return {
        "score": round(score, 1),
        "passed": score >= pass_mark and not failed_gates,
        "failed_gates": failed_gates,
        "checks": {k: round(float(v), 3) for k, v in checks.items()},
        "judge": judge_scores,
    }


def normalize_text(text: str) -> str:
    return "".join(ch for ch in text.upper() if ch.isalnum())
