# #ModelPotluck: Campaign Playbook

**Foundry Models Growth program · Season 1: January Jumpstart · 12 days (+1 bonus) of Food, Family & Friends**

#ModelPotluck is a year-round series: January Jumpstart is the first season, and this playbook is reused for every later season (see [Add a new season](README.md#add-a-new-season)).

This playbook explains how #ModelPotluck runs as a social campaign: what it is for, how to prepare the launch, how submissions flow through, and how we judge whether it worked. For the challenge content, see [PLAN.md](.github/PLAN.md). For the website, see [README.md](README.md#preview-the-website).

---

## 1. Why this campaign

| Goal | How the potluck delivers it |
|---|---|
| **Awareness** of the latest Foundry models | Each day puts one guest model (or a pairing) in the spotlight through a funny, shareable result |
| **Education** on WHAT, HOW and WHEN | Every challenge spells out what the model does, how to call it (a notebook recipe), and when to choose it over the alternatives |
| **Activation**, so people actually try the models | A ready-to-run notebook, a public brief and a low-effort way to take part (a GitHub issue) |
| **Community** and user-generated content | Submissions, prompt suggestions, a Hall of Fame and reshares |

The theme is **food, family and friendship**. It is deliberately inclusive of all cultures and faiths: no holiday-specific religious imagery, shared meals from around the world, and humour that comes from relatable situations (the blinking cousin, the stained recipe card), never from people.

## 2. The menu

| Day | Challenge | Guest model(s) | Medium |
|---|---|---|---|
| 1 | The Knitwear Nobody Asked For 🧶 | MAI-Image-2.7-Flash → MAI-Image-2.7 | Image |
| 2 | Pinterest vs. Reality 🍰 | MAI-Image-2.7 (reference edit) | Image |
| 3 | The Family Photo Where Someone Always Blinks 📸 | MAI-Image-2.7 | Image |
| 4 | The Backyard Dance-Off 🦩 | Fal-LTX-2.5-Fast → Fal-LTX-2.5-Pro | Video |
| 5 | The Leftovers Escape 🥡 | Fal-MiniMax-H3-Max | Video |
| 6 | Stump the Transcriber: The Loudest Kitchen 🔊 | GPT-Realtime-2.1 (+ MAI-Streaming test) | Speech |
| 7 | Grandma Measures With Her Heart 👵 | GPT-Realtime-2.1 → GPT-6.2 Sol → MAI-Image-2.7 | Speech → text → image |
| 8 | The Stained Recipe Card Rescue 🧾 | Mistral OCR 4 vs GPT-6.2 Sol | Document AI |
| 9 | Food Court: Is It A Sandwich? ⚖️ | Decision-1.1 + GPT-6.2 Sol | Reasoning |
| 10 | Flight Cancelled. Still Getting Home For Dinner. ✈️ | Decision-1.1 → GPT-6.2 Astra | Decision and routing |
| 11 | Seating Chart Sudoku 🪑 | GPT-6.2 Sol vs GPT-6.2 Astra | Reasoning |
| 12 | Dish Twins Around The World 🌍 | Cohere Embed v4 → Rerank v5 Pro → Command A | Retrieval |
| Bonus | The Potluck App 💻 | MAI-Code-1.1-Flash vs GPT-6.2 Sol | Code |

> **Model substitutions.** These are the models we used because of availability when the campaign was built. Swap them back before launch if access changes.
>
> | Planned | Used instead |
> |---|---|
> | MAI-Realtime / Voice | GPT-Realtime-2.1 (MAI-Streaming tested on Day 6) |
> | MAI-Code-2-Flash | MAI-Code-1.1-Flash |
> | Cohere Rerank v4 | Cohere Rerank v5 Pro |
> | Command A+ | Command A |
> | Mistral OCR (global) | Mistral OCR 4 on DataZone |

## 3. What is in the box

