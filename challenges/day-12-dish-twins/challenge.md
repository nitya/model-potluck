# Day 12: Dish Twins Around The World 🌍

> 😂 *We're all just wrapping things in dough.*

| | |
|---|---|
| 🤖 **Guest model** | Cohere Embed v4 → Cohere Rerank v5 Pro → Cohere Command A |
| 🧪 **Starter recipe** | [`recipes/day-12-dish-twins/day-12-dish-twins.ipynb`](../../recipes/day-12-dish-twins/day-12-dish-twins.ipynb) |
| 🆔 **Challenge id** | `day-12-dish-twins` |

## 🎯 The challenge

Tell us your family dish. We find its twin in another kitchen (dumplings ↔ pierogi ↔ momos ↔ empanadas ↔ samosas).

## 🧠 What you'll learn

- **WHAT:** Embeddings and reranking
- **HOW:** Embed → retrieve → rerank → write the story
- **WHEN:** Retrieval when facts matter more than model memory

## 🕵️ How the secret judge scores it

Every entry is scored out of 100 by a three-layer evaluator: deterministic checks, a rubric judge (a *different* model from the one being judged), then a human panel for the Hall of Fame. We publish the criteria names now; the weights and judge prompts stay secret until the finale.

- `ndcg_on_hidden_pairs`
- `grounded`
- `home_cook_would_agree`

## 🍽️ Two ways to play

1. **Bring a dish:** run the recipe, change the prompt, and open a [🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml) issue with your prompt, model, settings and output.
2. **Suggest a prompt:** no Azure needed. Open a [💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml) issue and we'll run it and reply with the output and score.

Hosts save every entry to `submissions/day-12-dish-twins/<UTC timestamp>-<submitter>/` with a `meta.json`.


## 🤝 House rules

Punch at situations, never at people. No real people's likenesses or cloned voices, no religious iconography, no copyrighted characters, songs or choreography. Dietary needs and fasting are constraints to solve, never punchlines.
