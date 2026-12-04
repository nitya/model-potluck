# Day 10: Flight Cancelled. Still Getting Home For Dinner. ✈️

> 😂 *Me explaining why I'm arriving with a chilly bin of pavlova.*

| | |
|---|---|
| 🤖 **Guest model** | Decision-1.1 → GPT-6.2 Astra (only when unsure) |
| 🧪 **Starter recipe** | [`recipes/day-10-flight-cancelled/day-10-flight-cancelled.ipynb`](../../recipes/day-10-flight-cancelled/day-10-flight-cancelled.ipynb) |
| 🆔 **Challenge id** | `day-10-flight-cancelled` |

## 🎯 The challenge

Three cancelled flights (see `scenarios.json`): rebook, train, bus, rental, cousin's carpool, or a video call? Decide fast, and only pay for deep reasoning when the decision model is unsure.

## 🧠 What you'll learn

- **WHAT:** Decide vs reason
- **HOW:** Decision model picks; a reasoning model writes the plan, and only steps in on low confidence
- **WHEN:** Cheap typed decisions first; escalate when unsure

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `picked_best (hidden labels)`
- `on_time`
- `escalation_budget`
- `plan_clear`
- `plan_funny`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/day-10-flight-cancelled/<UTC timestamp>-<submitter>/` with a `meta.json`.

- [`scenarios.json`](scenarios.json): the public data for this challenge

## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