| Asset | Where | Used for |
|---|---|---|
| Challenge briefs, criteria, house rules | `challenges/<id>/challenge.md` | The public rules of each day |
| Secret evaluators | `<id>/evaluator.py` in the private `nitya/model-potluck-judges` repo | Scoring every entry consistently (rubric, checks and an LLM judge) |
| Recipe notebooks | `recipes/` | The host's solution. People can copy it, and it later moves to `model-releases` |
| Host entries | `submissions/<id>/<timestamp>-<submitter>/` | Reference outputs and scorecards |
| Social videos (16:9 + 9:16) | `social/output/` | Ready-to-post clips for each day |
| Captions | `social/captions/` | Hook, CTA and hashtags, copy-paste ready |
| Preview cards | `social/preview/` | Interactive challenge cards |
| Website | `web/` (deployed to GitHub Pages) | The home of the campaign, with share buttons |
| Brand kit | `brand/` | Banner, palette, type and theme board |
| Issue forms | `.github/ISSUE_TEMPLATE/` | `bring-a-dish` (submission) and `try-this` (prompt suggestion) |
| Hall of Fame | `HALL_OF_FAME.md` and `/hall-of-fame` on the site | Leaderboard for each day |

## 4. Launch preparation

### T-3 weeks: content lock
- [ ] Confirm model access and quota in the campaign Foundry project for every guest model. Re-check the substitutions table.
- [ ] Re-cook any notebook whose model version changed: `tools/cook.sh <challenge-id>`. Then rebuild the Hall of Fame with `python tools/hall_of_fame.py`.
- [ ] Legal and brand review of the briefs, the generated media and the captions. Check especially the people likenesses on Day 3 and any brand names in prompts.
- [ ] Responsible AI review: content filters stay on, the evaluators reject unsafe or hateful content, and the house rules ban real people's faces without consent.
- [ ] Decide on prizes or recognition (for example swag, a shout-out in a Model Mondays episode, a feature in the release notes). Write the official rules if prizes have cash value.

### T-2 weeks: platform
- [ ] **Make the repo public**, or mirror it to a public org repo such as `microsoft/model-potluck`. Issues must be open to everyone.
- [ ] Enable **Settings → Pages → Source: GitHub Actions** and confirm `deploy-web.yml` publishes the site.
- [ ] Create the GA4 property and set the `PUBLIC_GA_ID` repo variable (see README). Counts only include visitors who opt in.
- [ ] Set up the custom domain or `aka.ms/model-potluck` short link → the site URL. Update `SITE_URL` if the domain changes.
- [ ] Confirm the labels exist: `submission`, `prompt-suggestion`, `hall-of-fame`, plus `day-01` … `day-13` and `needs-review`.
- [ ] Create a GitHub Discussion category "Potluck Table" for chatter so issues stay clean.
- [x] Hide the secret evaluator prompts: they live in the private `nitya/model-potluck-judges` repo and were removed from this repo's history. The public repo keeps the criteria, not the judge prompts.

### T-1 week: amplification
- [ ] Brief the hosts, DevRel and partner teams (Microsoft AI, Fal, Mistral, Cohere) with the schedule and asset links.
- [ ] Schedule the posts from `social/output/` with `social/captions/` on X, LinkedIn, Bluesky, Threads and Instagram/TikTok (9:16).
- [ ] Line up Model Mondays segments: kick-off, mid-point Hall of Fame and finale.
- [ ] Add UTM parameters to campaign links, for example `?utm_source=linkedin&utm_campaign=modelpotluck&utm_content=day04`.

### Launch day and daily cadence
| Time | Action |
|---|---|
| 09:00 PT | Publish the day's post (16:9 on X and LinkedIn, 9:16 on short-form video) with the site link |
| 09:15 | Pin the day's issue-form link and reshare from host and partner accounts |
| Throughout | Triage submissions (see section 5) |
| 17:00 | Post one "community dish of the day" reshare |
| Weekly | Hall of Fame update post, plus run the best `try-this` suggestions and reply with the results |

## 5. Handling submissions

### Two ways to play
1. **Bring a dish** (`bring-a-dish` issue form). Someone runs the recipe, or their own approach, and submits the output with the prompt and model used.
2. **Try this** (`try-this` issue form). Someone suggests a prompt and the hosts cook it live, then reply with the result. This is the low-effort path and needs no Azure subscription.

