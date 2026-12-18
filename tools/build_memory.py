"""Write docs/MEMORY.md: how the team's shared memory in Meko was built, used and promoted, and what it changed.

Reads runs/<run>/tasks.jsonl and calls.jsonl and reports/<run>/ablation.json (from `pindesk ablate`) for every
Meko run. Usage: py tools/build_memory.py
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GROUPS = [("meko", "Meko v1 (the measured configuration)"), ("meko-v2", "Meko v2 (post-hoc, see the methodology)")]


def runs(prefix: str) -> list[str]:
    names = [p.name for p in (ROOT / "runs").iterdir() if re.fullmatch(rf"{prefix}-s\d+", p.name)
             and (p / "tasks.jsonl").exists() and (ROOT / "reports" / p.name / "ablation.json").exists()]
    return sorted(names, key=lambda n: int(n.rsplit("-s", 1)[1]))


def jl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x]


def group(prefix: str, title: str) -> list[str]:
    names = runs(prefix)
    if not names:
        return []
    rows, bins, per_lesson = [], defaultdict(lambda: [0, 0, 0]), defaultdict(lambda: [0, 0])
    for r in names:
        tasks = jl(ROOT / "runs" / r / "tasks.jsonl")
        calls = {c["decision_id"]: c for c in jl(ROOT / "runs" / r / "calls.jsonl")}
        abl = json.loads((ROOT / "reports" / r / "ablation.json").read_text(encoding="utf-8"))
        les = [y for t in tasks for y in t["lessons"]]
        shown = sum(1 for c in calls.values() if c["agent"] in ("scout", "verifier", "reviewer")
                    and (c["refs"].get("memories") or any(s.startswith("team lesson")
                                                         for s in c["refs"].get("kb_sections") or [])))
        s = abl["summary"]
        rows.append([r, sum(t["mistakes"] for t in tasks), sum(y["action"] == "added" for y in les),
                     sum(y["action"] == "promoted" and "first_repo" in y for y in les),
                     sum(y["action"] == "promoted" and "confirmed_in" in y for y in les),
                     sum(y["action"] == "duplicate" for y in les), shown, s["replayed"], s["changed"],
                     s["helped"], s["hurt"], s["right_with"], s["right_without"]])
        for d in abl["decisions"]:
            sc = calls.get(d["decision_id"], {}).get("refs", {}).get("memory_scores") or []
            key = ("collective memory only" if not sc else "below 0.3" if max(sc) < 0.3
                   else "0.3 to 0.5" if max(sc) < 0.5 else "0.5 or more")
            changed = d["right_with"] != d["right_without"]
            bins[key][0] += 1
            bins[key][1] += changed and d["right_with"]
            bins[key][2] += changed and d["right_without"]
            if changed:
                for text in d["lessons"]:
                    per_lesson[(r, text)][0 if d["right_with"] else 1] += 1
    tot = [sum(x[i] for x in rows) for i in range(1, len(rows[0]))]
    out = [f"## {title}", "",
           f"{len(names)} runs. Each row is one run over all 21 repositories. *Shown* counts Scout, Verifier and "
           "Reviewer decisions whose prompt carried at least one lesson; the replay columns come from "
           "`pindesk ablate`, which asks every Scout and Verifier decision that used a lesson again from its Meko "
           "prompt artifact with the lessons removed (same model, temperature 0) and scores both answers.", "",
           "| Run | Corrections | Lessons added | Promoted: taught again | Promoted: confirmed | Duplicates skipped "
           "| Decisions shown a lesson | Replayed | Changed | Lessons fixed it | Lessons broke it "
           "| Right with / without |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for x in rows + [["**all**"] + tot]:
        out.append(f"| {x[0]} | " + " | ".join(str(v) for v in x[1:11]) + f" | {x[11]} / {x[12]} |")
    out += ["", f"Over the {len(names)} runs the lessons fixed **{tot[8]}** answers and broke **{tot[9]}**; "
                f"{tot[10]} replayed answers were right with the lessons and {tot[11]} without.", "",
            "By the best match score of the shared-memory lessons the decision was shown (Meko's `memory_search` "
            "score; *collective memory only* means the lesson came from the knowledge base after promotion):", "",
            "| Best lesson score | Replayed | Lessons fixed it | Lessons broke it |", "|---|---|---|---|"]
    for k in ("below 0.3", "0.3 to 0.5", "0.5 or more", "collective memory only"):
        if k in bins:
            out.append(f"| {k} | {bins[k][0]} | {bins[k][1]} | {bins[k][2]} |")
    best = sorted(per_lesson.items(), key=lambda kv: (kv[1][1] - kv[1][0], -kv[1][0]))
    out += ["", "Lessons that changed the most answers (a decision shown two lessons counts for both):", "",
            "| Run | Fixed | Broke | Lesson |", "|---|---|---|---|"]
    for (r, text), (h, k) in best[:5] + [x for x in best[::-1][:3] if x[1][1] > x[1][0]]:
        out.append(f"| {r} | {h} | {k} | {text[:170].replace('|', '/')} |")
    return out + [""]


def main() -> None:
    lines = ["# Shared memory: how the team learns, and what it changed", "",
             "The four agents share one memory in Meko. The lifecycle of a lesson:", "",
             "1. The maintainer's labels mark the team's wrong answers on a repository (*corrections*).",
             "2. The Curator reads the corrections and the lessons that already exist (`memory_search`), and writes "
             "new lessons. Each is stored with `memory_add` in the run's datapack, with the repository that taught it.",
             "3. Every later decision of every agent searches that memory (`context_search`, source memory) and is "
             "shown the best matches. The lesson ids and scores are recorded in the decision's Meko turn.",
             "4. A lesson is promoted to collective memory (`memory_promote`) when a second repository teaches it "
             "again (similarity 0.85 or more), or when it matched decisions the maintainer then confirmed in two "
             "other repositories. A promoted lesson leaves the memory search and is found through the knowledge "
             "base, next to the handbook.",
             "5. `pindesk ablate` replays the decisions that used lessons without them, to measure what they changed.",
             "", "Every step is in Meko: lessons are memories, promotions are `memory_promote` calls, and each use "
             "is in a decision trace. The audit report of a run lists every lesson and the later decisions that "
             "were shown it.", ""]
    for prefix, title in GROUPS:
        lines += group(prefix, title)
    lines += ["## Limits", "",
              "The replay holds everything else fixed (same prompt artifact minus the lessons, temperature 0), so a "
              "changed answer is caused by the lessons. It is measured on the same 21 repositories and 131 labels "
              "the lessons were learned from, so it shows what memory did inside a run, not how it carries to new "
              "repositories."]
    p = ROOT / "docs" / "MEMORY.md"
    p.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {p}")


if __name__ == "__main__":
    main()
