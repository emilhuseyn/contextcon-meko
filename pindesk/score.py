"""Score runs against the hand labels and write the results table (docs/RESULTS.md, docs/results.json, charts)."""
from __future__ import annotations

import json
import re
import statistics as st
from collections import defaultdict
from pathlib import Path

from . import context, corpus, llm

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "runs"
RUN_NAME = re.compile(r"(baseline|meko)-s\d+")
HANDBOOK_CHARS = len("\n\n".join(p.read_text(encoding="utf-8") for p in context.HANDBOOK))
# Two-sided 95% Student t quantiles by degrees of freedom, for paired confidence intervals over seeds.
T95 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
       11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086,
       25: 2.060, 30: 2.042}


def load(run_dir: Path) -> dict:
    meta = json.loads((run_dir / "meta.json").read_text(encoding="utf-8"))
    tasks = [json.loads(x) for x in (run_dir / "tasks.jsonl").read_text(encoding="utf-8").splitlines() if x]
    calls = [json.loads(x) for x in (run_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines() if x]
    return {"dir": run_dir, "meta": meta, "tasks": tasks, "calls": calls}


def _f1(tp: int, fp: int, fn: int) -> tuple[float, float, float]:
    p = tp / (tp + fp) if tp + fp else 1.0
    r = tp / (tp + fn) if tp + fn else 1.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def quality(tasks: list[dict], labs: dict) -> dict:
    c = defaultdict(int)
    conf: dict[str, int] = defaultdict(int)
    verdict_errors = []
    for t in tasks:
        rid = t["repo_id"]
        for key, said in t["scout"].items():
            path, line = key.rsplit("|", 1)
            lab = labs.get(f"{rid}|{path}|{line}")
            if lab is None:
                continue
            c["candidates"] += 1
            c["scout_tp"] += said and lab["download"]
            c["scout_fp"] += said and not lab["download"]
            c["scout_fn"] += (not said) and lab["download"]
            pred = t["final"].get(key) if said else None
            if said and lab["download"]:
                conf[f"{lab['verify']}>{pred}"] += 1
                c["verify_n"] += 1
                c["verify_ok"] += t["verifier"].get(key) == lab["verify"]
                c["final_ok"] += pred == lab["verify"]
            prob_true = lab["download"] and lab["verify"] != "PINNED"
            prob_pred = said and pred != "PINNED"
            c["prob_tp"] += prob_true and prob_pred
            c["prob_fp"] += prob_pred and not prob_true
            c["prob_fn"] += prob_true and not prob_pred
            right = (lab["download"], lab["verify"] if lab["download"] else None)
            c["decisions_ok"] += (said, pred) == right
        c["repos"] += 1
        c["verdict_ok"] += t["verdict"] == corpus.repo_verdict(rid, labs)
        if t["verdict"] != corpus.repo_verdict(rid, labs):
            verdict_errors.append(f"{rid}: {corpus.repo_verdict(rid, labs)} said {t['verdict']}")
    sp, sr, sf = _f1(c["scout_tp"], c["scout_fp"], c["scout_fn"])
    pp, pr, pf = _f1(c["prob_tp"], c["prob_fp"], c["prob_fn"])
    return {
        "problem_f1": pf, "problem_precision": pp, "problem_recall": pr,
        "scout_precision": sp, "scout_recall": sr, "scout_f1": sf,
        "verifier_accuracy": c["verify_ok"] / c["verify_n"] if c["verify_n"] else 0.0,
        "decision_accuracy": c["decisions_ok"] / c["candidates"] if c["candidates"] else 0.0,
        "verdict_accuracy": c["verdict_ok"] / c["repos"] if c["repos"] else 0.0,
        "counts": dict(c), "confusion": dict(conf), "verdict_errors": verdict_errors,
    }


def summarize(run: dict, labs: dict) -> dict:
    t = run["tasks"]
    n = len(t)
    q = quality(t, labs)
    by_agent = defaultdict(lambda: {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0})
    ctx_chars = sum(c["context_chars"] for c in run["calls"])
    hb_chars = sum(HANDBOOK_CHARS for c in run["calls"] if c["context_chars"] >= HANDBOOK_CHARS)
    for c in run["calls"]:
        a = by_agent[c["agent"]]
        a["calls"] += 1
        a["prompt_tokens"] += c["prompt_tokens"]
        a["completion_tokens"] += c["completion_tokens"]
    return {
        "run": run["meta"]["run_id"], "mode": run["meta"]["mode"], "seed": run["meta"]["seed"], "tasks": n,
        "model": run["meta"]["model"],
        "total_tokens": sum(x["total_tokens"] for x in t),
        "prompt_tokens": sum(x["prompt_tokens"] for x in t),
        "completion_tokens": sum(x["completion_tokens"] for x in t),
        "tokens_per_task": sum(x["total_tokens"] for x in t) / n,
        "calls": sum(x["calls"] for x in t),
        "latency_s_per_task": sum(x["wall_ms"] for x in t) / n / 1000,
        "llm_s_per_task": sum(x["llm_ms"] for x in t) / n / 1000,
        "meko_s_per_task": sum(x["meko_ms"] for x in t) / n / 1000,
        "cost_usd": sum(x["cost_usd"] for x in t), "cost_usd_per_task": sum(x["cost_usd"] for x in t) / n,
        "mistakes": sum(x["mistakes"] for x in t),
        "lessons_added": sum(1 for x in t for y in x["lessons"] if y["action"] == "added"),
        "lessons_promoted": sum(1 for x in t for y in x["lessons"] if y["action"] == "promoted"),
        "context_chars": ctx_chars, "handbook_chars_sent": hb_chars,
        "by_agent": dict(by_agent), **{k: v for k, v in q.items() if k != "counts"}, "counts": q["counts"],
        "verifier_calls": [{"task_idx": c["task_idx"], "prompt_tokens": c["prompt_tokens"]}
                           for c in run["calls"] if c["agent"] == "verifier"],
        "per_position": [{"task_idx": x["task_idx"], "total_tokens": x["total_tokens"], "mistakes": x["mistakes"],
                          "wall_ms": x["wall_ms"]} for x in sorted(t, key=lambda x: x["task_idx"])],
    }


def _ci(xs: list[float]) -> tuple[float, float, float]:
    """Mean and two-sided 95% t interval of paired differences."""
    m = st.mean(xs)
    if len(xs) < 2:
        return m, m, m
    df = len(xs) - 1
    t = T95.get(df) or T95[max(k for k in T95 if k <= df)] if df <= 30 else 1.96
    h = t * st.stdev(xs) / len(xs) ** 0.5
    return m, m - h, m + h


def _ms(xs: list[float], fmt: str) -> str:
    if len(xs) == 1:
        return format(xs[0], fmt)
    return f"{format(st.mean(xs), fmt)} ± {format(st.stdev(xs), fmt)}"


def chart(rows: list[dict], path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = {"baseline": "#C2410C", "meko": "#1D4ED8"}
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), dpi=150)
    for mode in ("baseline", "meko"):
        rs = [r for r in rows if r["mode"] == mode]
        if not rs:
            continue
        n = max(len(r["per_position"]) for r in rs)
        per = [st.mean(r["per_position"][i]["total_tokens"] for r in rs if i < len(r["per_position"]))
               for i in range(n)]
        cum, s = [], 0
        for v in per:
            s += v
            cum.append(s / 1000)
        label = "Baseline (no Meko)" if mode == "baseline" else "Meko"
        axes[0].plot(range(1, n + 1), cum, color=colors[mode], lw=2.2, label=label)
        ver = []
        for i in range(n):
            xs = [c["prompt_tokens"] for r in rs for c in r.get("verifier_calls", []) if c["task_idx"] == i]
            ver.append(st.mean(xs) if xs else float("nan"))
        axes[1].plot(range(1, n + 1), ver, color=colors[mode], lw=1.8, marker="o", ms=3, label=label)
    axes[0].set_title("Cumulative tokens as the team audits more repositories", fontsize=10, loc="left")
    axes[0].set_xlabel("repositories audited")
    axes[0].set_ylabel("thousand tokens (mean over seeds)")
    axes[1].set_title("Prompt tokens per Verifier decision, by position in the run", fontsize=10, loc="left")
    axes[1].set_xlabel("position in the run (repositories audited so far + 1)")
    axes[1].set_ylabel("prompt tokens (mean over seeds)")
    axes[1].set_ylim(bottom=0)
    from matplotlib.ticker import MaxNLocator
    for ax in axes:
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.grid(alpha=0.25)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def paired_section(by: dict, paired: list[int]) -> list[str]:
    n = len(paired)
    lines = ["", "## Paired differences, Meko minus baseline (95% confidence intervals)", "",
             f"Each seed gives one baseline run and one Meko run on the same repository order, so the difference is "
             f"taken per seed and the interval is a Student t interval over the {n} paired differences.", "",
             "| Measure | Meko minus baseline | 95% CI | Meko equal or better |", "|---|---|---|---|"]
    specs = [("Token reduction, %", lambda s: (1 - by["meko", s]["total_tokens"] / by["baseline", s]["total_tokens"])
              * 100, ".1f", None),
             ("Problem-site F1", lambda s: by["meko", s]["problem_f1"] - by["baseline", s]["problem_f1"], "+.3f", 1),
             ("Decision accuracy, points", lambda s: (by["meko", s]["decision_accuracy"]
                                                      - by["baseline", s]["decision_accuracy"]) * 100, "+.1f", 1),
             ("Verifier class accuracy, points", lambda s: (by["meko", s]["verifier_accuracy"]
                                                            - by["baseline", s]["verifier_accuracy"]) * 100, "+.1f", 1),
             ("Repository verdict accuracy, points", lambda s: (by["meko", s]["verdict_accuracy"]
                                                               - by["baseline", s]["verdict_accuracy"]) * 100, "+.1f", 1),
             ("Maintainer corrections per run", lambda s: by["meko", s]["mistakes"] - by["baseline", s]["mistakes"],
              "+.1f", -1),
             ("Latency per task, s", lambda s: by["meko", s]["latency_s_per_task"]
              - by["baseline", s]["latency_s_per_task"], "+.1f", -1)]
    for label, f, fmt, better in specs:
        xs = [f(s) for s in paired]
        m, lo, hi = _ci(xs)
        ok = "" if better is None else f"{sum(x * better >= 0 for x in xs)} of {n}"
        lines.append(f"| {label} | {m:{fmt}} | {lo:{fmt}} to {hi:{fmt}} | {ok} |")
    lines += ["", f"What the intervals cover: the model runs at temperature 0 and a seed only changes the order of the "
                  f"same 21 repositories (and with it which lessons exist when each repository is audited). The "
                  f"{n} runs are therefore not {n} independent samples of repositories: the intervals measure "
                  f"run-to-run variation on this corpus (21 repositories, 131 labelled candidate lines, labelled by "
                  f"one person), not how the result would carry to other repositories or another labeller."]
    return lines


