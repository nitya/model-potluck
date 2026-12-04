# Bonus: The Potluck App 💻

> 😂 *It's all dessert. It's always all dessert.*

| | |
|---|---|
| 🤖 **Guest model** | MAI-Code-1.1-Flash vs GPT-6.2 Sol (or bring your own from GitHub Copilot) |
| 🧪 **Starter recipe** | [`recipes/day-13-potluck-app/day-13-potluck-app.ipynb`](../../recipes/day-13-potluck-app/day-13-potluck-app.ipynb) |
| 🆔 **Challenge id** | `day-13-potluck-app` |

## 🎯 The challenge

Build a "who's bringing what?" app in one prompt: no duplicate dishes, dietary tags, and a nudge when nobody brings dessert.

## 🧠 What you'll learn

- **WHAT:** Code generation against hidden tests
- **HOW:** One prompt with the public spec (`spec.md`), then hidden tests, accessibility checks and a screenshot judge
- **WHEN:** Small fast coding models for small, well-specified apps; a bigger model when the spec is fuzzy

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `hidden_tests_pass`
- `accessible`
- `usability (screenshot judge)`
- `readable_code`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/day-13-potluck-app/<UTC timestamp>-<submitter>/` with a `meta.json`.


## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
