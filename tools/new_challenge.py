"""Scaffold or check a #ModelPotluck challenge.

  python tools/new_challenge.py day-14-noodle-pull --title "The Great Noodle Pull" --emoji 🍜 \
      --model "MAI-Image-2.7" [--season january-jumpstart] [--bonus]
  python tools/new_challenge.py --check day-14-noodle-pull

Scaffolding writes the public brief (challenges/<id>/challenge.md), the secret judge
(<judges>/<id>/evaluator.py in the private model-potluck-judges repo) and registers the id in
challenges/seasons.json. It never overwrites existing files. --check verifies that every piece is in place.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "challenges"))
from evaluator_kit import judges_dir, load  # noqa: E402

SEASONS = REPO / "challenges" / "seasons.json"
ID_RE = re.compile(r"^[a-z]+-\d{2}-[a-z0-9-]+$")

BRIEF = """# {label}: {title} {emoji}

> 😂 *TODO: one-line meme hook.*

| | |
|---|---|
| 🤖 **Guest model** | {model} |
| 🧪 **Starter recipe** | [`recipes/{cid}/{cid}.ipynb`](../../recipes/{cid}/{cid}.ipynb) |
| 🆔 **Challenge id** | `{cid}` |

## 🎯 The challenge

TODO: the task in 1–3 sentences. Make it funny, universal and safe to share.

## 🧠 What you'll learn

- **WHAT:** TODO: the capability this model shows off
- **HOW:** TODO: the technique the recipe uses
- **WHEN:** TODO: when to pick this model over the alternatives

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `TODO_check_name`
- `TODO_judge_criterion`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/{cid}/<UTC timestamp>-<submitter>/` with a `meta.json`.

## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
"""

JUDGE = '''"""SECRET until the finale: weights, judge rubric wording, persona and the pass mark for {cid}."""

from evaluator_kit import combine, judge

# Every key here must match a criterion name published in challenges/{cid}/challenge.md.
WEIGHTS = {{"TODO_check_name": 40, "TODO_judge_criterion": 60}}

# The secret judge prompt: what a 1 vs a 5 looks like for each criterion.
RUBRIC = {{
    "TODO_judge_criterion": "TODO: what excellent looks like (5) vs poor (1); be specific and observable",
}}
PERSONA = "a warm, funny, fair potluck judge"  # TODO: give the judge a character
GATES: tuple[str, ...] = ()                     # checks that must be 1.0 to pass (for example a spelling check)


def evaluate(kitchen, entry: dict, tag: str = "") -> dict:
    """entry = {{...}}: TODO document the keys the recipe passes in (prompt, output paths, text…)."""
    checks = {{"TODO_check_name": 1.0 if entry else 0.0}}  # TODO: deterministic, cheap, ungameable (0..1)
    verdict = judge(kitchen, RUBRIC, f"TODO: context for the judge, for example the prompt: {{entry.get('prompt', '')}}",
                    f"eval-judge{{tag}}", images=entry.get("images"), persona=PERSONA)
    result = combine(checks, verdict["scores"], WEIGHTS, gates=GATES)
    result.update(verdict=verdict["verdict"], reasons=verdict["reasons"])
    return result
'''


def seasons() -> dict:
    return json.loads(SEASONS.read_text())


def published_criteria(cid: str) -> list[str]:
    src = (REPO / "challenges" / cid / "challenge.md").read_text()
    block = src.split("## 🕵️", 1)[-1].split("\n## ", 1)[0]
    return [m.split()[0] for m in re.findall(r"^- `([^`]+)`", block, re.M)]


def scaffold(a) -> None:
    if not ID_RE.match(a.cid):
        sys.exit(f"Challenge id should look like day-14-noodle-pull, got {a.cid!r}")
    data = seasons()
    season = next((s for s in data["seasons"] if s["id"] == (a.season or data["current"])), None)
    if not season:
        sys.exit(f"No season {a.season!r} in {SEASONS.relative_to(REPO)}. Add it there first.")
    day = int(a.cid.split("-")[1])
    label = "Bonus" if a.bonus else f"Day {day}"

    brief = REPO / "challenges" / a.cid / "challenge.md"
    judge_file = judges_dir() / a.cid / "evaluator.py"
    if not judges_dir().exists():
        sys.exit(f"Clone the private judges repo first: git clone https://github.com/nitya/model-potluck-judges {judges_dir()}")
    for path, text in ((brief, BRIEF.format(label=label, title=a.title, emoji=a.emoji, model=a.model, cid=a.cid)),
                       (judge_file, JUDGE.format(cid=a.cid))):
        if path.exists():
            print("kept    ", path)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        print("created ", path)

    key = "bonus" if a.bonus else "challenges"
    if a.cid not in season.get("challenges", []) + season.get("bonus", []):
        season.setdefault(key, []).append(a.cid)
        SEASONS.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        print(f"added    {a.cid} to {season['id']}.{key} in {SEASONS.relative_to(REPO)}")
    print("\nNext: fill in the TODOs, add a RECIPES entry in tools/build_recipes.py, then run\n"
          f"  python tools/build_recipes.py {a.cid} && tools/cook.sh {a.cid}\n"
          f"  python tools/new_challenge.py --check {a.cid}")


def check(cid: str) -> int:
    problems = []
    brief = REPO / "challenges" / cid / "challenge.md"
    if not brief.exists():
        problems.append(f"missing {brief.relative_to(REPO)}")
    elif "TODO" in brief.read_text():
        problems.append("challenge.md still has TODOs")
    data = seasons()
    if not any(cid in s.get("challenges", []) + s.get("bonus", []) for s in data["seasons"]):
        problems.append("not listed in any season in challenges/seasons.json")
    try:
        module = load(cid)
        weights = set(getattr(module, "WEIGHTS", {}))
        src = Path(module.__file__).read_text()
        if "TODO" in src:
            problems.append("judge evaluator.py still has TODOs")
        if brief.exists():
            published = set(published_criteria(cid))
            if published != weights:
                problems.append(f"published criteria {sorted(published)} != judge WEIGHTS {sorted(weights)}")
        if not callable(getattr(module, "evaluate", None)):
            problems.append("judge has no evaluate(kitchen, entry, tag) function")
    except Exception as e:  # noqa: BLE001
        problems.append(f"judge: {e}")
    if f'"{cid}": dict(' not in (REPO / "tools" / "build_recipes.py").read_text():
        problems.append("no RECIPES entry in tools/build_recipes.py")
    notebook = REPO / "recipes" / cid / f"{cid}.ipynb"
    if not notebook.exists():
        problems.append(f"missing {notebook.relative_to(REPO)} (run tools/build_recipes.py)")
    elif not (REPO / "submissions" / cid).exists():
        problems.append("no host submission yet (cook the notebook with tools/cook.sh)")
    for p in problems:
        print("✗", p)
    print("✓ ready" if not problems else f"{len(problems)} thing(s) to fix")
    return 1 if problems else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cid", help="challenge id, for example day-14-noodle-pull")
    ap.add_argument("--check", action="store_true", help="verify an existing challenge instead of scaffolding")
    ap.add_argument("--title")
    ap.add_argument("--emoji", default="🍲")
    ap.add_argument("--model", default="TODO")
    ap.add_argument("--season", help="season id from challenges/seasons.json (default: current)")
    ap.add_argument("--bonus", action="store_true", help="list it as a bonus course")
    args = ap.parse_args()
    if args.check:
        sys.exit(check(args.cid))
    if not args.title:
        ap.error("--title is required when scaffolding")
    scaffold(args)