def factor_section(agg: dict) -> list[str]:
    if set(agg) != {"baseline", "meko"}:
        return []
    B, M = agg["baseline"], agg["meko"]
    tot = lambda rs, k: sum(r[k] for r in rs)  # noqa: E731
    f = tot(B, "total_tokens") / tot(M, "total_tokens")
    n = min(len(r["per_position"]) for r in B + M)
    pos = lambda rs, i: st.mean(r["per_position"][i]["total_tokens"] for r in rs)  # noqa: E731
    marks = sorted({0, 4, 9, 14, n - 1} & set(range(n)))
    lines = ["", "## Meko's \"up to 15x\", tested", "",
             "The challenge quotes Meko: multi-agent systems \"burn up to 15x fewer tokens\" with it. On this task "
             f"the measured factor is **{f:.2f}x** ({tot(B, 'total_tokens'):,} → {tot(M, 'total_tokens'):,} tokens, "
             f"{(1 - 1 / f) * 100:.1f}% fewer), counted by the model server for every call.", "",
             "| Scale | Baseline tokens | Meko tokens | Factor |", "|---|---|---|---|"]
    for i in marks:
        b, m = pos(B, i), pos(M, i)
        lines.append(f"| Repository #{i + 1} of a run (mean over seeds) | {b:,.0f} | {m:,.0f} | {b / m:.2f}x |")
    for k in sorted({5, 10, n} & set(range(2, n + 1))):
        b, m = sum(pos(B, i) for i in range(k)), sum(pos(M, i) for i in range(k))
        lines.append(f"| First {k} repositories of a run, cumulative | {b:,.0f} | {m:,.0f} | {b / m:.2f}x |")
    for a in ("reviewer", "verifier", "scout", "curator"):
        b = sum(r["by_agent"].get(a, {}).get("prompt_tokens", 0) + r["by_agent"].get(a, {}).get("completion_tokens", 0)
                for r in B)
        m = sum(r["by_agent"].get(a, {}).get("prompt_tokens", 0) + r["by_agent"].get(a, {}).get("completion_tokens", 0)
                for r in M)
        lines.append(f"| {a.capitalize()}, all runs | {b:,} | {m:,} | {b / m:.2f}x |")
    hb = tot(B, "handbook_chars_sent") / max(1, tot(B, "context_chars")) * 100
    lines += ["", f"Where the saving comes from: input. Output tokens are about the same "
                  f"({tot(B, 'completion_tokens'):,} vs {tot(M, 'completion_tokens'):,}); prompt tokens fall "
                  f"{tot(B, 'prompt_tokens') / tot(M, 'prompt_tokens'):.2f}x. The whole handbook "
                  f"({HANDBOOK_CHARS:,} characters) is {hb:.0f}% of the context characters the baseline sends; Meko "
                  f"sends the best few passages instead, and the team's lessons and the repository's earlier outputs "
                  f"as search results rather than in full. The factor grows slowly with position in a run, because the "
                  f"baseline's lesson board and transcript grow while Meko's prompts stay bounded by the retrieval "
                  f"limits. The Curator reads only the maintainer's corrections in both modes, so it saves nothing.", "",
              "Why not 15x here: the factor is capped by how much of each prompt retrieval can remove. The handbook "
              "is small (five files), and the instructions, the task text (the build file lines) and the passages "
              "that are kept form a floor that both modes pay. A larger knowledge base or a longer shared history "
              "would widen the factor; we did not inflate the handbook to show that."]
    cp = ROOT / "docs" / "meko-counter.json"
    if cp.exists():
        c = json.loads(cp.read_text(encoding="utf-8"))
        measured = tot(B, "total_tokens") - tot(M, "total_tokens")
        lines += ["", f"Meko's own counter, for calibration: over the {c['runs']} Meko runs its token-savings metric "
                      f"reports **{c['tokens_saved']:,} tokens saved** ({c['saved_pct']:.1f}%, "
                      f"{c['tokens_if_raw'] / c['tokens_sent']:.1f}x) across {c['requests']:,} searches; the measured "
                      f"saving is {measured:,} tokens, {c['tokens_saved'] / measured:.1f} times smaller. Meko compares "
                      f"each search with sending the whole knowledge base, which its metrics size at "
                      f"{c['kb_tokens_per_chunk']:,.0f} tokens per indexed chunk ({c['kb_chunks']} chunks of "
                      f"{c['kb_bytes']:,} bytes in `{c['example_run']}` count as {c['kb_tokens']:,} tokens). The "
                      f"table above counts what the model actually received. Source: `docs/meko-counter.json`, "
                      f"written by `py tools/meko_counter.py` from Meko's `/datapacks/:id/metrics`."]
    return lines


