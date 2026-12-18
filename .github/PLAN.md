# 🍲 #ModelPotluck · Plan of action

> Status: all 13 starter recipes are built and cooked live (see README). Where a planned model wasn't available we used the closest deployable model: MAI-Realtime → gpt-realtime-2.1, MAI-Voice → gpt-realtime-2.1 voices, MAI-Code-2-Flash → MAI-Code-1.1-Flash, Cohere Rerank v4 → Rerank v5 Pro, Command A+ → Command A.

# — Season 1: January Jumpstart (Food, Family & Friends, with Models)

> #ModelPotluck is a year-round series. January Jumpstart is the first season; later seasons reuse this plan and the
> [🛠️ Maintenance](#-maintenance-adding-new-challenges) workflow below.

> **Everyone brings a dish. Every model brings a skill.**
> A playful, inclusive social campaign where each day serves a quirky, meme-able challenge solved by one model we covered in
> [Model Releases](https://aka.ms/model-releases), [MAI Samples](https://aka.ms/mai-samples), and
> [Model Mondays Season 4](https://aka.ms/model-mondays).

---

## 1. Why a "Potluck"?

- **Inclusive by design** — potlucks exist in almost every culture, faith, and family (chosen or otherwise). No single holiday is centered.
- **Food, family & friendship** — every challenge is a familiar, universal gathering moment: the noisy kitchen, the cancelled flight, the seating chart, the mystery leftovers, the relative who "measures with their heart."
- **Teaching metaphor** — each model is a guest who brings one dish (capability). Learners discover **WHAT** each model can do, **HOW** to call it, and **WHEN** to pick it over another guest.

### Inclusivity guardrails (apply to every post)

| Do | Avoid |
|---|---|
| Punch at *situations* (chaos, travel, noise, leftovers) | Jokes about any culture, faith, accent, body, or diet |
| Rotate cuisines globally (jollof, dumplings, biryani, tamales, pierogi, injera, mochi, latkes, baklava…) | Religious iconography or "default" holiday imagery |
| Note dietary diversity (halal, kosher, vegan, nut-free, fasting schedules) as *constraints to solve*, never as punchlines | Real people's likeness or cloned voices |
| Mention southern-hemisphere summer gatherings too | "Holiday = winter" assumptions |
| Use synthetic grandma/relatives in our notebooks | Asking people to upload private family recordings without consent |

---

## 2. Model menu (sources reviewed)

| Guest (model) | Source | Dish it brings |
|---|---|---|
| **MAI-Image-2.7 / 2.7-Flash** | MAI samples (`mai-image-sketch-to-product`), MAI image family walkthrough | Sketch-to-image, legible in-image text, reference edits, character consistency; Flash = drafts, 2.7 = finals |
| **Fal-MiniMax-H3-Max (+Turbo)** | model-releases | Reference-to-video (up to 12 images/clips/audio), first/mid/last frames |
| **Fal-LTX-2.5-Pro / Fast** | model-releases | Camera presets, legible text / fast 4K drafts up to 20 s |
| **MAI-Transcribe-2** | model-releases + `mai-transcribe-diarization-and-noise` sample | Noisy, multilingual audio; diarization; word timestamps; keyword biasing |
| **MAI-Voice-2.1 / 2.1-Flash** | MAI samples (`mai-voice-text-to-speech`, podcast studio) | Expressive, multilingual, long-form speech; SSML styles |
| **MAI-Realtime-1** | MAI samples | Live speech-to-speech conversation (voice agents) |
| **Decision-1.1** | Decision Models primer, podcast studio sample | Typed answers: choice / score / boolean **with probabilities** |
| **Model Router** | S4E3 + capsule | Picks the right-sized model per request; cost vs quality |
| **GPT-6.2 Astra / GPT-6.2 Sol, MAI-Thinking-1** | S4E6 + GA in Foundry Nov 17, 2026; MAI samples | Astra = deep reasoning, Sol = fast production agent; MAI-Thinking-1 = MAI reasoning |
| **Cohere Embed v4 + Rerank v4 + Command A+** | S4E2 | Multimodal search, reranking, grounded answers |
| **Mistral OCR-4** | S4E7 | Messy document / handwriting extraction |
| **MAI-Code-2 / 2-Flash, Claude** | S4E1, S4E5 | Build tiny apps; tool integrations |
| **Fara 1.5** (Foundry Labs) | S4E4 | Small computer-use model for browser tasks *(stretch / demo only)* |

---

## 3. The January Jumpstart menu (12 days + bonus)

Each day = **one challenge + one model + one notebook + one secret evaluator.**
Format: 🎯 Challenge · 🤖 Model · 🧠 WHAT/HOW/WHEN lesson · 🕵️ Secret evaluator · 😂 Meme hook

### Day 1 — "The Knitwear Nobody Asked For" 🧶
- 🎯 Design the most gloriously chaotic family-gathering sweater. It **must** include a knitted food pun (e.g., "DUMPLING SEASON", "I'M JUST HERE FOR THE JOLLOF").
- 🤖 MAI-Image-2.7-Flash (drafts) → MAI-Image-2.7 (final). Twist: start from a napkin sketch (`mai-image-sketch-to-product` pattern).
- 🧠 WHAT: sketch-to-image + legible in-image text. HOW: sketch → Flash drafts → 2.7 final. WHEN: Flash for iteration volume, 2.7 when text and detail matter.
- 🕵️ Evaluator: (a) OCR check that the pun is spelled correctly, (b) vision-LLM judge rubric: *intentional ugliness*, *knit realism*, *pun quality*, *prompt adherence* (1–5 each), (c) cost per accepted image.
- 😂 "Rate my sweater 1–10, be honest" meme.

### Day 2 — "Pinterest vs. Reality: Potluck Edition" 🍰
- 🎯 Generate a side-by-side: the dish you *promised* vs. the dish you *brought*. Same plate, same table, same lighting.
- 🤖 MAI-Image-2.7 with reference edits
- 🧠 WHAT: reference-guided editing. HOW: generate once, then edit with the first image as reference. WHEN: edits beat re-generation when you need consistency.
- 🕵️ Evaluator: consistency score (same plate/table/background — embedding similarity outside the dish mask) + judge for comedic contrast + "is it still recognizably the same dish?"
- 😂 "Nailed it."

### Day 3 — "The Family Photo Where Someone Always Blinks" 📸
- 🎯 Create a 4-panel story of the same (fictional) family + pet across a gathering: arrival, cooking chaos, food coma, group photo.
- 🤖 MAI-Image-2.7 (character consistency — see the 27-case consistency matrix in the MAI-Image family walkthrough)
- 🧠 WHAT: character consistency. HOW: anchor references + locked descriptors. WHEN: storyboards, comics, brand mascots.
- 🕵️ Evaluator: face/character embedding similarity across panels, pet consistency, prop continuity, judge for storytelling.
- 😂 "Me at 2pm vs me at 9pm" format.

### Day 4 — "Animal × Dance Meme × Dinner Party" 🦙💃
- 🎯 Two animals recreate a famous party-dance meme outdoors: one teaches, one copies badly. (A flamingo teaching a peacock the Macarena, with tail-feather jazz hands, anyone?)
- 🤖 Fal-LTX-2.5-Fast (cheap drafts) → Fal-LTX-2.5-Pro (final with native audio and a camera move). *Kling V3 Pro isn't offered in our Foundry region, so LTX Pro takes the final.*
- 🧠 WHAT: text/image-to-video with audio. HOW: draft fast, finalize cinematic. WHEN: Fast for exploring ideas, Pro for the shareable cut.
- 🕵️ Evaluator: sample N frames → vision judge on *subject identity stable*, *dance recognizable*, *physics weirdness (bonus points if funny, penalty if broken)*, *setting matches*; audio-beat alignment score; cost per second.
- 😂 Use original dance *descriptions*, not copyrighted songs/choreography names, to stay safe.

### Day 5 — "The Leftovers Escape" 🥡🎬
- 🎯 A multi-shot heist movie: tonight's leftovers plan their escape from the fridge before someone makes "leftover surprise."
- 🤖 Fal-MiniMax-H3-Max (reference-to-video from a MAI-Image-2.7 cast sheet)
- 🧠 WHAT: multi-shot + references. HOW: storyboard prompts with locked characters. WHEN: narrative continuity vs one-shot clips.
- 🕵️ Evaluator: shot-to-shot character consistency, storyboard adherence (does shot N match beat N?), judge for comedic timing.
- 😂 "Ocean's Eleven but it's dumplings."

### Day 6 — "Stump the Transcriber: The Loudest Kitchen" 🔊
- 🎯 Read a short recipe while the kitchen does its worst: pressure-cooker whistle, blender, kids, a relative narrating football, three people talking at once. Can the model still get it?
- 🤖 MAI-Transcribe-2 (diarization, noise, keyword biasing)
- 🧠 WHAT: robust ASR. HOW: add keyword hints for dish names (jollof, tteokbokki, pierogi, injera). WHEN: noisy multi-speaker audio vs clean dictation.
- 🕵️ Evaluator: WER vs. hidden reference script, **dish-name accuracy** (with vs without biasing), diarization error rate ("who said *add more salt*?"). Notebook generates ground truth by synthesizing speech with MAI-Voice-2.1 and mixing noise at controlled SNR levels — the challenge is to find the noise level that breaks it.
- 😂 "Leaderboard: Loudest Kitchen That Still Got 95%."

### Day 7 — "Grandma Measures With Her Heart" 👵📇
- 🎯 Voice note: "a handful of this, a pinch of that, cook until it smells right." Turn it into a printable recipe card.
- 🤖 MAI-Realtime-1 (a live "Grandma Hotline" that asks follow-ups like *"how big is your handful?"*) → GPT-6.2 Sol (structure to JSON) → MAI-Image-2.7 (render the card)
- 🧠 WHAT: realtime voice + multi-model pipeline. HOW: converse → structure → render. WHEN: realtime when clarification matters; batch transcription (Day 6) when it doesn't.
- 🕵️ Evaluator: JSON schema completeness, **faithfulness** (no invented ingredients — checked against transcript), vague measures flagged rather than guessed, card text legible (OCR round-trip).
- 😂 "Grandma: 'some flour.' Me: 'How much?' Grandma: 'Enough.'" (Use a synthetic grandma voice in our sample.)

### Day 8 — "The Stained Recipe Card Rescue" 🧾
- 🎯 A gravy-stained, handwritten, maybe multilingual recipe card. Extract it into a clean recipe.
- 🤖 Mistral OCR-4
- 🧠 WHAT: document/handwriting OCR. HOW: OCR → structure. WHEN: OCR model vs. general vision model for messy docs.
- 🕵️ Evaluator: character accuracy vs. ground truth, ingredient/step F1, units preserved. We provide synthetic "stained" cards (generated with MAI-Image-2.7) so ground truth is known.
- 😂 "Archaeologists discover ancient text: '2 cups of ???'"

### Day 9 — "Food Court: Is It A Sandwich?" ⚖️🌮
- 🎯 Submit the great food debates: Is a hot dog a sandwich? Is cereal soup? Is a dumpling a ravioli? Is a taco a sandwich? Is pizza a pie?
- 🤖 Decision-1.1 (boolean/choice/score with probabilities)
- 🧠 WHAT: typed answers, not prose. HOW: define questions + criteria. WHEN: classification/gating/routing where you need a probability to act on.
- 🕵️ Evaluator: agreement with a **community poll** (we run the poll, model doesn't see it), calibration (do 70% answers match 70% of voters?), consistency under paraphrase.
- 😂 "Ask the model if a hot dog is a sandwich: 45% yes. Ask it another way: 57%. Discuss." (from our saved run)

### Day 10 — "Flight Cancelled. Still Getting Home For Dinner." ✈️🚆
- 🎯 Your flight is cancelled. Options: rebook, train, rental car, carpool with a cousin, or join dinner by video call. What should you do?
- 🤖 Decision-1.1 for the choice + GPT-6.2 Astra / MAI-Thinking-1 for the plan (Contoso Travel scenario data)
- 🧠 WHAT: decide vs. reason. HOW: decision model picks; reasoning model explains. WHEN: decision model for the fast typed call, reasoning model only when uncertain.
- 🕵️ Evaluator: hidden "best option" labels per scenario, plan feasibility check (times/connections valid), cost/latency of the pipeline.
- 😂 "Me explaining to my family why I'm arriving by tractor."

### Day 11 — "Seating Chart Sudoku" 🪑🧩
- 🎯 Seat 14 guests with constraints: the cousins who can't discuss politics, the toddler who only eats beige food, the vegan next to the grill-master, the two aunties who must sit together, accessibility needs, someone fasting until sunset.
- 🤖 Reasoning models (GPT-6.2 Astra vs GPT-6.2 Sol vs MAI-Thinking-1) — via **Model Router**
- 🧠 WHAT: constraint reasoning. HOW: structured output + verifier. WHEN: pay for reasoning only when the puzzle is hard — router decides.
- 🕵️ Evaluator: **deterministic constraint checker** (pass/fail per constraint) + tokens/cost. Hall of Fame = cheapest valid solution.
- 😂 "Wedding planners hate this one trick."

### Day 12 — "Dish Twins Around The World" 🌍🥟
- 🎯 Tell us your family dish. We find its "twin" in another culture (dumplings ↔ pierogi ↔ momos ↔ empanadas ↔ samosas).
- 🤖 Cohere Embed v4 (multimodal) + Rerank v4 + Command A+ for the story
- 🧠 WHAT: embeddings and reranking. HOW: embed → retrieve → rerank → generate. WHEN: retrieval over memorized model knowledge.
- 🕵️ Evaluator: nDCG on a hidden labeled set of dish-twin pairs, grounded-answer faithfulness, judge for "would a home cook agree?"
- 😂 Wholesome finale: "We're all just wrapping things in dough."

### 🎁 Bonus / Finale — "The Potluck App" 💻
- Build a "Who's bringing what?" mini-app in one prompt using GitHub Copilot with **MAI-Code-2-Flash** (or MAI-Code-2 / Claude). Evaluator: hidden test suite + Playwright screenshot judged for usability.
- Finale post: **Reveal the secret evaluators** (publish the rubrics + code) and announce the Hall of Fame. Tease the next #ModelPotluck season.

---

## 4. The Secret Evaluator framework

Every day uses the same 3-layer evaluator so it's teachable and repeatable:

| Layer | What | Examples |
|---|---|---|
| **1. Deterministic checks** | Cheap, objective, ungameable | OCR spelling, JSON schema, constraint checker, WER, nDCG, test suite |
| **2. Model-as-judge** | Rubric scoring 1–5 with a vision/text judge (different model than the one being judged) | Ugliness, comedic timing, faithfulness, storytelling |
| **3. Human panel** | 3 hosts pick "Judge's Pick" from top-5 | Vibes, creativity, community favorite |

**Score** = weighted sum (weights hidden until finale) + small **efficiency bonus** (cost/latency) to reinforce *WHEN to pick which model*.

**What's "secret"?** Criteria *names* are published day 1 (transparency); weights, judge prompts, and hidden test sets stay private until the finale (prevents gaming). Finale post teaches **how to build your own evaluator** — the real lesson.

### Hall of Fame categories
- 🏆 **Judge's Pick** (highest overall)
- 😈 **Most Cursed** (highest "weirdness" score that still passes adherence)
- 🧱 **Stumped the Model** (best failure case — celebrates finding limits)
- 💸 **Cheapest Win** (lowest cost passing threshold)
- 🧠 **Best Prompt Craft** (biggest score lift from prompt changes alone)
- 🌍 **Best Dish Twin / Cultural Share** (community vote)

---

## 5. Community mechanics (GitHub)

**Repo:** [`nitya/model-potluck`](https://github.com/nitya/model-potluck) (see the README for the layout):
`challenges/` (briefs + secret evaluators) · `recipes/` (one notebook per day) · `submissions/` (`<challenge>/<UTC>-<submitter>/meta.json`) · `social/` (video posts, captions, previews) · `.github/ISSUE_TEMPLATE/` (🍲 Bring a dish, 💡 Try this!).

**Two ways to play**
1. **Bring a dish** — run the notebook, submit your creation via issue template (prompt, model, settings, output).
2. **Suggest a prompt** — no Azure needed. Maintainers label `potluck:approved`, a GitHub Action runs the model + evaluator and comments the output + score. Best ones featured in a weekly "Leftovers" recap post.

**Guardrails for submissions**
- Labels-gated runs (no auto-run on arbitrary issues) to control cost and abuse.
- Content safety filters on, no real people/celebrity likeness, no voice cloning of real people, no copyrighted characters/songs.
- Code of conduct reminder in every template; moderators remove anything that mocks a culture or faith.

---

## 6. Post template (per day)

```
🍲 #ModelPotluck Day {N}: {Title} {emoji}

{One-line funny setup}

🤖 Today's guest: {Model}
🎯 Challenge: {challenge in 1–2 lines}
🧠 Learn: WHAT it does · HOW to call it · WHEN to pick it

▶️ Notebook: {link}
🍽️ Submit your dish or suggest a prompt: {issue link}
🕵️ Our secret judge is watching… Hall of Fame Friday.

#ModelPotluck #MicrosoftFoundry #ModelMondays
```

Each post includes: 1 hero image/video (our solution), 1 "fail" outtake (relatable + teaches limits), alt text for every image.

---

## 7. Proposed schedule (weekdays, light around major holidays)

| Week | Dates | Days |
|---|---|---|
| Week 1 — *Appetizers (Image & Video)* | Mon Jan 4 – Fri Jan 8, 2027 | Days 1–5, Fri: Hall of Fame #1 |
| Week 2 — *Main Course (Speech, Documents, Decisions)* | Mon Jan 11 – Fri Jan 15 | Days 6–10, Fri: Hall of Fame #2 |
| — holiday — | Mon Jan 18 | No post (Martin Luther King Jr. Day); community recap only |
| Week 3 — *Dessert (Reason & Retrieve)* | Tue Jan 19 – Wed Jan 20 | Days 11–12 |
| Finale | Thu Jan 21 – Fri Jan 22 | Bonus app (Thu), evaluator reveal + Hall of Fame + next-season teaser (Fri) |

---

## 8. Production checklist

- [ ] Confirm availability/regions/quota for the newest models: MAI-Image-2.7, MAI-Voice-2.1, MAI-Realtime-1, GPT-6.2 Astra/Sol, fal video models, Mistral OCR-4, Decision-1.
- [ ] Build 12 solution notebooks (reuse capsule setup: `setup.ipynb` + `.env`).
- [ ] Build synthetic assets: stained recipe cards, noisy kitchen audio (MAI-Voice + noise mix), dish-twin labeled set, seating puzzles, flight scenarios.
- [ ] Write evaluators (deterministic + judge prompts + weights) and dry-run on 5 internal submissions each.
- [ ] Issue templates + labels + GitHub Action for approved prompt runs; budget cap.
- [ ] Hero images/videos + outtakes + alt text for each day.
- [ ] Inclusivity review of all copy and visuals (diverse reviewers).
- [ ] Hall of Fame page + Friday recap template.

---

## 9. Open questions

1. Repo home: new `model-potluck` repo, or a `campaigns/` folder in `model-releases`?
2. Should "suggest a prompt" runs be fully automated (Action) or batched manually by hosts?
3. Prizes/recognition (badges, livestream shout-out on Season 5 premiere)?
4. Which platforms (LinkedIn, X, Bluesky, Instagram, Discord) — and do we want short video cuts per day?

---

## 🛠️ Maintenance: adding new challenges

#ModelPotluck releases new seasons all year. Use the **`potluck-challenge`** Copilot skill
(`.github/skills/potluck-challenge/SKILL.md`): ask Copilot *"add a potluck challenge about …"* and it walks through
every step below. To do it by hand:

### Where things live

| Piece | Location | Public? |
|---|---|---|
| Season list (which challenges, dates, "now serving") | `challenges/seasons.json` | ✅ |
| Brief, WHAT/HOW/WHEN, published criteria names | `challenges/<id>/challenge.md` | ✅ |
| Public input data (puzzles, scenarios, dish lists) | `challenges/<id>/*.json` | ✅ |
| **Secret judge**: weights, evaluation prompt (rubric + persona), gates, hidden tests and gold answers | `<id>/evaluator.py` in **private** `nitya/model-potluck-judges` | 🔒 |
| Shared judge helpers (`judge`, `combine`, loader) | `challenges/evaluator_kit.py` | ✅ |
| Recipe notebook source | `RECIPES` in `tools/build_recipes.py` → `recipes/<id>/<id>.ipynb` | ✅ |
| Host runs and scorecards | `submissions/<id>/<UTC>-<submitter>/` | ✅ |
| Social post and caption | `social/posts/<NN>-<slug>.json`, `social/captions/<NN>-<slug>.md` | ✅ |

### Steps

1. **Pick the season.** Use the current one in `challenges/seasons.json`, or add a new season object (`id`,
   `number`, `title`, `emoji`, `theme`, `tagline`, `start`, `end`, `challenges`, `bonus`) and point `current` at it.
2. **Scaffold:** `python tools/new_challenge.py <id> --title "…" --emoji 🍜 --model "…" [--season <id>] [--bonus]`.
   This writes the brief template, the judge template in the private repo, and the season entry.
3. **Write the brief.** Fill in the hook, the task, WHAT/HOW/WHEN and the criteria names. Keep the headings, because the website
   parses them.
4. **Write the judge and its evaluation prompt** (see below).
5. **Write the recipe** as a `RECIPES` entry, then `python tools/build_recipes.py <id>` and `DEMO_MODE=live tools/cook.sh <id>`.
6. **Verify:** `python tools/new_challenge.py --check <id>` must print `✓ ready`. Then `python tools/hall_of_fame.py`
   and `cd web && npm run build`.
7. **Social (optional):** add the post JSON and caption, then render the videos with the social-video-posts skill.
8. **Commit both repos**: the judge in `model-potluck-judges`, everything else in `model-potluck`. Pushing `main`
   redeploys the website.

### Writing the evaluation prompt

Each judge scores out of 100 by combining **checks** (deterministic, 0..1) and a **rubric** scored 1..5 by a judge
model. A human panel then picks the Hall of Fame. The prompt that `evaluator_kit.judge()` sends is:

```text
You are {PERSONA}. Score the entry on each criterion from 1 (poor) to 5 (excellent).
Criteria:
- "{criterion}": {RUBRIC[criterion]}
Entry context:
{context the evaluator passes, plus any images}
Return JSON: {"scores": …, "reasons": …, "verdict": "<one kind, funny sentence; never mock a culture, faith, body or accent>"}
```

You control `PERSONA`, `RUBRIC`, the context and the images. Guidelines:

- **Observable criteria.** Describe what a 5 looks like and what a 1 looks like, for example *"5 = every motif is food
  and the pun is readable from across the room; 1 = no food motifs or unreadable text"*. Avoid bare words like "good" or
  "creative".
- **Check it in code where you can.** Use code for spelling, schema, duration, counts, constraint solving and unit tests. Use `GATES` for
  must-pass checks, such as a misspelled pun, which fail the entry whatever the score.
- **A different judge.** The judge model (`JUDGE_MODEL`, default `gpt-6.2-sol`) must differ from the guest model being
  judged.
- **Weights match the brief.** `WEIGHTS` keys must match the published criteria names exactly; `--check` enforces
  this.
- **Keep hidden data hidden.** Gold answers and hidden tests go in the judges repo only. Read public data through
  `CHALLENGE_DIR`.
- **Inclusive by default.** Include an `inclusive` or safety criterion when the output depicts people or cultures.
- **Dry-run.** Score the host run plus one deliberately bad entry. The bad one should fail, and the verdict should be funny
  but kind.

### New season checklist

- [ ] Season entry in `challenges/seasons.json`, with `current` updated
- [ ] Challenges added with the steps above, and all pass `--check`
- [ ] Schedule table and social calendar updated in this file and `CAMPAIGN.md`
- [ ] Model availability and quota confirmed; substitutions noted in the README
