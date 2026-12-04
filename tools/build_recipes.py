"""Build the #ModelPotluck recipe notebooks (recipes/<challenge-id>/<challenge-id>.ipynb).

Every recipe has the same shape: setup → 🍽️ your recipe (the knobs to change) → cook → secret judge → submit.
Re-run this after editing a recipe here, then execute the notebooks (see README: "Cook the recipes").
"""

from pathlib import Path

import sys
import nbformat as nbf

REPO = Path(__file__).resolve().parents[1]

SETUP = '''import json, sys
from pathlib import Path

HERE = Path.cwd()
REPO = HERE.parents[1]
sys.path[:0] = [str(REPO / "recipes" / "lib"), str(REPO / "challenges")]

from IPython.display import Image, Markdown, Video, display
from evaluator_kit import load
from potluck import Kitchen, contact_sheet, show_scorecard, video_frames

CHALLENGE = "{cid}"
k = Kitchen.open(HERE)            # DEMO_MODE=live calls Foundry; replay re-uses the saved outputs in ./output
judge = load(CHALLENGE)           # the secret evaluator (weights stay secret until the finale)'''

FOOTER = '''## 🍲 Bring your dish

1. Change the values in **🍽️ Your recipe**, run all cells, and check your score.
2. Open a **[🍲 Bring a dish](https://github.com/nitya/model-potluck/issues/new?template=bring-a-dish.yml)** issue with your prompt, model and output, or
3. No Azure? Open a **[💡 Try this!](https://github.com/nitya/model-potluck/issues/new?template=try-this.yml)** issue and we'll cook it for you.

Hosts' runs land in `submissions/{cid}/<UTC timestamp>-<submitter>/` with a `meta.json` that records the prompt, models, usage and score.'''


def header(cid, emoji, title, model, brief, what, how, when):
    return f"""# {emoji} #ModelPotluck · {title}

> {brief}

| | |
|---|---|
| 🤖 **Guest model** | {model} |
| 📜 **Challenge** | [`challenges/{cid}/challenge.md`](../../challenges/{cid}/challenge.md) |
| 🔁 **Modes** | `DEMO_MODE=live` calls Microsoft Foundry · `DEMO_MODE=replay` re-uses our saved outputs (no Azure needed) |

**WHAT** {what} · **HOW** {how} · **WHEN** {when}"""