def quality_section(agg: dict) -> list[str]:
    if set(agg) != {"baseline", "meko"}:
        return []
    labs = corpus.labels()
    repos = sorted({k.split("|")[0] for k in labs})
    fails = sum(corpus.repo_verdict(r, labs) == "FAIL" for r in repos)
    classes = ("NONE", "SAME_ORIGIN", "PINNED")
    conf = {m: defaultdict(int) for m in agg}
    for m, rs in agg.items():
        for r in rs:
            for k, v in r["confusion"].items():
                conf[m][k] += v
    lines = ["", "## Quality in detail", "",
             "Final class of every download site the Scout found, against the maintainer's label, summed over all "
             "runs (rows: label; columns: the team's answer).", "",
             "| Label | Mode | " + " | ".join(classes) + " |", "|---|---|" + "---|" * len(classes)]
    for lab in classes:
        for m in agg:
            lines.append(f"| {lab} | {m} | " + " | ".join(str(conf[m].get(f"{lab}>{p}", 0)) for p in classes) + " |")
    unsafe_as_pinned = {m: conf[m].get("NONE>PINNED", 0) + conf[m].get("SAME_ORIGIN>PINNED", 0) for m in agg}
    pinned_flagged = {m: conf[m].get("PINNED>NONE", 0) + conf[m].get("PINNED>SAME_ORIGIN", 0) for m in agg}
    errs = {m: sorted({e for r in rs for e in r["verdict_errors"]}) for m, rs in agg.items()}
    n_err = {m: sum(len(r["verdict_errors"]) for r in rs) for m, rs in agg.items()}
    gap = sorted({e.split(":")[0] for m in errs for e in errs[m]})
    off = {m: sum(v for k, v in conf[m].items() if k.split(">")[0] != k.split(">")[1]) for m in agg}
    lines += ["",
              f"- Unsafe downloads called PINNED (the costly miss): baseline {unsafe_as_pinned['baseline']}, Meko "
              f"{unsafe_as_pinned['meko']}.",
              f"- Pinned downloads flagged as a problem (a false alarm): baseline {pinned_flagged['baseline']}, Meko "
              f"{pinned_flagged['meko']}.",
              f"- NONE called SAME_ORIGIN: baseline {conf['baseline'].get('NONE>SAME_ORIGIN', 0)}, Meko "
              f"{conf['meko'].get('NONE>SAME_ORIGIN', 0)}. Both classes are problem sites, so this lowers Verifier "
              f"class accuracy and adds maintainer corrections but not problem-site F1. Meko makes "
              f"{off['meko'] - off['baseline']} more wrong classes than the baseline in all; this confusion is "
              f"{conf['meko'].get('NONE>SAME_ORIGIN', 0) - conf['baseline'].get('NONE>SAME_ORIGIN', 0)} of them.",
              f"- Repository verdicts: {fails} of {len(repos)} repositories are FAIL by the labels, so always "
              f"answering FAIL would score {fails / len(repos) * 100:.0f}%. Wrong verdicts over all runs: baseline "
              f"{n_err['baseline']} ({'; '.join(errs['baseline']) or 'none'}), Meko {n_err['meko']} "
              f"({'; '.join(errs['meko']) or 'none'})."
              + (f" Every wrong verdict is on {gap[0]}." if len(gap) == 1 else "")]
    return lines