### Triage flow
```
New issue ──► auto-label (form) ──► host check (safety + completeness, 24 h SLA)
   │                                   │
   │                       reject: close with friendly note + reason
   ▼
Save to submissions/<challenge-id>/<UTC timestamp>-<github-handle>/
   ├─ prompt.md, output files, meta.json
   ▼
Run the secret evaluator ──► scorecard.json (score / 100, PASS/FAIL, judge reasons)
   ▼
Reply on the issue with score + one-line verdict ──► rebuild Hall of Fame + site
   ▼
Top entries ──► label `hall-of-fame` ──► featured in the weekly post
```

- **Unique IDs.** Each entry gets `<challenge-id>/<YYYYMMDDTHHMMSSZ>-<handle>`. The folder name is the key everywhere: the Hall of Fame, the site and social posts.
- **Fairness.** Every entry goes through the same evaluator and judge model. The hosts' own entries are marked "(host)" and are not eligible for prizes.
- **Safety.** Reject entries that contain real people without consent, hateful or demeaning content, or another person's IP. Generated media must keep the model's provenance metadata.
- **Credit.** Always credit the submitter by handle when resharing, and ask for permission in the issue form (a checkbox).
- **Try-this replies.** Batch them weekly. Pick a variety across days, run them with the day's recipe and reply with the output and score.

### Automation (nice to have)
A GitHub Action on the `submission` label can download the attachments, run the challenge's secret judge (a checkout of the private judges repo, for example via a deploy key) and comment the scorecard. Keep a human approval step before anything is posted publicly.

## 6. Tracking and assessing success

### KPIs

| Funnel stage | Metric | Source | Target (suggested) |
|---|---|---|---|
| Reach | Impressions and video views per post | Social analytics | 250K impressions across the series |
| Engagement | Likes, reposts, comments, saves; average watch time on 9:16 | Social analytics | Engagement rate above 3% |
| Traffic | Site sessions, top challenge pages, share-button clicks (`share` events) | Google Analytics 4 (opt-in via the cookie banner; set `PUBLIC_GA_ID`) plus UTM tags | 10K sessions |
| Activation | Notebook opens and forks; recipe repo clones | GitHub traffic insights | 1K clones |
| Participation | `submission` and `try-this` issues; unique participants | GitHub issues by label | 300 entries, 150 unique people |
| Model usage | New deployments and calls for the guest models from campaign projects or the UTM-tagged quickstart | Foundry telemetry (aggregated) | Measurable uplift compared with the 4 weeks before |
| Learning | Share of entries that use the *recommended* model for the day (the WHEN lesson) | Submission `meta.json` | Above 60% |
| Sentiment | Positive or neutral share of comments | Manual sample | Above 85% |

### Dashboard
- Pull the issues weekly with `gh issue list --label submission --json number,author,labels,createdAt` and load them into a sheet or Power BI.
- Track for each day: entries, average score, top model, and the reshare count.
- Note which **medium** (image, video, speech, document, reasoning, retrieval, code) draws the most participation. This tells the next campaign where the energy is.

### Wrap-up (within 2 weeks of the finale)
- [ ] Finale post: the Hall of Fame champions for each day, plus a "best of" reel cut from `social/output/`.
- [ ] Move the recipe notebooks into `model-releases` as samples, linking back to the potluck.
- [ ] Retrospective: KPIs against targets, the top 3 learnings, and which models or challenges should come back in a sequel.
- [ ] Archive the repo, or keep it open as an evergreen "model playground".

## 7. Roles

| Role | Responsibility |
|---|---|
| Campaign owner | Schedule, approvals, KPI reporting |
| Hosts (2–3) | Daily triage, running evaluators, replying to issues, live cooking `try-this` prompts |
| Social lead | Scheduling posts, community replies, weekly Hall of Fame post |
| Model partners | Resharing, guest appearances, confirming model naming and claims |
| Web and repo maintainer | Site deploys, labels, automation, fixing broken recipes |

## 8. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Model access, quota or rename | Substitutions table; re-cook before launch; keep a fallback model per day |
| Unsafe or off-brand entries | Issue-form consent, content filters, human review before any reshare |
| Gaming the judge | Keep the judge prompt private; spot-check top entries by hand; hosts decide ties |
| Low participation | The `try-this` path needs no Azure; partner reshares; a mid-campaign prize nudge |
| Cost overrun | Use Flash or Fast drafts first; cap host live cooking per week; monitor the project budget alerts |
