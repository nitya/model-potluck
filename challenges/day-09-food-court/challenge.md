# Day 9: Food Court: Is It A Sandwich? ⚖️

> 😂 *Ask the model if a hot dog is a sandwich: 45% yes. Ask it another way: 57%. Discuss.*

| | |
|---|---|
| 🤖 **Guest model** | Decision-1.1 (+ GPT-6.2 Sol writes the ruling) |
| 🧪 **Starter recipe** | [`recipes/day-09-food-court/day-09-food-court.ipynb`](../../recipes/day-09-food-court/day-09-food-court.ipynb) |
| 🆔 **Challenge id** | `day-09-food-court` |

## 🎯 The challenge

Bring the great food debates to court. The decision model answers yes/no **with a probability**. Ask each case two ways and see if it changes its mind. See `docket.json`.

## 🧠 What you'll learn

- **WHAT:** Typed answers with probabilities, not prose
- **HOW:** One `noul` (yes/no) question per request, with the case spelled out in the `state`
- **WHEN:** Gating, routing and classification where you act on a probability

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `agrees_with_poll (a hidden community poll)`
- `consistent_under_paraphrase`
- `decisive`
- `ruling_is_funny`
- `ruling_is_kind`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/day-09-food-court/<UTC timestamp>-<submitter>/` with a `meta.json`.

- [`docket.json`](docket.json): the public data for this challenge

## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
