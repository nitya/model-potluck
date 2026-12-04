# Day 2: Pinterest vs. Reality: Potluck Edition 🍰

> 😂 *Nailed it.*

| | |
|---|---|
| 🤖 **Guest model** | MAI-Image-2.7 (reference edit) |
| 🧪 **Starter recipe** | [`recipes/day-02-pinterest-vs-reality/day-02-pinterest-vs-reality.ipynb`](../../recipes/day-02-pinterest-vs-reality/day-02-pinterest-vs-reality.ipynb) |
| 🆔 **Challenge id** | `day-02-pinterest-vs-reality` |

## 🎯 The challenge

Make the dish you *promised* and the dish you *brought*. Same plate, same table, same lighting. Only the dish falls apart.

## 🧠 What you'll learn

- **WHAT:** Reference-guided image editing
- **HOW:** Generate once, then edit with the first image as the reference
- **WHEN:** Edit (don't re-generate) when you need things to stay the same

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `scene_consistency (pixel check around the plate)`
- `comedic_contrast`
- `same_dish_recognizable`
- `same_setting`
- `photo_realism`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/day-02-pinterest-vs-reality/<UTC timestamp>-<submitter>/` with a `meta.json`.


## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
