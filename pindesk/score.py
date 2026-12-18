"""Score runs against the hand labels and write the results table (docs/RESULTS.md, docs/results.json, charts)."""
from __future__ import annotations

import json
import statistics as st
from collections import defaultdict
from pathlib import Path

from . import corpus, llm

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "runs"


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
    sp, sr, sf = _f1(c["scout_tp"], c["scout_fp"], c["scout_fn"])
    pp, pr, pf = _f1(c["prob_tp"], c["prob_fp"], c["prob_fn"])
    return {
        "problem_f1": pf, "problem_precision": pp, "problem_recall": pr,
        "scout_precision": sp, "scout_recall": sr, "scout_f1": sf,
        "verifier_accuracy": c["verify_ok"] / c["verify_n"] if c["verify_n"] else 0.0,
        "decision_accuracy": c["decisions_ok"] / c["candidates"] if c["candidates"] else 0.0,
        "verdict_accuracy": c["verdict_ok"] / c["repos"] if c["repos"] else 0.0,
        "counts": dict(c),
    }


def summarize(run: dict, labs: dict) -> dict:
    t = run["tasks"]
    n = len(t)
    q = quality(t, labs)
    by_agent = defaultdict(lambda: {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0})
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
        "by_agent": dict(by_agent), **{k: v for k, v in q.items() if k != "counts"}, "counts": q["counts"],
        "verifier_calls": [{"task_idx": c["task_idx"], "prompt_tokens": c["prompt_tokens"]}
                           for c in run["calls"] if c["agent"] == "verifier"],
        "per_position": [{"task_idx": x["task_idx"], "total_tokens": x["total_tokens"], "mistakes": x["mistakes"],
                          "wall_ms": x["wall_ms"]} for x in sorted(t, key=lambda x: x["task_idx"])],
    }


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


def main(run_dirs: list[str], out: str) -> None:
    labs = corpus.labels()
    dirs = [Path(d) for d in run_dirs] if run_dirs else sorted(p for p in RUNS.iterdir()
                                                                if (p / "tasks.jsonl").exists())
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
    lines += ["", "Mean ± standard deviation across runs. Each run audits every repository once, in an order "
                  "set by its seed; both modes use the same seeds.", ""]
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
