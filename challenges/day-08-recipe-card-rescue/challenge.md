# Day 8: The Stained Recipe Card Rescue 🧾

> 😂 *Archaeologists discover ancient text: "2 cups of ???"*

| | |
|---|---|
| 🤖 **Guest model** | Mistral OCR 4 vs GPT-6.2 Sol (vision) |
| 🧪 **Starter recipe** | [`recipes/day-08-recipe-card-rescue/day-08-recipe-card-rescue.ipynb`](../../recipes/day-08-recipe-card-rescue/day-08-recipe-card-rescue.ipynb) |
| 🆔 **Challenge id** | `day-08-recipe-card-rescue` |

## 🎯 The challenge

A gravy-stained, handwritten, maybe bilingual recipe card. Rescue it into a clean recipe.

## 🧠 What you'll learn

- **WHAT:** Document and handwriting OCR
- **HOW:** OCR → structured recipe
- **WHEN:** An OCR model vs a general vision model for messy documents

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `character_accuracy`
- `ingredient_f1`
- `step_f1`
- `units_preserved`
- `would_cook_from_it`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/day-08-recipe-card-rescue/<UTC timestamp>-<submitter>/` with a `meta.json`.


## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
