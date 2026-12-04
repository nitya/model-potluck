# Day 6: Stump the Transcriber: The Loudest Kitchen 🔊

> 😂 *Leaderboard: loudest kitchen that still got 95%.*

| | |
|---|---|
| 🤖 **Guest model** | MAI-Transcribe-2-Streaming vs gpt-transcribe (test voices: GPT-Realtime-2.1) |
| 🧪 **Starter recipe** | [`recipes/day-06-loudest-kitchen/day-06-loudest-kitchen.ipynb`](../../recipes/day-06-loudest-kitchen/day-06-loudest-kitchen.ipynb) |
| 🆔 **Challenge id** | `day-06-loudest-kitchen` |

## 🎯 The challenge

Read a recipe while the kitchen does its worst: pressure cooker, blender, three people talking at once. Find the noise level that finally breaks it.

## 🧠 What you'll learn

- **WHAT:** Speech-to-text under noise: streaming vs batch
- **HOW:** Voice a script, mix synthetic kitchen noise at known levels (+20 dB → −10 dB), give batch the dish names as hints
- **WHEN:** Streaming for live captions in under a second; batch with hints when you can wait for the clip

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `word_accuracy`
- `dish_name_accuracy`
- `loudest_kitchen_that_passed`
- `kitchen_chaos`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/day-06-loudest-kitchen/<UTC timestamp>-<submitter>/` with a `meta.json`.


## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
