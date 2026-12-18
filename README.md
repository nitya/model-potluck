<p align="center"><img src="brand/banner.png" alt="#ModelPotluck banner: a long table of dishes from many cuisines with friends of all ages, made with MAI-Image-2.7" width="100%"></p>

> [!WARNING]
> **Work in progress: not yet ready for public use.** Challenges, solutions, evaluators and the website are still
> being reviewed and may change without notice. Please don't share, submit entries or rely on this content until
> the campaign officially launches.

# 🍲 #ModelPotluck: January Jumpstart

**Everyone brings a dish. Every model brings a skill.**

🚀 **Now serving: Season 1, January Jumpstart** (January 2027): 12 challenges about food, family & friends, plus a bonus.
#ModelPotluck is a year-round series, so new seasons of challenges will drop here throughout the year.

🌐 **Website:** <https://nitya.github.io/model-potluck/> (all challenges, solutions, social posts and a share button) ·
run it locally with [Preview the website](#preview-the-website).

A year-round, inclusive social challenge series. Each day pairs a quirky, meme-able challenge with one of the latest
[Microsoft Foundry](https://ai.azure.com) models from [Model Mondays Season 4](https://aka.ms/model-mondays),
[model-releases](https://aka.ms/model-releases) and [mai-samples](https://aka.ms/mai-samples).
The goal: think about **WHAT** a model can do, **HOW** to prompt it, and **WHEN** to pick it over another.

Every challenge has a **secret evaluator** (part rule checks, part LLM judge) and a **🏆 [Hall of Fame](HALL_OF_FAME.md)**.

## The menu: 🚀 Season 1, January Jumpstart

| Day | Challenge | Model(s) | Starter recipe | Host score |
| --- | --- | --- | --- | --- |
| 1 | [🧶 The Knitwear Nobody Asked For](challenges/day-01-knitwear/challenge.md) | MAI-Image-2.7-Flash → MAI-Image-2.7 | [notebook](recipes/day-01-knitwear/day-01-knitwear.ipynb) | **96.2** |
| 2 | [🍰 Pinterest vs. Reality](challenges/day-02-pinterest-vs-reality/challenge.md) | MAI-Image-2.7 (edit) | [notebook](recipes/day-02-pinterest-vs-reality/day-02-pinterest-vs-reality.ipynb) | **96.2** |
| 3 | [📸 Someone Always Blinks](challenges/day-03-family-photo/challenge.md) | MAI-Image-2.7 | [notebook](recipes/day-03-family-photo/day-03-family-photo.ipynb) | **95.0** |
| 4 | [🦩 The Backyard Dance-Off](challenges/day-04-animal-dance/challenge.md) | Fal-LTX-2.5-Fast → Pro | [notebook](recipes/day-04-animal-dance/day-04-animal-dance.ipynb) | **82.5** |
| 5 | [🥡 The Leftovers Escape](challenges/day-05-leftovers-escape/challenge.md) | Fal-MiniMax-H3-Max | [notebook](recipes/day-05-leftovers-escape/day-05-leftovers-escape.ipynb) | **85.0** |
| 6 | [🔊 The Loudest Kitchen](challenges/day-06-loudest-kitchen/challenge.md) | MAI-Transcribe-2-Streaming vs gpt-transcribe | [notebook](recipes/day-06-loudest-kitchen/day-06-loudest-kitchen.ipynb) | **65.0** |
| 7 | [👵 Grandma Measures With Her Heart](challenges/day-07-grandma-hotline/challenge.md) | gpt-realtime-2.1 → GPT-6.2 Sol → MAI-Image-2.7 | [notebook](recipes/day-07-grandma-hotline/day-07-grandma-hotline.ipynb) | **83.2** |
| 8 | [🧾 Stained Recipe Card Rescue](challenges/day-08-recipe-card-rescue/challenge.md) | Mistral OCR vs GPT-6.2 Sol vision | [notebook](recipes/day-08-recipe-card-rescue/day-08-recipe-card-rescue.ipynb) | **97.5** |
| 9 | [⚖️ Food Court: Is It A Sandwich?](challenges/day-09-food-court/challenge.md) | Decision-1.1 + GPT-6.2 Sol | [notebook](recipes/day-09-food-court/day-09-food-court.ipynb) | **90.9** |
| 10 | [✈️ Flight Cancelled](challenges/day-10-flight-cancelled/challenge.md) | Decision-1.1 → GPT-6.2 Astra | [notebook](recipes/day-10-flight-cancelled/day-10-flight-cancelled.ipynb) | **95.0** |
| 11 | [🪑 Seating Chart Sudoku](challenges/day-11-seating-chart/challenge.md) | GPT-6.2 Sol vs Astra | [notebook](recipes/day-11-seating-chart/day-11-seating-chart.ipynb) | **99.9** |
| 12 | [🌍 Dish Twins Around The World](challenges/day-12-dish-twins/challenge.md) | Cohere Embed v4 + Rerank v5 Pro + Command A | [notebook](recipes/day-12-dish-twins/day-12-dish-twins.ipynb) | **73.6** |
| 🎁 | [💻 The Potluck App](challenges/day-13-potluck-app/challenge.md) | MAI-Code-1.1-Flash vs GPT-6.2 Sol | [notebook](recipes/day-13-potluck-app/day-13-potluck-app.ipynb) | **94.2** |

## How to play

1. **🍲 Bring a dish.** Run a starter recipe (or your own code), make something, and
   [open a *Bring a dish* issue](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml).
   We score it with the secret evaluator and add it to the Hall of Fame.
2. **💡 Try this!** No Azure? [Suggest a prompt](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml)
   and we'll cook it live, score it and post the result.

**House rules:** be kind, celebrate every table. No real people's likenesses, cloned voices, copyrighted songs or
dances, or religious iconography. Food, family and friendship are for everyone.

## What's in the kitchen

```text
challenges/<day>/challenge.md   the public brief: task, constraints, how it's scored
challenges/seasons.json         seasons: which challenges belong to which season (current = January Jumpstart)
challenges/<day>/<data>.json    public inputs some recipes use (puzzle, scenarios, dish list…)
challenges/evaluator_kit.py     shared judge / scoring helpers; loads the secret judges (see below)
recipes/<day>/<day>.ipynb       starter recipe: cook → evaluate → save a submission (saved outputs included)
recipes/<day>/output/           images, videos and JSON from the hosts' run
recipes/lib/                    Kitchen (chat, decide, cache, submit), MAI image + fal video clients
submissions/<day>/<UTC>-<submitter>/meta.json   every scored entry; id = <day>--<UTC>--<submitter>
social/                         social video posts (skill config, posts, captions) + preview pages
social/output/                  rendered posts: <NN>-<day>.mp4 (16:9) + <NN>-<day>-vertical.mp4 (9:16) + index.html
web/                            Astro website (challenges, solutions, social previews, share button)
.devcontainer/                  Python + Node + ffmpeg dev container (Codespaces-ready)
brand/                          banner, palette, brand board (brand/index.html)
tools/                          build_recipes.py · cook.sh · hall_of_fame.py
.github/PLAN.md                 the campaign plan + maintenance guide (adding challenges)
.github/skills/potluck-challenge/  Copilot skill: add a new challenge end to end
CAMPAIGN.md                     launch prep, submission handling, KPIs
```

## Preview the website

`web/` is an [Astro](https://astro.build) site that features every challenge, our solution (outputs, judge
scorecard, prompt), the WHAT/HOW/WHEN guide, the Hall of Fame and all social post previews. It reads
`challenges/`, `submissions/` and `social/` at build time, so it updates whenever you add a submission or render posts.

**Fastest: dev container / Codespaces.** Open the repo in VS Code → *Reopen in Container* (or **Code → Codespaces**).
`.devcontainer/` installs Python 3.12, Node 22, ffmpeg, Azure CLI and all dependencies, then:

```bash
cd web && npm run dev          # → http://localhost:4321/model-potluck/
```

**Locally** (Node 20+):

```bash
cd web
npm install
npm run dev                    # syncs media into web/public/media, then serves with hot reload
npm run build && npm run preview   # production build in web/dist
```

| Page | What you'll see |
| --- | --- |
| `/` | Banner, the menu grouped by season (January Jumpstart first), WHAT · HOW · WHEN table |
| `/challenges/<day>/` | Brief, judge criteria, our solution (images, video, audio, transcripts, scores), the 16:9 + 9:16 social videos, suggested caption, CTAs |
| `/social/` | Every rendered social post with downloads and share buttons |
| `/hall-of-fame/` | Leaderboard built from `submissions/*/*/meta.json` |
| `/guide/` | How to play, how the secret judge works, which model when |
| `/privacy/` | Cookies and analytics notice |

**📣 Share button.** Every page has a share menu: native device share (mobile), X, LinkedIn, Bluesky, Threads,
Facebook, Reddit, *Copy link* and *Copy post caption* (from `social/captions/`). Links always point to the hosted
site, set by `SITE_URL` + `BASE_PATH` (defaults: `https://nitya.github.io` + `/model-potluck`), and each challenge
page sets `og:image` to its solution so link previews look great.

**📊 Analytics + cookie banner.** Set a GA4 measurement ID and the site adds Google Analytics behind a cookie
preference banner (Accept / Reject / Manage, a *Cookie preferences* footer link, Global Privacy Control respected).
Google's script only loads after a visitor opts in, and share-button clicks are tracked as `share` events.
No ID means no analytics and no banner. Set `PUBLIC_GA_ID` as an Actions variable or secret; the workflow accepts
either (a variable is preferable because the measurement ID is public in the built HTML). Locally:
`PUBLIC_GA_ID=G-XXXXXXXXXX npm run build`. See `/privacy/`.

**Hosting.** `.github/workflows/deploy-web.yml` builds and deploys to GitHub Pages on every push to `main`
that touches the site or its data. One-time setup: *Settings → Pages → Source: GitHub Actions*.
Pages on a private repo needs a paid plan, and the site is public once published. To host elsewhere (Azure Static
Web Apps, Netlify…), run `SITE_URL=https://your.host BASE_PATH=/ npm run build` and upload `web/dist`.

## Add a new season

#ModelPotluck is built to serve new seasons all year. To add one:

1. Add each challenge as `challenges/<id>/challenge.md`, using an existing one as a template. IDs look like `day-NN-<slug>`
   (or another `<prefix>-NN-<slug>`); the number is the day within its season.
2. Write its judge as `<id>/evaluator.py` in the private `model-potluck-judges` repo.
3. Add a recipe in `tools/build_recipes.py`, run `python tools/build_recipes.py`, then cook it with `tools/cook.sh <id>`.
4. Register the season in `challenges/seasons.json` (`id`, `number`, `title`, `emoji`, `tagline`, `start`, `end`,
   `challenges`, `bonus`) and set `current` to it. The website groups the menu by season and labels the newest
   "Now serving".
5. Optional: add `social/posts/<NN>-<slug>.json` and a caption, then render the social videos.

## Run the recipes

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env          # set MICROSOFT_FOUNDRY_ENDPOINT
az login                      # Entra ID auth, no keys
tools/cook.sh day-01-knitwear # execute a notebook in place
python tools/hall_of_fame.py  # rebuild the leaderboard
```

**🕵️ Secret judges.** Each challenge's judge (weights, rubric wording, judge persona, hidden tests) lives in the
**private** [`nitya/model-potluck-judges`](https://github.com/nitya/model-potluck-judges) repo so entries can't be tuned
to it. Hosts clone it next to this repo (or set `POTLUCK_JUDGES=/path/to/model-potluck-judges`). Without it, the
notebooks still cook everything; the evaluate cell explains how to get scored with a *Bring a dish* issue.

- `DEMO_MODE=replay` reuses saved outputs (no Azure calls); `DEMO_MODE=live` calls the models.
- Notebooks are generated from `tools/build_recipes.py`. Edit there, then `python tools/build_recipes.py`.
- Each notebook ends with a scorecard and a saved submission, so they can move to
  [model-releases](https://aka.ms/model-releases) as-is.

## Social amplification

- `social/posts/*.json` + `social/captions/*.md`: one short video post per recipe, built with the
  `social-video-posts` skill from [nitya/my-skills](https://github.com/nitya/my-skills) using **saved outputs only**.
  Render: `node <skill>/engine/cli.mjs render --project social` → `social/output/*.mp4` (16:9 + 9:16) and an index page.
- `social/theme.json`: the #ModelPotluck theme (Rice, Black Sesame, Chili, Saffron, Cardamom, Ube, Pomegranate;
  Fredoka, Nunito, JetBrains Mono). See `brand/index.html`.
- `social/output/`: all 26 rendered videos (13 posts × 16:9 + 9:16) are committed; open `social/output/index.html` or the website's `/social/` page.
- `social/preview/day-01-knitwear.html`, `day-04-animal-dance.html`: interactive one-challenge reference cards (brief → outcome → 9:16 storyboard → CTA).

*Results vary run to run. Scores are from our saved runs. Some models are in preview.*
