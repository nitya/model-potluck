# Day 7: Grandma Measures With Her Heart 👵

> 😂 *Grandma: "some flour." Me: "How much?" Grandma: "Enough."*

| | |
|---|---|
| 🤖 **Guest model** | GPT-Realtime-2.1 → GPT-6.2 Sol → MAI-Image-2.7 (card read back by Mistral OCR 4) |
| 🧪 **Starter recipe** | [`recipes/day-07-grandma-hotline/day-07-grandma-hotline.ipynb`](../../recipes/day-07-grandma-hotline/day-07-grandma-hotline.ipynb) |
| 🆔 **Challenge id** | `day-07-grandma-hotline` |

## 🎯 The challenge

"A handful of this, a pinch of that, cook until it smells right." Call the (synthetic) Grandma Hotline and leave with a printable recipe card.

## 🧠 What you'll learn

- **WHAT:** Realtime voice, then structure, then render
- **HOW:** Converse → JSON recipe → recipe-card image
- **WHEN:** Realtime when you need follow-up questions

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `schema_complete`
- `faithful (no invented ingredients)`
- `coverage`
- `vague_measures_flagged`
- `card_legible`
- `grandma_charm`
- `card_useful`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/day-07-grandma-hotline/<UTC timestamp>-<submitter>/` with a `meta.json`.


## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
