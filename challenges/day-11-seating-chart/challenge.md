# Day 11: Seating Chart Sudoku 🪑

> 😂 *Wedding planners hate this one trick.*

| | |
|---|---|
| 🤖 **Guest model** | GPT-6.2 Sol vs GPT-6.2 Astra |
| 🧪 **Starter recipe** | [`recipes/day-11-seating-chart/day-11-seating-chart.ipynb`](../../recipes/day-11-seating-chart/day-11-seating-chart.ipynb) |
| 🆔 **Challenge id** | `day-11-seating-chart` |

## 🎯 The challenge

Seat 14 guests at a round table (see `puzzle.json`): the aunties together, the opinionated cousins apart, the toddler away from the hot dishes and the grill-master, the guest breaking a fast nearest the kitchen.

## 🧠 What you'll learn

- **WHAT:** Constraint reasoning with a verifier
- **HOW:** Structured JSON answer, checked by code (not by a judge)
- **WHEN:** Pay for more reasoning only when the cheaper model fails the checker

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `constraints_met (12 published checks)`
- `everyone_seated`
- `efficiency (fewer tokens wins ties)`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/day-11-seating-chart/<UTC timestamp>-<submitter>/` with a `meta.json`.

- [`puzzle.json`](puzzle.json): the public data for this challenge

## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