def v2_section(agg: dict, labs: dict, out_dir: Path) -> list[str]:
    dirs = sorted((p for p in RUNS.iterdir() if re.fullmatch(r"meko-v2-s\d+", p.name) and (p / "tasks.jsonl").exists()),
                  key=lambda p: int(p.name.rsplit("-s", 1)[1]))
    if not dirs or set(agg) != {"baseline", "meko"}:
        return []
    v2 = [summarize(load(d), labs) for d in dirs]
    (out_dir / "results-v2.json").write_text(json.dumps(v2, indent=1), encoding="utf-8")
    G = {"Baseline (no Meko)": agg["baseline"], "Meko v1 (measured)": agg["meko"], "Meko v2 (post-hoc)": v2}
    lines = ["", "## Post-hoc variant: Meko v2", "",
             f"Declared in `docs/METHODOLOGY.md` before its runs and designed after seeing v1's errors on this same "
             f"corpus, so it is not a clean test. {len(v2)} runs (seeds "
             f"{', '.join(str(r['seed']) for r in v2)}), compared with the same baseline runs. v1 stays the measured "
             f"result.", "", "| | " + " | ".join(G) + " |", "|---|" + "---|" * len(G)]
    for label, key, fmt, scale in (("Tokens per task", "tokens_per_task", ",.0f", 1),
                                   ("Latency per task, s", "latency_s_per_task", ".1f", 1),
                                   ("Problem-site F1", "problem_f1", ".3f", 1),
                                   ("Decision accuracy", "decision_accuracy", ".3f", 1),
                                   ("Verifier class accuracy", "verifier_accuracy", ".3f", 1),
                                   ("Repository verdict accuracy", "verdict_accuracy", ".3f", 1),
                                   ("Maintainer corrections per run", "mistakes", ".1f", 1)):
        lines.append(f"| {label} | " + " | ".join(_ms([r[key] * scale for r in rs], fmt) for rs in G.values()) + " |")
    tb = st.mean(r["tokens_per_task"] for r in agg["baseline"])
    lines.append("| Fewer tokens than the baseline (mean tokens per task) | | " + " | ".join(
        f"{(1 - st.mean(r['tokens_per_task'] for r in rs) / tb) * 100:.1f}% "
        f"({tb / st.mean(r['tokens_per_task'] for r in rs):.2f}x)" for rs in (agg["meko"], v2)) + " |")
    by = {("baseline", r["seed"]): r for r in agg["baseline"]} | {("v1", r["seed"]): r for r in agg["meko"]} | \
         {("v2", r["seed"]): r for r in v2}
    lines += ["", "Paired by seed, 95% intervals:", "", "| Measure | v2 minus baseline | v2 minus v1 |", "|---|---|---|"]
    for label, key, scale, fmt in (("Problem-site F1", "problem_f1", 1, "+.3f"),
                                   ("Decision accuracy, points", "decision_accuracy", 100, "+.1f"),
                                   ("Verifier class accuracy, points", "verifier_accuracy", 100, "+.1f"),
                                   ("Maintainer corrections per run", "mistakes", 1, "+.1f"),
                                   ("Tokens per task", "tokens_per_task", 1, "+,.0f")):
        cells = []
        for ref in ("baseline", "v1"):
            ss = [r["seed"] for r in v2 if (ref, r["seed"]) in by]
            m, lo, hi = _ci([(by["v2", x][key] - by[ref, x][key]) * scale for x in ss])
            cells.append(f"{m:{fmt}} ({lo:{fmt}} to {hi:{fmt}})")
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    conf = defaultdict(int)
    for r in v2:
        for k, v in r["confusion"].items():
            conf[k] += v
    lines += ["", f"v2 Verifier, summed over its runs: NONE called SAME_ORIGIN {conf.get('NONE>SAME_ORIGIN', 0)} "
                  f"times (v1: {sum(r['confusion'].get('NONE>SAME_ORIGIN', 0) for r in agg['meko'])}), unsafe "
                  f"downloads called PINNED {conf.get('NONE>PINNED', 0) + conf.get('SAME_ORIGIN>PINNED', 0)} (v1: "
                  f"{sum(r['confusion'].get('NONE>PINNED', 0) + r['confusion'].get('SAME_ORIGIN>PINNED', 0) for r in agg['meko'])}"
                  f"), wrong repository verdicts {sum(len(r['verdict_errors']) for r in v2)}.", "",
              "![Tokens against quality](frontier.png)"]
    lines += _v2_why(dirs, labs)
    frontier(G, out_dir / "frontier.png")
    return lines


