"""Rebuild HALL_OF_FAME.md from every submissions/<challenge>/<run>/meta.json.

Usage: python tools/hall_of_fame.py
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
rows = {}


def guest_model(cid):
    brief = REPO / "challenges" / cid / "challenge.md"
    for line in brief.read_text().splitlines() if brief.exists() else []:
        if "Guest model" in line:
            return line.split("|")[2].strip()
    return "?"

for meta in sorted(REPO.glob("submissions/*/*/meta.json")):
    m = json.loads(meta.read_text())
    e = m.get("evaluation", {})
    rows.setdefault(m["challenge_id"], []).append({
        "id": m["submission_id"], "who": m["submitter"], "model": m.get("model") or guest_model(m["challenge_id"]),
        "score": e.get("score"), "passed": e.get("passed"), "verdict": e.get("verdict", ""),
        "path": meta.parent.relative_to(REPO).as_posix(),
    })

out = ["# 🏆 #ModelPotluck Hall of Fame", "",
       "Scores come from each day's secret evaluator (`challenges/<day>/evaluator.py`).",
       "Rebuilt by `python tools/hall_of_fame.py`. Host runs seed the board: beat them!", ""]
for cid in sorted(rows):
    out += [f"## {cid}", "", "| Rank | Score | Submitter | Model | Verdict | Entry |", "| --- | --- | --- | --- | --- | --- |"]
    ranked = sorted(rows[cid], key=lambda r: -(r["score"] or 0))
    for i, r in enumerate(ranked, 1):
        medal = {1: "🥇", 2: "🥈", 3: "🥉"}.get(i, str(i))
        flag = "" if r["passed"] else " ⛔"
        out.append(f"| {medal} | **{r['score']}**{flag} | {r['who']} | `{r['model']}` | {r['verdict']} | [`{r['id']}`]({r['path']}/meta.json) |")
    out.append("")
(REPO / "HALL_OF_FAME.md").write_text("\n".join(out))
print(f"HALL_OF_FAME.md: {sum(map(len, rows.values()))} entries across {len(rows)} challenges")
