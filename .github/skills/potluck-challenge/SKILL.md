---
name: potluck-challenge
description: Add a new #ModelPotluck challenge end to end - brief, secret judge (evaluation prompt), recipe notebook, season entry, host run, Hall of Fame and website. Use when asked to add, draft or publish a potluck challenge or a new potluck season in nitya/model-potluck.
---

# Add a #ModelPotluck challenge

Work in the `nitya/model-potluck` checkout. The full maintainer guide is the **🛠️ Maintenance** section of
`.github/PLAN.md`; follow it and this checklist.

## 0. Prerequisites

- The private judges repo is cloned next to this repo (`../model-potluck-judges`) or `POTLUCK_JUDGES` points at it.
  If not: `git clone https://github.com/nitya/model-potluck-judges ../model-potluck-judges`.
- `.venv` exists (`python -m venv .venv && .venv/bin/pip install -r requirements.txt`), `.env` is set and `az login` works.

## 1. Shape the idea (ask the user if anything is unclear)

Collect, and confirm before writing files:

| Field | Rule |
|---|---|
| Season | An existing id in `challenges/seasons.json`, or a new season (add it there first: `id`, `number`, `title`, `emoji`, `theme`, `tagline`, `start`, `end`, `challenges`, `bonus`, then set `current`) |
| Id | `<prefix>-NN-<slug>`, for example `day-14-noodle-pull`; NN is the day within the season |
| Title, emoji, meme hook | Funny, universal, food/family/friends; punch at situations, never at people |
| Guest model(s) | Deployable Foundry models; prefer the newest. Name a fallback if access is uncertain |
| Lesson | One WHAT (capability), one HOW (technique), one WHEN (pick this model over another) |
| Output | What the recipe produces (image, video, audio, JSON, code) and how a host can check it |

Reject ideas that need real people's likenesses, cloned voices, copyrighted songs or choreography, or religious
iconography.

## 2. Scaffold

```bash
.venv/bin/python tools/new_challenge.py <id> --title "<title>" --emoji <emoji> --model "<model(s)>" [--season <season-id>] [--bonus]
```

This creates `challenges/<id>/challenge.md`, `<judges>/<id>/evaluator.py` and the season entry. It never overwrites.

## 3. Write the public brief (`challenges/<id>/challenge.md`)

Replace every TODO. Keep the existing section headings, because the website parses them. List the criteria names
under **How the secret judge scores it** as `` - `name` `` bullets. Put public input data (puzzles, scenarios, lists)
in `challenges/<id>/*.json` and link it from the brief.

## 4. Write the secret judge (`<judges>/<id>/evaluator.py`), including the evaluation prompt

- **Checks** (0..1): deterministic and cheap, such as exact spelling, schema validity, duration, constraint solver or
  hidden unit tests. Use `GATES` for must-pass checks.
- **RUBRIC**: the evaluation prompt. Write one entry per judged criterion, describing *observable* evidence for a 5 vs a 1.
  Avoid vague words like "good" or "creative" on their own.
- **PERSONA**: a fun judge character for the verdict line, such as "a dramatic baking-show host who loves a comeback".
- **Judge model**: `evaluator_kit.JUDGE_MODEL` by default. It must be **different from the guest model** being judged;
  pass `model=` to `judge()` if the guest is the default judge.
- **WEIGHTS**: keys must exactly match the published criteria names; total roughly 100. Checks usually 30–60.
- **Hidden data** (gold answers, hidden tests) stays in the judges repo. Read public data via `CHALLENGE_DIR`.
- Never put judge wording, weights or hidden tests in the public repo; `.gitignore` blocks `challenges/*/evaluator.py`.

## 5. Write the recipe

Add a `"<id>": dict(emoji=…, title=…, model=…, brief=…, what=…, how=…, when=…, cells=[…])` entry to `RECIPES` in
`tools/build_recipes.py`. Follow the pattern of a similar challenge:

1. **🍽️ Your recipe** cell: the knobs learners change (prompt, model, settings).
2. Cook with `k.chat` / `k.decide` / the MAI image or fal video helpers in `recipes/lib/`.
3. Score with `score = judge.evaluate(k, {...})` then `show_scorecard(score)`.
4. Save with `k.submit(CHALLENGE, {files}, {meta}, score)`.

Then generate and cook the notebook live (this calls Foundry and saves outputs):

```bash
.venv/bin/python tools/build_recipes.py <id>
DEMO_MODE=live tools/cook.sh <id>
```

## 6. Verify and publish

```bash
.venv/bin/python tools/new_challenge.py --check <id>     # must print "✓ ready"
.venv/bin/python tools/hall_of_fame.py
cd web && npm run build                                   # new card appears under its season
```

Open the website (`npm run dev`) and check the challenge page shows the brief, criteria and host solution. Optionally
add `social/posts/<NN>-<slug>.json` and `social/captions/<NN>-<slug>.md`, then render the social videos.

Commit to **both** repos with short messages:

- `model-potluck-judges`: `Add <id> judge`
- `model-potluck`: `Add <id> challenge`

Pushing `main` redeploys the site through `.github/workflows/deploy-web.yml`.