def _verifier_context(run_dirs: list[Path]) -> dict:
    n, sec, lesson = 0, defaultdict(int), 0
    for d in run_dirs:
        for c in (json.loads(x) for x in (d / "calls.jsonl").read_text(encoding="utf-8").splitlines() if x):
            if c["agent"] != "verifier":
                continue
            n += 1
            ss = {s.split(" > ", 1)[-1] for s in c["refs"].get("kb_sections", [])}
            for s in ss:
                sec[s] += 1
            sec["any SAME_ORIGIN passage"] += any("SAME_ORIGIN" in s for s in ss)
            lesson += bool(c["refs"].get("memories"))
    return {"n": n, "sec": sec, "lesson": lesson}


def _ablation_totals(names: list[str]) -> tuple[int, int, int]:
    sm = [json.loads(p.read_text(encoding="utf-8"))["summary"] for n in names
          if (p := ROOT / "reports" / n / "ablation.json").exists()]
    return sum(x["replayed"] for x in sm), sum(x["helped"] for x in sm), sum(x["hurt"] for x in sm)


def _v2_why(v2_dirs: list[Path], labs: dict) -> list[str]:
    v1_dirs = [RUNS / f"meko-s{d.name.rsplit('-s', 1)[1]}" for d in v2_dirs]
    v1_dirs = [d for d in v1_dirs if (d / "calls.jsonl").exists()]
    a, b = _verifier_context(v1_dirs), _verifier_context(v2_dirs)
    pct = lambda x, k: f"{x['sec'].get(k, 0) / x['n'] * 100:.0f}%" if x["n"] else "-"  # noqa: E731
    always = defaultdict(int)
    for d in v2_dirs:
        for t in (json.loads(x) for x in (d / "tasks.jsonl").read_text(encoding="utf-8").splitlines() if x):
            for key, cls in t.get("verifier", {}).items():
                lab = labs.get(f"{t['repo_id']}|{key}")
                if lab and lab["download"] and lab["verify"] == "NONE" and cls == "SAME_ORIGIN":
                    always[f"{t['repo_id']} {key.replace('|', ':')}"] += 1
    worst = sorted(always.items(), key=lambda kv: -kv[1])[:4]
    r1, h1, b1 = _ablation_totals([d.name for d in v1_dirs])
    r2, h2, b2 = _ablation_totals([d.name for d in v2_dirs])
    by_lesson = defaultdict(lambda: [0, 0])
    for d in v2_dirs:
        for c in (json.loads(x) for x in (d / "calls.jsonl").read_text(encoding="utf-8").splitlines() if x):
            if c["agent"] != "verifier":
                continue
            rid, _, path, line = c["decision_id"].split(":", 3)
            lab = labs.get(f"{rid}|{path}|{line}")
            if lab and lab["download"] and lab["verify"] == "NONE":
                k = bool(c["refs"].get("memories"))
                by_lesson[k][0] += 1
                by_lesson[k][1] += c["output"].get("class") == "SAME_ORIGIN"
    replay = defaultdict(lambda: [0, 0])
    for d in v1_dirs:
        p = ROOT / "reports" / d.name / "ablation.json"
        if not p.exists():
            continue
        for x in json.loads(p.read_text(encoding="utf-8"))["decisions"]:
            if x["agent"] != "verifier":
                continue
            rid, _, path, line = x["decision_id"].split(":", 3)
            k = f"{rid} {path}:{line}"
            if k in dict(worst):
                replay[k][0] += 1
                replay[k][1] += x["without"] == "NONE"
    rows = [("A SAME_ORIGIN passage of the handbook", "any SAME_ORIGIN passage"),
            ("\"How to tell SAME_ORIGIN from PINNED quickly\"", "How to tell SAME_ORIGIN from PINNED quickly"),
            ("\"NONE: common shapes\"", "NONE: common shapes"),
            ("\"grep of a literal hash\" (a PINNED idiom)", "grep of a literal hash")]
    out = ["", "### Why v2 did worse", "",
           "v2 was meant to fix v1's main error (unchecked downloads called SAME_ORIGIN) and made it more common. "
           "What its Verifier was shown, against v1 on the same seeds:", "",
           "| Verifier prompts that carried | v1 | v2 |", "|---|---|---|"]
    out += [f"| {label} | {pct(a, k)} | {pct(b, k)} |" for label, k in rows]
    out.append(f"| At least one team lesson | {a['lesson'] / a['n'] * 100:.0f}% | {b['lesson'] / b['n'] * 100:.0f}% |")
    no, yes = by_lesson[False], by_lesson[True]
    out += ["",
            "Both changes contributed, and they were made together, so their shares cannot be separated exactly:", "",
            "- The handbook passages. The rewritten search question names all three classes; it brings in \"How to "
            "tell SAME_ORIGIN from PINNED quickly\" and pushes out the PINNED idioms. The model then gives reasons "
            "like \"the hash is fetched from the same release\" for lines that fetch no hash. Lines labelled NONE "
            "that v2 called SAME_ORIGIN in most runs: " + ", ".join(
                f"{k} ({v} of {len(v2_dirs)}"
                + (f"; v1's own prompt with its lessons removed answers NONE in {replay[k][1]} of {replay[k][0]} "
                   f"replays" if replay[k][0] else "") + ")" for k, v in worst) + ".",
            f"- The 0.5 floor on lessons. It hid most of them (the last row above). On lines labelled NONE, v2's "
            f"Verifier answered SAME_ORIGIN in {no[1]} of {no[0]} decisions without a lesson "
            f"({no[1] / no[0] * 100:.0f}%) and {yes[1]} of {yes[0]} with one ({yes[1] / yes[0] * 100:.0f}%; not a "
            f"controlled comparison, since lessons exist only for some lines). The "
            f"lessons v2 kept were more precise in the replay (fixed {h2}, broke {b2} of {r2}; v1: fixed {h1}, broke "
            f"{b1} of {r1}), but there were far fewer of them.",
            "- A further variant tuned on the same 21 repositories would be a third look at the same data. We stop "
            "here and keep v1 as the result."]
    return out