RECIPES = {
"day-01-knitwear": dict(
  emoji="🧶", title="Day 1: The Knitwear Nobody Asked For", model="MAI-Image-2.7-Flash → MAI-Image-2.7",
  brief="Design the most gloriously chaotic family-gathering sweater with a knitted food pun. Typos are disqualified.",
  what="legible text inside images.", how="draft with Flash, re-render the winner with 2.7.", when="Flash for volume; 2.7 when spelling and detail matter.",
  cells=[
   ("md", "## 🍽️ Your recipe\nChange the pun and the chaos. Keep the pun short: every extra letter is another chance to misspell it."),
   ("code", '''PUN = "DUMPLING SEASON"
CHAOS = "dumplings, a pot of jollof, tamales, pierogi, mochi, a llama in a party hat, pom-poms and fringe"
BRIEF = (f"A gloriously chaotic, intentionally ugly knitted family-gathering sweater laid flat on a wooden potluck table. "
         f"Clashing neon yarn, too many motifs: {CHAOS}. Big knitted letters across the chest read exactly \\"{PUN}\\". "
         "Photo-real yarn texture, visible stitches.")'''),
   ("md", "## 1 · Cheap draft with MAI-Image-2.7-Flash"),
   ("code", '''from mai_image import MaiImage

img = MaiImage(k.endpoint, HERE, k.mode, credential=k.credential)
draft = img.generate(BRIEF, "sweater-draft-flash", "MAI-Image-2.7-Flash", size=(1024, 1024))
display(Image(filename=str(draft), width=420))'''),
   ("md", "## 2 · Final with MAI-Image-2.7"),
   ("code", '''final = img.generate(BRIEF, "sweater-final", "MAI-Image-2.7", size=(1024, 1024))
display(Image(filename=str(final), width=420))'''),
   ("md", "## 3 · 🕵️ The secret judge\nAn OCR pass checks the pun (a typo fails the entry), then a vision judge (GPT-6.2 Sol) scores the rubric. We score **both** pictures: if the Flash draft passes too, you just learned *when* the cheaper model is enough."),
   ("code", '''scores = {}
for label, picture in {"draft": draft, "final": final}.items():
    scores[label] = judge.evaluate(k, {"image": picture, "pun": PUN, "brief": BRIEF}, tag=f"-{label}")
    print(f"\\n== {label}: OCR read {scores[label]['read_text']!r}")
    show_scorecard(scores[label])
    print("  verdict:", scores[label]["verdict"])'''),
   ("md", "## 4 · Save the submission"),
   ("code", '''best = max(scores, key=lambda s: scores[s]["score"])
k.submit(CHALLENGE, {"sweater": final, "draft": draft},
         {"pun": PUN, "prompt": BRIEF, "models": ["MAI-Image-2.7-Flash", "MAI-Image-2.7"], "best": best,
          "draft_score": scores["draft"]["score"]}, scores["final"])'''),
  ]),
"day-02-pinterest-vs-reality": dict(
  emoji="🍰", title="Day 2: Pinterest vs. Reality", model="MAI-Image-2.7 (generate, then reference edit)",
  brief="The dish you promised vs. the dish you brought. Same plate, same table, same light. Only the dish falls apart.",
  what="reference-guided editing.", how="generate once, then edit with the first picture as the reference.", when="edit instead of re-generating when things must stay the same.",
  cells=[
   ("md", "## 🍽️ Your recipe"),
   ("code", '''DISH = "a towering three-layer tres leches cake topped with mango slices and whipped cream"
SCENE = "on a turquoise ceramic cake stand on a wooden potluck table, soft window light, shallow depth of field, food-magazine photo"
DISASTER = ("the same cake after a bumpy car ride: layers slid sideways, cream melting down the stand, mango slices "
            "scattered, one candle stuck in at an angle, a tiny handwritten flag that says NAILED IT")'''),
   ("md", "## 1 · The promise (generate)"),
   ("code", '''from mai_image import MaiImage

img = MaiImage(k.endpoint, HERE, k.mode, credential=k.credential)
promised = img.generate(f"{DISH}, {SCENE}", "promised", "MAI-Image-2.7", size=(1024, 1024))
display(Image(filename=str(promised), width=380))'''),
   ("md", "## 2 · The reality (edit with the promise as the reference)\nTell the model what must **not** change. That sentence is the whole lesson."),
   ("code", '''reality = img.edit(f"Keep the cake stand, table, background, lighting and camera angle exactly the same. "
                   f"Replace the cake with {DISASTER}.", [promised], "reality", "MAI-Image-2.7")
pair = contact_sheet([promised, reality], HERE / "output" / "pinterest-vs-reality.png", height=512)
display(Image(filename=str(pair), width=760))'''),
   ("md", "## 3 · 🕵️ The secret judge\nA pixel check compares the border around the plate (did the scene stay put?), then the judge scores the comedy."),
   ("code", '''score = judge.evaluate(k, {"promised": promised, "reality": reality, "dish": DISH})
show_scorecard(score)
print("verdict:", score["verdict"])'''),
   ("md", "## 4 · Save the submission"),
   ("code", '''k.submit(CHALLENGE, {"promised": promised, "reality": reality, "side-by-side": pair},
         {"dish": DISH, "scene": SCENE, "disaster": DISASTER, "models": ["MAI-Image-2.7"]}, score)'''),
  ]),
"day-03-family-photo": dict(
  emoji="📸", title="Day 3: The Family Photo Where Someone Always Blinks", model="MAI-Image-2.7",
  brief="A 4-panel story of the same fictional family and pet: arrival, cooking chaos, food coma, group photo (someone blinks).",
  what="character consistency.", how="lock a cast description and pass panel 1 as the reference for every other panel.", when="storyboards, comics, mascots.",
  cells=[
   ("md", "## 🍽️ Your recipe\nA fictional cast only: no real people's likenesses."),
   ("code", '''CAST = ("a grandmother with silver curls and round red glasses, a dad in a mustard cardigan, a teenager with teal "
        "box braids and big headphones, a toddler in a green dinosaur onesie, and a fluffy corgi with a blue bandana")
STYLE = "warm, bright illustrated comic panel, clean outlines, cosy home, same art style in every panel"
BEATS = [
    "arriving at the front door, arms full of covered dishes, the corgi already sniffing the food",
    "cooking chaos in a small kitchen: steam, flour everywhere, the toddler 'helping', the corgi under everyone's feet",
    "food coma on the sofa after the meal, everyone slumped, the corgi asleep upside down",
    "the group photo on the sofa, everyone smiling at the camera except the dad, who is blinking mid-sneeze",
]'''),
   ("md", "## 1 · Panel 1 sets the cast"),
   ("code", '''from mai_image import MaiImage

img = MaiImage(k.endpoint, HERE, k.mode, credential=k.credential)
panels = [img.generate(f"{STYLE}. Cast: {CAST}. Scene: {BEATS[0]}.", "panel-1", "MAI-Image-2.7", size=(1024, 1024))]
display(Image(filename=str(panels[0]), width=360))'''),
   ("md", "## 2 · Panels 2–4 reuse panel 1 as the reference"),
   ("code", '''for i, beat in enumerate(BEATS[1:], start=2):
    panels.append(img.edit(f"Same family and the same corgi as the reference picture, same faces, hair and outfits, same art style. "
                           f"New scene: {beat}.", [panels[0]], f"panel-{i}", "MAI-Image-2.7"))
sheet = contact_sheet(panels, HERE / "output" / "strip.png", height=400)
display(Image(filename=str(sheet)))'''),
   ("md", "## 3 · 🕵️ The secret judge"),
   ("code", '''score = judge.evaluate(k, {"panels": panels, "sheet": sheet, "cast": CAST})
show_scorecard(score)
print("verdict:", score["verdict"])'''),
   ("md", "## 4 · Save the submission"),
   ("code", '''k.submit(CHALLENGE, {f"panel-{i + 1}": p for i, p in enumerate(panels)} | {"strip": sheet},
         {"cast": CAST, "style": STYLE, "beats": BEATS, "models": ["MAI-Image-2.7"]}, score)'''),
  ]),
"day-04-animal-dance": dict(
  emoji="🦩", title="Day 4: The Backyard Dance-Off", model="Fal-LTX-2.5-Fast → Fal-LTX-2.5-Pro",
  brief="Recreate a famous party-dance meme with two animals at an outdoor gathering: one teaches, one copies (badly). Describe the moves; don't name the song.",
  what="text-to-video with native audio.", how="draft with Fast, finalise with Pro and a camera move.", when="Fast to explore ideas, Pro for the shareable cut.",
  cells=[
   ("md", "## 🍽️ Your recipe\nDescribe the moves step by step instead of naming the song: it keeps us clear of copyrighted music and the model follows it better. Keep the animals outdoors, away from the food."),
   ("code", '''ANIMAL = "a pink flamingo in tiny heart-shaped sunglasses teaching a proud blue peacock"
DANCE = ("the famous 90s party line dance, move by move: wings straight out palms down, flip them up, cross to opposite shoulders, "
         "touch the head, hands on hips, a hip wiggle, then a little jump and a quarter turn. The peacock copies one beat late "
         "and finishes by fanning its tail open like giant jazz hands")
SETTING = ("a sunset backyard garden party on the lawn under string lights, friends clapping in a circle, "
           "a long potluck table of dishes far in the background")
PROMPT = (f"{ANIMAL} {DANCE}, at {SETTING}. Side-by-side, full bodies in frame, comedic, joyful, smooth motion. "
          "Audio: an upbeat generic Latin-pop party beat, hand-claps, laughter.")'''),
   ("md", "## 1 · Draft with LTX-2.5 Fast"),
   ("code", '''from fal_video import FalVideo

fast = FalVideo(k.endpoint, "Fal-LTX-2.5-Fast", "lightricks/ltx-2.5", HERE, k.mode, credential=k.credential)
draft = fast.run("dance-draft-fast", "text-to-video/fast", prompt=PROMPT, duration=6, resolution="1080p", generate_audio=True)
fast.show(draft)'''),
   ("md", "## 2 · Final with LTX-2.5 Pro and a dolly-in camera"),
   ("code", '''pro = FalVideo(k.endpoint, "Fal-LTX-2.5-Pro", "lightricks/ltx-2.5", HERE, k.mode, credential=k.credential)
final = pro.run("dance-final-pro", "text-to-video/pro", prompt=PROMPT, duration=6, resolution="1080p",
                generate_audio=True, camera_motion="dolly_in")
pro.show(final)'''),
   ("md", "## 3 · 🕵️ The secret judge\nThe judge sees six frames in time order: can it tell which meme it is? We score the draft too: is Pro worth it for this idea?"),
   ("code", '''scores = {}
for label, clip in {"draft": draft, "final": final}.items():
    sheet = contact_sheet(video_frames(clip.path), HERE / "output" / f"{label}-frames.png", height=270, columns=3)
    scores[label] = judge.evaluate(k, {"clip": clip.path, "probe": clip.info, "sheet": sheet,
                                       "animal": ANIMAL, "dance": DANCE, "setting": SETTING}, tag=f"-{label}")
    print(f"\\n== {label}: {clip.info}")
    show_scorecard(scores[label])
    print("  verdict:", scores[label]["verdict"])'''),
   ("md", "## 4 · Save the submission"),
   ("code", '''k.submit(CHALLENGE, {"final": final.path, "draft": draft.path, "frames": HERE / "output" / "final-frames.png"},
         {"animal": ANIMAL, "dance": DANCE, "setting": SETTING, "prompt": PROMPT,
          "models": ["Fal-LTX-2.5-Fast", "Fal-LTX-2.5-Pro"], "draft_score": scores["draft"]["score"]}, scores["final"])'''),
  ]),
"day-05-leftovers-escape": dict(
  emoji="🥡", title="Day 5: The Leftovers Escape", model="MAI-Image-2.7 (cast) → Fal-MiniMax-H3-Max (reference-to-video)",
  brief="The leftovers plan a heist out of the fridge before someone makes \"leftover surprise\".",
  what="reference-to-video.", how="draw a cast sheet, then call it Image 1 in the video prompt.", when="characters must match your stills.",
  cells=[
   ("md", "## 🍽️ Your recipe"),
   ("code", '''CAST = ("three cute leftover characters standing side by side on a plain white background, character lineup: "
        "a plump dumpling wearing a tiny black beret (the planner), a slice of pizza wearing sunglasses (the muscle), "
        "and a tamale wrapped in its corn husk like a trench coat (the lookout). Cartoon 3D style, big expressive eyes")
BEATS = [
    "Inside a glowing fridge at night, the three leftovers from Image 1 huddle over a map drawn on a napkin.",
    "The fridge door cracks open; they freeze as a sleepy hand grabs the milk right above them.",
    "They slide down a sauce bottle and tiptoe across the kitchen counter past a sleeping cat.",
    "They escape out of an open window into the moonlight, high-fiving.",
]
PROMPT = "\\n".join(BEATS) + "\\nHeist-movie energy, playful. Audio: tiptoeing, a fridge hum, a gasp, a triumphant little sting."'''),
   ("md", "## 1 · Cast sheet with MAI-Image-2.7"),
   ("code", '''from mai_image import MaiImage

img = MaiImage(k.endpoint, HERE, k.mode, credential=k.credential)
cast = img.generate(CAST, "cast", "MAI-Image-2.7", size=(1536, 1024))
display(Image(filename=str(cast), width=560))'''),
   ("md", "## 2 · Reference-to-video with MiniMax-H3-Max\nThe prompt says **\"from Image 1\"**: that's how MiniMax links words to your references."),
   ("code", '''from fal_video import FalVideo, as_url

minimax = FalVideo(k.endpoint, "Fal-MiniMax-H3-Max", "minimax/h3-max", HERE, k.mode, credential=k.credential)
heist = minimax.run("leftovers-heist", "reference-to-video", prompt=PROMPT, reference_image_urls=[as_url(cast)],
                    prompt_expansion_mode="disabled", seed=2026, duration=8, resolution="768P", aspect_ratio="16:9")
minimax.show(heist)'''),
   ("md", "## 3 · 🕵️ The secret judge\nThe judge compares the cast sheet with frames from the clip, beat by beat."),
   ("code", '''frames = contact_sheet(video_frames(heist.path), HERE / "output" / "heist-frames.png", height=270, columns=3)
score = judge.evaluate(k, {"probe": heist.info, "cast_sheet": cast, "frame_sheet": frames, "beats": BEATS})
show_scorecard(score)
print("verdict:", score["verdict"])'''),
   ("md", "## 4 · Save the submission"),
   ("code", '''k.submit(CHALLENGE, {"heist": heist.path, "cast": cast, "frames": frames},
         {"cast": CAST, "beats": BEATS, "models": ["MAI-Image-2.7", "Fal-MiniMax-H3-Max"]}, score)'''),
  ]),
"day-09-food-court": dict(
  emoji="⚖️", title="Day 9: Food Court: Is It A Sandwich?", model="Decision-1.1 (+ GPT-6.2 Sol writes the ruling)",
  brief="Bring the great food debates to court. Typed yes/no answers with probabilities, asked two ways each.",
  what="typed answers with probabilities, not prose.", how="one `noul` (yes/no) question per request, with the case spelled out in the `state` (the model reasons over the state).", when="gating, routing and classification where you act on a probability.",
  cells=[
   ("md", "## 🍽️ Your recipe\nThe docket lives in `challenges/day-09-food-court/docket.json`. Add your own case below: two phrasings of the same question."),
   ("code", '''docket = json.loads((REPO / "challenges" / CHALLENGE / "docket.json").read_text())
cases = dict(docket["cases"])
# cases["soup-smoothie"] = ["Is a smoothie a cold soup?", "Would a smoothie count as a soup?"]
STATE = ("The Food Court is in session. Answer each question by everyday common sense about food, "
         "the way most home cooks would, not by strict dictionary definitions.")'''),
   ("md", "## 1 · Ask the court (Decision-1.1)\n`noul` is the yes/no question type; the answer is the probability of **yes**.\n\n> 💡 **HOW tip:** Decision-1.1 reasons over the `state`. Put the case *in the state* and ask one question per request. If you batch many unrelated questions against one generic state, every answer comes back the same (we tried: 46% for everything)."),
   ("code", '''rulings = {}
for case, qs in cases.items():
    rulings[case] = []
    for i, q in enumerate(qs):
        answer = k.decide("Decision-1.1", f"{STATE} Today's case: {q}", {"ruling": {"type": "noul", "question": q}},
                          name=f"court-{case}-{i}")
        rulings[case].append(round(answer["ruling"]["noul"], 3))
for case, ps in rulings.items():
    bar = "🟩" * round(10 * sum(ps) / len(ps)) + "⬜" * (10 - round(10 * sum(ps) / len(ps)))
    print(f"{case:18} {bar}  yes: {', '.join(f'{p:.0%}' for p in ps)}")'''),
   ("md", "## 2 · The written ruling (GPT-6.2 Sol)\nThe decision model gives numbers; a chat model turns them into a quotable ruling."),
   ("code", '''opinion = k.chat("gpt-6.2-sol", "You are the chief justice of the Food Court. Write a short, funny, kind court ruling "
                 "(max 120 words) based on these probabilities that each answer is YES. Quote the percentages. "
                 "Never mock a culture or faith.\\n" + json.dumps(rulings), name="ruling")
display(Markdown(opinion))'''),
   ("md", "## 3 · 🕵️ The secret judge\nScored against a hidden community poll, for consistency when you reword the question, and for the ruling itself."),
   ("code", '''score = judge.evaluate(k, {"rulings": rulings, "opinion": opinion})
show_scorecard(score)
print("gap to the poll:", score["poll_gap"])
print("verdict:", score["verdict"])'''),
   ("md", "## 4 · Save the submission"),
   ("code", '''(HERE / "output" / "rulings.json").write_text(json.dumps({"rulings": rulings, "opinion": opinion}, indent=2))
k.submit(CHALLENGE, {"rulings": HERE / "output" / "rulings.json"},
         {"state": STATE, "cases": cases, "models": ["Decision-1.1", "gpt-6.2-sol"]}, score)'''),
  ]),
"day-10-flight-cancelled": dict(
  emoji="✈️", title="Day 10: Flight Cancelled. Still Getting Home For Dinner.", model="Decision-1.1 → GPT-6.2 Astra (only when unsure)",
  brief="Three cancelled flights. Decide fast; pay for deep reasoning only when the decision model is unsure.",
  what="decide vs reason.", how="Decision-1.1 picks with a confidence; escalate to GPT-6.2 Astra below a threshold.", when="cheap typed decisions first, reasoning on demand.",
  cells=[
   ("md", "## 🍽️ Your recipe\nThe scenarios live in `challenges/day-10-flight-cancelled/scenarios.json`. Tune the escalation threshold: lower is cheaper, higher is safer."),
   ("code", '''data = json.loads((REPO / "challenges" / CHALLENGE / "scenarios.json").read_text())
ESCALATE_BELOW = 0.75

def describe(o):
    return f"{o['what']}: leaves {o['leaves']}, arrives {o['arrives']}, costs ${o['cost']}"'''),
   ("md", "## 1 · Decide (Decision-1.1), escalate only when unsure (GPT-6.2 Astra)"),
   ("code", '''picks, escalated = {}, []
for sid, s in data["scenarios"].items():
    state = f"{data['rules']} Dinner starts at {s['dinner']}. {s['story']}"
    q = {"pick": {"type": "choice", "question": "Which option gets the traveller to dinner on time for the least money?",
                  "criteria": {oid: describe(o) for oid, o in s["options"].items()}}}
    a = k.decide("Decision-1.1", state, q, name=f"decide-{sid}")["pick"]
    picks[sid] = a["choice"]
    line = f"{sid:20} Decision-1.1 → {a['choice']:7} (confidence {a['confidence']:.2f})"
    if a["confidence"] < ESCALATE_BELOW:
        escalated.append(sid)
        r = k.chat("gpt-6.2-astra", f"{state}\\nOptions: {json.dumps(s['options'])}\\nReturn JSON {{\\"pick\\": <option id>, \\"why\\": <one line>}}",
                   name=f"escalate-{sid}", as_json=True)
        picks[sid] = r["pick"]
        line += f"  ⤴ escalated to GPT-6.2 Astra → {r['pick']}"
    print(line)'''),
   ("md", "## 2 · The plan and the message to the family (GPT-6.2 Sol)"),
   ("code", '''plans = k.chat("gpt-6.2-sol", "For each scenario, write a 2-line travel plan for the chosen option (use the exact times and cost) "
               "and a one-line warm, funny text message to the family. Markdown, one heading per scenario.\\n"
               + json.dumps({sid: {"story": s["story"], "dinner": s["dinner"], "chosen": s["options"][picks[sid]]}
                             for sid, s in data["scenarios"].items()}), name="plans")
display(Markdown(plans))'''),
   ("md", "## 3 · 🕵️ The secret judge\nHidden best-option labels, an on-time check computed from the timetable, the escalation budget, and the plans."),
   ("code", '''score = judge.evaluate(k, {"picks": picks, "escalated": escalated, "plans": plans})
show_scorecard(score)
print("misses:", score["misses"] or "none")
print("verdict:", score["verdict"])'''),
   ("md", "## 4 · Save the submission"),
   ("code", '''(HERE / "output" / "plans.md").write_text(plans)
k.submit(CHALLENGE, {"plans": HERE / "output" / "plans.md"},
         {"picks": picks, "escalated": escalated, "threshold": ESCALATE_BELOW,
          "models": ["Decision-1.1", "gpt-6.2-astra", "gpt-6.2-sol"]}, score)'''),
  ]),
"day-11-seating-chart": dict(
  emoji="🪑", title="Day 11: Seating Chart Sudoku", model="GPT-6.2 Sol vs GPT-6.2 Astra",
  brief="Seat 14 guests at a round table under 12 constraints. Code checks the answer, not a judge.",
  what="constraint reasoning with a verifier.", how="ask for structured JSON, then check it with code.", when="pay for the bigger reasoner only when the cheaper one fails the checker.",
  cells=[
   ("md", "## 🍽️ Your recipe\nThe puzzle is public: `challenges/day-11-seating-chart/puzzle.json`. Try a different model or a better prompt."),
   ("code", '''puzzle = json.loads((REPO / "challenges" / CHALLENGE / "puzzle.json").read_text())
MODELS = ["gpt-6.2-sol", "gpt-6.2-astra"]
PROMPT = ("Solve this seating puzzle. Think it through, then return ONLY JSON in the answer_format, "
          "with every guest seated exactly once.\\n" + json.dumps(puzzle, indent=1))'''),
   ("md", "## 1 · Ask each model, check each answer with code"),
   ("code", '''results = {}
for model in MODELS:
    answer = k.chat(model, PROMPT, name=f"seats-{model}", as_json=True)
    meter = next(m for m in reversed(k.usage) if m.get("name") == f"seats-{model}")
    tokens = meter.get("output_tokens") or 0
    results[model] = {"answer": answer, "tokens": tokens, "seconds": meter.get("seconds"),
                      "score": judge.evaluate(k, {"seats": answer["seats"], "tokens": tokens})}
for model, r in results.items():
    s = r["score"]
    met = sum(s["constraint_results"].values())
    print(f"{model:14} {met}/12 constraints · {r['tokens']:>6} output tokens · {r['seconds']} s · score {s['score']} "
          f"{'✅' if s['passed'] else '❌'}  failed: {[c for c, ok in s['constraint_results'].items() if not ok] or 'none'}")'''),
   ("md", "## 2 · Look at the table"),
   ("code", '''best = max(results, key=lambda m: (results[m]["score"]["passed"], results[m]["score"]["score"]))
seats = results[best]["answer"]["seats"]
print(f"Best: {best}")
for i in range(14):
    print(f"  seat {i:2}: {seats[str(i)]:8}  {puzzle['seat_features'].get(str(i), '')}")'''),
   ("md", "## 3 · Save one submission per model\nThe Hall of Fame for this day is the **cheapest valid** table."),
   ("code", '''for model, r in results.items():
    path = HERE / "output" / f"seats-{model}.json"
    path.write_text(json.dumps(r["answer"], indent=2))
    k.submit(CHALLENGE, {"seats": path}, {"model": model, "tokens": r["tokens"], "seconds": r["seconds"]},
             r["score"], submitter=f"potluck-hosts-{model}")'''),
  ]),
"day-06-loudest-kitchen": dict(
  emoji="🔊", title="Day 6: Stump the Transcriber: The Loudest Kitchen", model="MAI-Transcribe-2-Streaming vs gpt-transcribe (voices: GPT-Realtime-2.1)",
  brief="Read a recipe while the kitchen does its worst. Turn the noise up until the transcriber breaks.",
  what="speech-to-text under noise, streaming vs batch.", how="voice a script, mix synthetic kitchen noise at known loudness levels, transcribe every level.",
  when="streaming (MAI) for live captions in under a second; batch with keyword hints when you can wait for the whole clip.",
  cells=[
   ("md", "## 🍽️ Your recipe\nChange the script (hard dish names are the fun part), the noise recipe and the chatter. The ladder goes from a calm kitchen (+20 dB: speech much louder than noise) to total chaos (−10 dB: the noise is louder than the reader)."),
   ("code", '''SCRIPT = ("Grandma's potluck plan: two cups of jollof rice, a dozen pierogi, gulab jamun soaking in warm syrup, "
          "a pan of shakshuka, bibimbap for the cousins, and tamales wrapped the night before.")
DISHES = ["jollof rice", "pierogi", "gulab jamun", "shakshuka", "bibimbap", "tamales"]
NOISE = {"blender": 1.0, "pressure_cooker": 0.6, "sizzle": 0.8, "dishes": 0.5}
CHATTER = ["Has anyone seen the big serving spoon? The good one!", "Who keeps opening the oven? It was almost done!"]
LADDER = [20, 10, 5, 0, -5, -10]'''),
   ("md", "## 1 · Voice the script and the chatter (GPT-Realtime-2.1)\nSynthetic voices only: no cloned or real people's voices. The reference is what the voice actually said (its own transcript), so the test is fair."),
   ("code", '''from IPython.display import Audio
READ = "You read text aloud exactly as written, warmly and at a normal pace. Say nothing else."
reader = k.converse("gpt-realtime-2.1", READ, [f"Read this aloud: {SCRIPT}"], name="voice-recipe", voice="marin")
chatter = [k.converse("gpt-realtime-2.1", READ, [f"Read this aloud, a little stressed: {line}"], name=f"voice-chatter-{i}", voice=v)
           for i, (line, v) in enumerate(zip(CHATTER, ["cedar", "coral"]))]
REFERENCE = reader["turns"][0]["reply"]
print("Reference:", REFERENCE)
display(Audio(filename=str(HERE / "output" / reader["audio"])))'''),
   ("md", "## 2 · Build the kitchen\nThe noise is synthesized with numpy (blender, pressure-cooker whistle, sizzle, clinking dishes) plus the chatter, then mixed at each level."),
   ("code", '''from kitchen_noise import kitchen, mix_at, read_wav, save_wav
speech = read_wav(HERE / "output" / reader["audio"])
noise = kitchen(len(speech), NOISE, [read_wav(HERE / "output" / c["audio"]) for c in chatter])
clips = {snr: save_wav(HERE / "output" / f"kitchen{snr:+d}db.wav", mix_at(speech, noise, snr)) for snr in LADDER}
print("Calm kitchen (+20 dB):"); display(Audio(filename=str(clips[20])))
print("Chaos (-10 dB):"); display(Audio(filename=str(clips[-10])))'''),
   ("md", "## 3 · Transcribe every level, two ways\n* **MAI-Transcribe-2-Streaming**: audio streams in 100 ms chunks over a websocket, like a live microphone. We time the first words.\n* **gpt-transcribe**: the whole clip in one request, with the dish names as keyword hints."),
   ("code", '''HINTS = "Dish names: " + ", ".join(DISHES)
mai, gpt = {}, {}
for snr, clip in clips.items():
    mai[snr] = k.stream_transcribe("MAI-Transcribe-2-Streaming", clip, name=f"mai{snr:+d}db")
    gpt[snr] = k.transcribe("gpt-transcribe", clip, name=f"gpt{snr:+d}db", prompt=HINTS)
for snr in LADDER:
    print(f"{snr:+4d} dB  MAI: {mai[snr]['text']}")
    print(f"         gpt: {gpt[snr]}")'''),
   ("md", "## 4 · 🕵️ The secret judge\nWord error rate at every level, dish names heard, and the **loudest kitchen that still got 95% of the words right**."),
   ("code", '''from potluck import slug
entries = {"MAI-Transcribe-2-Streaming": {s: r["text"] for s, r in mai.items()},
           "gpt-transcribe + hints": dict(gpt)}
scores = {m: judge.evaluate(k, {"script": REFERENCE, "dishes": DISHES, "noise": {**NOISE, "chatter": len(CHATTER)},
                               "transcripts": t}, tag=f"-{slug(m)}") for m, t in entries.items()}
gpt_seconds = [x["seconds"] for x in k.usage if str(x.get("name", "")).startswith("gpt") and x.get("name", "").endswith("db")]
latency = {"MAI-Transcribe-2-Streaming": round(sum(r["first_text_s"] for r in mai.values()) / len(mai), 2),
           "gpt-transcribe + hints": round(sum(gpt_seconds) / max(1, len(gpt_seconds)), 2)}
print(f"{'level':>7}" + "".join(f"{m[:28]:>32}" for m in scores))
for snr in LADDER:
    cells = [scores[m]["ladder"][str(float(snr))] for m in scores]
    print(f"{snr:+5d}dB" + "".join(f"WER {c['wer']:.2f} · dishes {c['dishes']:.0%}".rjust(32) for c in cells))
for m, s in scores.items():
    print(f"\\n== {m}: loudest kitchen at 95%: {s['loudest_passed_db']} dB · first words after {latency[m]} s")
    show_scorecard(s)
    print("  verdict:", s["verdict"])'''),
   ("md", "**WHEN:** streaming gives you words in well under a second while the person is still talking (captions, live notes, voice agents). Batch waits for the whole clip, but lets you pass keyword hints. Pick by latency first, then by accuracy on *your* noise."),
   ("md", "## 5 · Save the submissions"),
   ("code", '''for m, s in scores.items():
    path = HERE / "output" / f"transcripts-{slug(m)}.json"
    path.write_text(json.dumps({"reference": REFERENCE, "transcripts": entries[m], "latency_s": latency[m]}, indent=2))
    loudest = s["loudest_passed_db"]
    files = {"transcripts": path, **({"loudest-kitchen": clips[int(loudest)]} if loudest is not None else {})}
    k.submit(CHALLENGE, files, {"model": m, "noise": NOISE, "ladder_db": LADDER, "latency_s": latency[m]}, s,
             submitter=f"potluck-hosts-{slug(m)}")'''),
  ]),
"day-07-grandma-hotline": dict(
  emoji="👵", title="Day 7: Grandma Measures With Her Heart", model="GPT-Realtime-2.1 → GPT-6.2 Sol → MAI-Image-2.7 (card read back by Mistral OCR 4)",
  brief='"A handful of this, a pinch of that, cook until it smells right." Call the (synthetic) Grandma Hotline and leave with a printable recipe card.',
  what="realtime voice, then structure, then render.", how="a live voice conversation → JSON recipe with vague measures flagged → recipe-card image.",
  when="realtime voice when the answer needs follow-up questions; a text model to structure it.",
  cells=[
   ("md", "## 🍽️ Your recipe\nGrandma's character sheet is `challenges/day-07-grandma-hotline/grandma.md` (a synthetic persona). Your knobs: the questions you ask her. Better follow-ups = a better card."),
   ("code", '''GRANDMA = (REPO / "challenges" / CHALLENGE / "grandma.md").read_text()
QUESTIONS = [
    "Hi Grandma! It's me. Can you tell me how you make your holiday lentil soup?",
    "Okay, but how much of everything? In cups and spoons, please, be specific!",
    "And how long do I cook it? What does done look like?",
    "Last one: is there a secret you never tell anyone?",
]'''),
   ("md", "## 1 · Call the Grandma Hotline (GPT-Realtime-2.1)\nOne realtime session; each question is a turn, and each answer is speech plus its transcript."),
   ("code", '''from IPython.display import Audio
call = k.converse("gpt-realtime-2.1", GRANDMA, QUESTIONS, name="hotline", voice="sage")
transcript = "\\n".join(f"🧒 {t['user']}\\n👵 {t['reply']}" for t in call["turns"])
print(transcript)
display(Audio(filename=str(HERE / "output" / call["audio"])))'''),
   ("md", "## 2 · Turn the call into a recipe (GPT-6.2 Sol)\nKeep Grandma's words next to the real measures, and flag anything vague."),
   ("code", '''recipe = k.chat("gpt-6.2-sol", "Turn this phone call into a recipe. Use only ingredients Grandma mentions. Return JSON: "
                '{"title", "servings", "ingredients": [{"item", "amount", "unit", "grandma_said", "vague": true|false}], '
                '"steps": [str], "grandma_tip": str}. vague=true when Grandma first gave a non-standard measure.\\n\\n' + transcript,
                name="recipe", as_json=True)
for i in recipe["ingredients"]:
    print(f"{'🤷' if i.get('vague') else '  '} {i['amount']} {i.get('unit') or ''} {i['item']}   ← \\"{i.get('grandma_said') or ''}\\"")'''),
   ("md", "## 3 · Print the recipe card (MAI-Image-2.7)"),
   ("code", '''from mai_image import MaiImage
img = MaiImage(k.endpoint, HERE, k.mode, credential=k.credential)
lines = "; ".join(" ".join(str(x) for x in (i["amount"], i.get("unit") or "", i["item"]) if x) for i in recipe["ingredients"])
card = img.generate(f"A cozy, hand-lettered recipe card on a warm kitchen table, photographed from above, legible neat lettering. "
                    f"Title: \\"{recipe['title']}\\". Ingredients: {lines}. A small doodle of a soup pot and a heart. Soft daylight.",
                    "recipe-card", "MAI-Image-2.7", size=(1024, 1024))
display(Image(filename=str(card), width=520))'''),
   ("md", "## 4 · 🕵️ The secret judge\nMistral OCR reads the card back (is it legible?), then we check the recipe against Grandma's true recipe: invented ingredients, missing ones, vague measures flagged."),
   ("code", '''card_text = k.ocr("mistral-ocr-4-0", card, name="card-ocr")
score = judge.evaluate(k, {"recipe": recipe, "transcript": transcript, "card": card, "card_text": card_text})
show_scorecard(score)
print("invented:", score["invented"] or "none", "· missing:", score["missing"] or "none")
print("verdict:", score["verdict"])'''),
   ("md", "## 5 · Save the submission"),
   ("code", '''(HERE / "output" / "recipe.json").write_text(json.dumps(recipe, indent=2, ensure_ascii=False))
(HERE / "output" / "call.md").write_text(transcript)
k.submit(CHALLENGE, {"card": card, "recipe": HERE / "output" / "recipe.json", "call": HERE / "output" / "call.md",
                     "audio": HERE / "output" / call["audio"]},
         {"questions": QUESTIONS, "models": ["gpt-realtime-2.1", "gpt-6.2-sol", "MAI-Image-2.7", "mistral-ocr-4-0"]}, score)'''),
  ]),
"day-08-recipe-card-rescue": dict(
  emoji="🧾", title="Day 8: The Stained Recipe Card Rescue", model="Mistral OCR 4 vs GPT-6.2 Sol (vision)",
  brief="A gravy-stained, handwritten, bilingual recipe card. Rescue it into a clean recipe.",
  what="document and handwriting OCR.", how="draw the card (exact ground truth), stain it three ways, read it with an OCR model and a general vision model.",
  when="a dedicated OCR model for faithful, cheap, page-at-a-time text; a general vision model when you also need reasoning about the page.",
  cells=[
   ("md", "## 🍽️ Your recipe\nThe card text is `challenges/day-08-recipe-card-rescue/card.json`. Write your family's card there (any language), change the stains, or bring a real photo."),
   ("code", '''from recipe_card import draw_card
CARD = json.loads((REPO / "challenges" / CHALLENGE / "card.json").read_text())
LEVELS = ["clean", "gravy", "disaster"]
READERS = ["mistral-ocr-4-0", "gpt-6.2-sol"]'''),
   ("md", "## 1 · Draw and stain the card\nHandwriting font Caveat (SIL OFL). Seeded stains, so the test is repeatable."),
   ("code", '''cards = {lvl: draw_card(CARD, HERE / "output" / f"card-{lvl}.jpg", lvl) for lvl in LEVELS}
contact_sheet(list(cards.values()), HERE / "output" / "cards.jpg", height=520)
display(Image(filename=str(HERE / "output" / "cards.jpg")))'''),
   ("md", "## 2 · Read every card with both readers"),
   ("code", '''ASK = ("Transcribe this handwritten recipe card exactly, line by line, keeping every number, fraction, accent and unit. "
       "Do not fix or translate anything. Plain text only.")
reads = {}
for lvl, path in cards.items():
    reads[("mistral-ocr-4-0", lvl)] = k.ocr("mistral-ocr-4-0", path, name=f"ocr-{lvl}")
    reads[("gpt-6.2-sol", lvl)] = k.chat("gpt-6.2-sol", ASK, name=f"vision-{lvl}", images=[path])
print(reads[("mistral-ocr-4-0", "disaster")])'''),
   ("md", "## 3 · 🕵️ The secret judge\nCharacter accuracy against the exact text, ingredient and step F1, units preserved (½ is the classic casualty), and a cook's read by GPT-6.2 Astra, so no reader judges itself."),
   ("code", '''scores, speed = {}, {}
for (reader, lvl), text in reads.items():
    scores[(reader, lvl)] = judge.evaluate(k, {"text": text, "reader": reader}, tag=f"-{reader}-{lvl}")
    name = f"{'ocr' if reader.startswith('mistral') else 'vision'}-{lvl}"
    speed[(reader, lvl)] = next(m["seconds"] for m in k.usage if m.get("name") == name)
print(f"{'card':9}" + "".join(f"{r:>34}" for r in READERS))
for lvl in LEVELS:
    print(f"{lvl:9}" + "".join(f"{scores[(r, lvl)]['score']:6.1f} ({scores[(r, lvl)]['checks']['character_accuracy']:.0%} chars, {speed[(r, lvl)]:.1f} s)".rjust(34) for r in READERS))
best = max(scores, key=lambda key: scores[key]["score"])
print(f"\\nBest rescue: {best}"); show_scorecard(scores[best])
print("units lost on the disaster card:", {r: scores[(r, 'disaster')]["lost_units"] for r in READERS})
print("verdict:", scores[(READERS[0], "disaster")]["verdict"])'''),
   ("md", "## 4 · Save one submission per reader"),
   ("code", '''for reader in READERS:
    path = HERE / "output" / f"rescued-{reader}.md"
    path.write_text("\\n\\n---\\n\\n".join(f"## {lvl}\\n\\n{reads[(reader, lvl)]}" for lvl in LEVELS))
    mean = {"score": round(sum(scores[(reader, l)]["score"] for l in LEVELS) / len(LEVELS), 1),
            "passed": all(scores[(reader, l)]["passed"] for l in LEVELS), "failed_gates": [],
            "by_card": {l: scores[(reader, l)] for l in LEVELS}, "verdict": scores[(reader, "disaster")]["verdict"]}
    k.submit(CHALLENGE, {"rescued": path, "disaster-card": cards["disaster"]},
             {"model": reader, "levels": LEVELS, "seconds": {l: speed[(reader, l)] for l in LEVELS}}, mean,
             submitter=f"potluck-hosts-{reader}")'''),
  ]),
"day-12-dish-twins": dict(
  emoji="🌍", title="Day 12: Dish Twins Around The World", model="Cohere Embed v4 → Cohere Rerank v5 → Cohere Command A",
  brief="Tell us your family dish. We find its twins in other kitchens: we're all just wrapping things in dough.",
  what="embeddings and reranking.", how="embed → retrieve the top 8 → rerank to the top 3 → write a grounded twin story.",
  when="retrieval when the facts must come from your data, not model memory; rerank when the top few results matter most.",
  cells=[
   ("md", "## 🍽️ Your recipe\nThe kitchen of 32 dishes and 5 family dishes is `challenges/day-12-dish-twins/dishes.json`. Describe *your* family dish in `MY_DISH` (no dish name needed: describe how it's made)."),
   ("code", '''data = json.loads((REPO / "challenges" / CHALLENGE / "dishes.json").read_text())
ids, docs = list(data["corpus"]), list(data["corpus"].values())
QUERIES = dict(data["queries"])
MY_DISH = None   # e.g. "Sticky rice with coconut milk and ripe mango, my mum's favourite"
if MY_DISH:
    QUERIES["my-dish"] = MY_DISH'''),
   ("md", "## 1 · Embed the kitchen and the family dishes (Cohere Embed v4)"),
   ("code", '''import numpy as np
doc_vecs = np.array(k.embed("embed-v-4-0", docs, name="embed-corpus"))
q_vecs = np.array(k.embed("embed-v-4-0", list(QUERIES.values()), name=f"embed-queries-{len(QUERIES)}"))
doc_vecs /= np.linalg.norm(doc_vecs, axis=1, keepdims=True)
q_vecs /= np.linalg.norm(q_vecs, axis=1, keepdims=True)
retrieved = {q: [ids[i] for i in np.argsort(-(doc_vecs @ v))[:8]] for q, v in zip(QUERIES, q_vecs)}
for q, top in retrieved.items():
    print(f"{q:14} embed top 3: {top[:3]}")'''),
   ("md", "## 2 · Rerank the top 8 (Cohere Rerank v5 Pro)"),
   ("code", '''reranked = {}
for q, top in retrieved.items():
    results = k.rerank("Cohere-rerank-v5-pro", QUERIES[q], [data["corpus"][d] for d in top], name=f"rerank-{q}", top_n=3)
    reranked[q] = [top[r["index"]] for r in results]
    print(f"{q:14} reranked:    {reranked[q]}  (scores {[round(r['relevance_score'], 2) for r in results]})")'''),
   ("md", "## 3 · Write the twin stories (Cohere Command A), grounded in the descriptions only"),
   ("code", '''context = {q: {"family_dish": QUERIES[q], "twins": {d: data["corpus"][d] for d in reranked[q]}} for q in QUERIES}
stories = k.chat("cohere-command-a", "For each family dish below, write a short, warm 'dish twins' card: one line per twin saying "
                 "what they share and one difference. Name the family dish as its description does (ignore the JSON keys). "
                 "Use ONLY facts stated in the descriptions; if a fact isn't there, leave it out. Never stereotype a culture. "
                 "Markdown, one heading per family dish.\\n" + json.dumps(list(context.values()), ensure_ascii=False),
                 name=f"stories-v2-{len(QUERIES)}")
display(Markdown(stories))'''),
   ("md", "## 4 · 🕵️ The secret judge\nnDCG@3 against hidden twin pairs, for embed-only **and** reranked, so you can see what the reranker bought you."),
   ("code", '''embed_only = judge.ranking_score({q: t[:3] for q, t in retrieved.items()})
score = judge.evaluate(k, {"rankings": reranked, "stories": stories, "queries": QUERIES})
print(f"nDCG@3 embed only: {embed_only:.2f}  →  reranked: {score['checks']['ndcg_on_hidden_pairs']:.2f}")
print("per family dish:", score["per_query"])
show_scorecard(score)
print("verdict:", score["verdict"])'''),
   ("md", "## 5 · Save the submission"),
   ("code", '''(HERE / "output" / "stories.md").write_text(stories)
(HERE / "output" / "twins.json").write_text(json.dumps({"retrieved": retrieved, "reranked": reranked}, indent=2))
k.submit(CHALLENGE, {"stories": HERE / "output" / "stories.md", "twins": HERE / "output" / "twins.json"},
         {"queries": QUERIES, "embed_only_ndcg": round(embed_only, 3),
          "models": ["embed-v-4-0", "Cohere-rerank-v5-pro", "cohere-command-a"]}, score);'''),
  ]),
"day-13-potluck-app": dict(
  emoji="💻", title="Bonus: The Potluck App", model="MAI-Code-1.1-Flash vs GPT-6.2 Sol",
  brief="Build a \"who's bringing what?\" app in one prompt: no duplicate dishes, dietary tags, and a nudge when nobody brings dessert.",
  what="code generation against hidden tests.", how="one prompt with the public spec → run hidden tests → accessibility checks → screenshot judge.",
  when="a small, fast coding model for small, well-specified code; a bigger model when the spec is fuzzy.",
  cells=[
   ("md", "## 🍽️ Your recipe\nThe public spec is `challenges/day-13-potluck-app/spec.md`. Change the prompt or the models. (In GitHub Copilot, paste the same prompt into agent mode and bring us the file.)"),
   ("code", '''SPEC = (REPO / "challenges" / CHALLENGE / "spec.md").read_text()
MODELS = ["MAI-Code-1.1-Flash", "gpt-6.2-sol"]
PROMPT = ("Implement this spec. Reply with ONLY the complete contents of potluck_app.py in one ```python block. "
          "Make render_html() warm, festive and accessible.\\n\\n" + SPEC)'''),
   ("md", "## 1 · One prompt per model"),
   ("code", '''import re
code = {}
for model in MODELS:
    reply = k.chat(model, PROMPT, name=f"app-{model}")
    match = re.search(r"```(?:python)?\\n(.*?)```", reply, re.S)
    code[model] = match.group(1) if match else reply
    meter = next(m for m in k.usage if m.get("name") == f"app-{model}")
    print(f"{model:20} {len(code[model].splitlines()):4} lines · {meter.get('output_tokens')} output tokens · {meter['seconds']} s")'''),
   ("md", "## 2 · Render a demo table and take a screenshot\nThe screenshot uses headless Edge or Chrome if you have one (otherwise the judge reads the HTML)."),
   ("code", '''import importlib.util, shutil, subprocess
BROWSERS = ["/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "google-chrome", "microsoft-edge", "chromium"]
browser = next((b for b in BROWSERS if Path(b).exists() or shutil.which(b)), None)
pages, shots = {}, {}
for model, src in code.items():
    path = HERE / "output" / f"potluck_app-{model}.py"
    path.write_text(src)
    spec = importlib.util.spec_from_file_location("app_" + re.sub(r"\\W", "_", model), path)
    app = importlib.util.module_from_spec(spec); spec.loader.exec_module(app)
    table = app.Potluck()
    for guest, dish, tags, course in [("Ama", "Jollof rice", ["vegan", "gluten-free"], "main"), ("Ben", "Pierogi", ["vegetarian"], "main"),
                                      ("Chen", "Mooncakes", ["vegetarian"], "dessert"), ("Dev", "Samosas", ["vegan"], "starter")]:
        table.add(guest, dish, tags, course)
    pages[model] = table.render_html()
    html = HERE / "output" / f"page-{model}.html"; html.write_text(pages[model])
    shot = HERE / "output" / f"page-{model}.png"
    if not shot.exists() and browser:
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--screenshot={shot}",
                        "--window-size=1100,900", html.as_uri()], capture_output=True, timeout=60)
    shots[model] = shot if shot.exists() else None
if all(shots.values()):
    contact_sheet(list(shots.values()), HERE / "output" / "pages.png", height=520)
    display(Image(filename=str(HERE / "output" / "pages.png")))'''),
   ("md", "## 3 · 🕵️ The secret judge\nHidden tests (run in a throwaway folder), accessibility checks on the HTML, and a screenshot judge."),
   ("code", '''scores = {m: judge.evaluate(k, {"code": code[m], "html": pages[m], "screenshot": shots[m]}, tag=f"-{m}") for m in MODELS}
for m, s in scores.items():
    meter = next(x for x in k.usage if x.get("name") == f"app-{m}")
    print(f"\\n== {m}: {s['tests']['passed']}/{s['tests']['total']} hidden tests · {meter['seconds']} s to write")
    show_scorecard(s)
    print("  a11y misses:", [c for c, ok in s["a11y"].items() if not ok] or "none")
    print("  verdict:", s["verdict"])'''),
   ("md", "## 4 · Save one submission per model"),
   ("code", '''for m, s in scores.items():
    files = {"potluck_app": HERE / "output" / f"potluck_app-{m}.py", "page": HERE / "output" / f"page-{m}.html"}
    if shots[m]:
        files["screenshot"] = shots[m]
    k.submit(CHALLENGE, files, {"model": m, "prompt": PROMPT}, s, submitter=f"potluck-hosts-{m}")'''),
  ]),
}

# python tools/build_recipes.py [day-09-food-court ...]  (no args = every recipe; this overwrites saved outputs)
only = set(sys.argv[1:])
for cid, r in RECIPES.items():
    if only and cid not in only:
        continue
    nb = nbf.v4.new_notebook()
    nb.metadata = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
                   "language_info": {"name": "python"}}
    cells = [nbf.v4.new_markdown_cell(header(cid, r["emoji"], r["title"], r["model"], r["brief"], r["what"], r["how"], r["when"])),
             nbf.v4.new_code_cell(SETUP.format(cid=cid))]
    for kind, src in r["cells"]:
        cells.append(nbf.v4.new_markdown_cell(src) if kind == "md" else nbf.v4.new_code_cell(src))
    cells.append(nbf.v4.new_markdown_cell(FOOTER.format(cid=cid)))
    nb.cells = cells
    out = REPO / "recipes" / cid / f"{cid}.ipynb"
    out.parent.mkdir(parents=True, exist_ok=True)
    nbf.write(nb, out)
    print("wrote", out.relative_to(REPO))
