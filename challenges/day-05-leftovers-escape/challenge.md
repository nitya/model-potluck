# Day 5: The Leftovers Escape 🥡

> 😂 *Ocean's Eleven, but it's dumplings.*

| | |
|---|---|
| 🤖 **Guest model** | Fal-MiniMax-H3-Max (reference-to-video) |
| 🧪 **Starter recipe** | [`recipes/day-05-leftovers-escape/day-05-leftovers-escape.ipynb`](../../recipes/day-05-leftovers-escape/day-05-leftovers-escape.ipynb) |
| 🆔 **Challenge id** | `day-05-leftovers-escape` |

## 🎯 The challenge

The leftovers plan a heist out of the fridge before someone makes "leftover surprise". Lock the cast with reference images, then direct the beats.

## 🧠 What you'll learn

- **WHAT:** Reference-to-video
- **HOW:** Make a cast sheet with MAI-Image, then refer to it as Image 1 in the video prompt
- **WHEN:** When characters must look the same as your stills

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `length_ok`
- `has_audio`
- `cast_matches_references`
- `storyboard_adherence`
- `comedic_timing`
- `heist_energy`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/day-05-leftovers-escape/<UTC timestamp>-<submitter>/` with a `meta.json`.


## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