def frontier(G: dict, path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = ["#C2410C", "#1D4ED8", "#059669"]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), dpi=150)
    for ax, key, title in ((axes[0], "problem_f1", "Problem-site F1"),
                           (axes[1], "decision_accuracy", "Decision accuracy")):
        for (label, rs), c in zip(G.items(), colors):
            xs = [r["tokens_per_task"] / 1000 for r in rs]
            ys = [r[key] for r in rs]
            ax.scatter(xs, ys, color=c, alpha=0.35, s=14)
            ax.errorbar(st.mean(xs), st.mean(ys), xerr=st.stdev(xs) if len(xs) > 1 else 0,
                        yerr=st.stdev(ys) if len(ys) > 1 else 0, color=c, marker="o", ms=7, capsize=3, label=label)
        ax.set_title(f"{title} (one dot per run)", fontsize=10, loc="left")
        ax.set_xlabel("thousand tokens per task (repository)")
        ax.set_xlim(left=0)
        ax.grid(alpha=0.25)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False, fontsize=8, loc="lower right")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main(run_dirs: list[str], out: str) -> None:
    labs = corpus.labels()
    dirs = [Path(d) for d in run_dirs] if run_dirs else sorted(
        (p for p in RUNS.iterdir() if RUN_NAME.fullmatch(p.name) and (p / "tasks.jsonl").exists()),
        key=lambda p: (p.name.split("-s")[0], int(p.name.split("-s")[1])))
    rows = [summarize(load(d), labs) for d in dirs]
    out_p = ROOT / out
    out_p.parent.mkdir(parents=True, exist_ok=True)
    (out_p.parent / "results.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    chart(rows, out_p.parent / "tokens-by-scale.png")

    modes = [m for m in ("baseline", "meko") if any(r["mode"] == m for r in rows)]
    agg = {m: [r for r in rows if r["mode"] == m] for m in modes}
    seeds = sorted({r["seed"] for r in rows})
    lines = ["# Results", "",
             f"Each run audits all {rows[0]['tasks']} repositories of the corpus once (one task = one repository). "
             f"Each mode has {min(len(v) for v in agg.values())} runs, seeds {seeds[0]}-{seeds[-1]}; a seed sets the "
             "repository order, and both modes use the same seeds and the same inputs.", "",
             f"Model: `{rows[0]['model']}` (local, LM Studio, temperature 0). Cost is estimated at the Anthropic API "
             f"list price of Claude Sonnet 4.6, ${llm.PRICE_IN:g} per million input tokens and ${llm.PRICE_OUT:g} "
             "per million output tokens, as a reference; the local runs themselves cost nothing.", "",
             "| | " + " | ".join("Baseline (no Meko)" if m == "baseline" else "Meko" for m in modes) + " |",
             "|---|" + "---|" * len(modes)]

    def row(label: str, key: str, fmt: str, scale: float = 1.0, total: bool = False) -> None:
        cells = []
        for m in modes:
            xs = [r[key] * scale for r in agg[m]]
            cells.append(format(sum(xs), fmt) if total else _ms(xs, fmt))
        lines.append(f"| {label} | " + " | ".join(cells) + " |")

    lines.append("| Runs (seeds) × repositories | " + " | ".join(
        f"{len(agg[m])} × {agg[m][0]['tasks']} = {sum(r['tasks'] for r in agg[m])} tasks" for m in modes) + " |")
    row("Total tokens, all runs", "total_tokens", ",.0f", total=True)
    row("Tokens per run", "total_tokens", ",.0f")
    row("Tokens per task (repository)", "tokens_per_task", ",.0f")
    row("Model calls per run", "calls", ".1f")
    row("Latency per task, s (wall clock)", "latency_s_per_task", ".1f")
    row("of which model, s", "llm_s_per_task", ".1f")
    row("of which Meko calls, s", "meko_s_per_task", ".1f")
    row("Cost per task, USD (reference price)", "cost_usd_per_task", ".4f")
    row("Cost per run, USD (reference price)", "cost_usd", ".3f")
    row("Quality: problem-site F1", "problem_f1", ".3f")
    row("Problem-site precision", "problem_precision", ".3f")
    row("Problem-site recall", "problem_recall", ".3f")
    row("Decision accuracy (agrees with maintainer)", "decision_accuracy", ".3f")
    row("Repository verdict accuracy", "verdict_accuracy", ".3f")
    row("Scout F1 (download detection)", "scout_f1", ".3f")
    row("Verifier class accuracy", "verifier_accuracy", ".3f")
    row("Maintainer corrections per run", "mistakes", ".1f")
    row("Lessons added per run", "lessons_added", ".1f")
    row("Lessons promoted to collective memory per run", "lessons_promoted", ".1f")
    lines += ["", "Mean ± standard deviation across runs. Each run audits every repository once, in an order "
                  "set by its seed; both modes use the same seeds."]
    if len(modes) == 2:
        b = sum(r["total_tokens"] for r in agg["baseline"])
        k = sum(r["total_tokens"] for r in agg["meko"])
        lines += ["", f"Token reduction with Meko: **{(1 - k / b) * 100:.1f}%** "
                      f"({b:,} → {k:,} tokens over the same tasks)."]
        by = {(r["mode"], r["seed"]): r for r in rows}
        paired = [s for s in seeds if ("baseline", s) in by and ("meko", s) in by]
        if len(paired) > 1:
            red = [(1 - by["meko", s]["total_tokens"] / by["baseline", s]["total_tokens"]) * 100 for s in paired]
            df1 = [by["meko", s]["problem_f1"] - by["baseline", s]["problem_f1"] for s in paired]
            lines += ["", f"Paired by seed ({len(paired)} pairs): reduction {_ms(red, '.1f')}% "
                          f"(range {min(red):.1f}-{max(red):.1f}%); problem-site F1, Meko minus baseline, "
                          f"{st.mean(df1):+.3f} ± {st.stdev(df1):.3f}, Meko equal or higher in {sum(d >= 0 for d in df1)} of {len(paired)} seeds."]
            lines += paired_section(by, paired)
        lines += factor_section(agg)
        lines += quality_section(agg)
        if not run_dirs:
            lines += v2_section(agg, labs, out_p.parent)
    lines.append("")
    sets = [("Seeds 1-3 (first measured set)", [s for s in seeds if s <= 3]),
            (f"Seeds 4-{seeds[-1]} (added later, same code path)", [s for s in seeds if s > 3]),
            (f"All seeds 1-{seeds[-1]}", seeds)]
    if len(modes) == 2 and all(ss for _, ss in sets[:2]):
        lines += ["## By seed set", "", "The first three seeds were the whole measured set at first; they stay "
                  "here so the numbers can be compared.", "",
                  "| Seeds | Runs per mode | Tokens/task baseline | Tokens/task Meko | Reduction | F1 baseline | "
                  "F1 Meko | Decision acc. baseline | Decision acc. Meko | Latency/task s baseline | Latency/task s Meko |",
                  "|---|---|---|---|---|---|---|---|---|---|---|"]
        for label, ss in sets:
            g = {m: [r for r in agg[m] if r["seed"] in ss] for m in modes}
            tb, tk = (sum(r["total_tokens"] for r in g[m]) for m in modes)
            mean = lambda m, key: st.mean(r[key] for r in g[m])
            lines.append(f"| {label} | {len(g['meko'])} | {mean('baseline', 'tokens_per_task'):,.0f} | "
                         f"{mean('meko', 'tokens_per_task'):,.0f} | {(1 - tk / tb) * 100:.1f}% | "
                         f"{mean('baseline', 'problem_f1'):.3f} | {mean('meko', 'problem_f1'):.3f} | "
                         f"{mean('baseline', 'decision_accuracy'):.3f} | {mean('meko', 'decision_accuracy'):.3f} | "
                         f"{mean('baseline', 'latency_s_per_task'):.1f} | {mean('meko', 'latency_s_per_task'):.1f} |")
        lines.append("")
    lines += [
              "## By agent (tokens per run)", "", "| Agent | " + " | ".join(modes) + " |", "|---|" + "---|" * len(modes)]
    for a in ("scout", "verifier", "reviewer", "curator"):
        cells = []
        for m in modes:
            xs = [(r["by_agent"].get(a, {}).get("prompt_tokens", 0) + r["by_agent"].get(a, {}).get(
                "completion_tokens", 0)) for r in agg[m]]
            cells.append(_ms(xs, ",.0f"))
        lines.append(f"| {a} | " + " | ".join(cells) + " |")
    lines += ["", "## Runs", "", "| Run | Mode | Seed | Tasks | Tokens | Problem F1 | Corrections | Latency/task s |",
              "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['run']} | {r['mode']} | {r['seed']} | {r['tasks']} | {r['total_tokens']:,} | "
                     f"{r['problem_f1']:.3f} | {r['mistakes']} | {r['latency_s_per_task']:.1f} |")
    lines += ["", "![Tokens by scale](tokens-by-scale.png)", ""]
    out_p.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines[:40]))
