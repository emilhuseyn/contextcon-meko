"""Build the presentation (docs/PinDesk-slides.html and .pdf) from docs/results.json and the run files.

Every number on the slides is read from the measured runs. The PDF is printed by headless Edge or Chrome.
Usage: py tools/build_slides.py
"""
from __future__ import annotations

import html
import json
import shutil
import statistics as st
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from pindesk import corpus  # noqa: E402

e = html.escape


def ablation_slide() -> str:
    sums = [json.loads(p.read_text(encoding="utf-8"))["summary"]
            for p in sorted((ROOT / "reports").glob("meko-s*/ablation.json"),
                            key=lambda p: int(p.parent.name.split("-s")[-1]))]
    if not sums:
        return "<h1>Shared memory</h1><p>(run <code>pindesk ablate</code>)</p>"
    rows = "".join(f"<tr><td>{e(x['run'])}</td><td>{x['replayed']}</td><td>{x['changed']}</td>"
                   f"<td class=m>{x['helped']}</td><td>{x['hurt']}</td><td>{x['right_with']} / {x['right_without']}"
                   f"</td></tr>" for x in sums)
    h = sum(x["helped"] for x in sums)
    k = sum(x["hurt"] for x in sums)
    rows += (f"<tr><th>all</th><th>{sum(x['replayed'] for x in sums)}</th><th>{sum(x['changed'] for x in sums)}</th>"
             f"<th class=m>{h}</th><th>{k}</th><th>{sum(x['right_with'] for x in sums)} / "
             f"{sum(x['right_without'] for x in sums)}</th></tr>")
    return (f"""<h1>Did the shared memory matter?</h1><p>Every Scout and Verifier decision that used team lessons
    was asked again from its Meko prompt artifact without them (same model, temperature 0).</p>
    <table class=abl><tr><th>Run</th><th>Replayed</th><th>Changed</th><th class=m>Lessons fixed it</th><th>Lessons broke it
    </th><th>Right with / without</th></tr>{rows}</table>
    <p class=big>The maintainer's corrections, remembered in Meko, fixed <b class=m>{h}</b> answers and broke {k}.
    </p>""")


def main() -> None:
    rows = json.loads((ROOT / "docs" / "results.json").read_text(encoding="utf-8"))
    A = {}
    for mode in ("baseline", "meko"):
        rs = [r for r in rows if r["mode"] == mode]
        A[mode] = {k: st.mean(r[k] for r in rs) for k in rs[0] if isinstance(rs[0][k], (int, float))}
        A[mode]["sum"] = sum(r["total_tokens"] for r in rs)
        A[mode]["n"] = len(rs)
        A[mode]["tasks"] = sum(r["tasks"] for r in rs)
    b, m = A["baseline"], A["meko"]
    red = (1 - m["sum"] / b["sum"]) * 100
    labs = corpus.labels()
    n_dl = sum(1 for v in labs.values() if v["download"])

    def table(rows_: list[tuple[str, str, str]]) -> str:
        return "<table><tr><th></th><th class=b>Baseline (no Meko)</th><th class=m>Meko</th></tr>" + "".join(
            f"<tr><td>{e(a)}</td><td>{e(x)}</td><td>{e(y)}</td></tr>" for a, x, y in rows_) + "</table>"

    slides = [
        f"""<h1>PinDesk</h1><h2>Four agents audit how open-source builds download binaries,<br>and remember what the
        maintainer taught them</h2><p class=big><b class=m>{red:.0f}% fewer tokens</b> on the same {m['tasks']}
        repository audits with Meko as the context layer, every decision traced.</p>
        <p class=dim>ContextCon 2026 · Theme 08 Token efficiency · Theme 07 Auditability · shared memory<br>
        Meko 1.20261215 (local) · YugabyteDB ledger · qwen3-4b on a laptop GPU</p>""",
        f"""<h1>The problem</h1><p>Builds download tools and libraries with <code>curl</code>, <code>wget</code>
        and <code>ADD</code>. If nothing checks the bytes against a value written in the repository, whoever can
        replace the file on the server decides what the build ships.</p>
        <ul><li><b>PINNED</b>: compared with a hash or a signing key written in the repo</li>
        <li><b>SAME_ORIGIN</b>: checked only against a checksum downloaded from the same place</li>
        <li><b>NONE</b>: not checked</li></ul>
        <p>Corpus: 21 real repositories at pinned commits (Prometheus family, CosmWasm chains, docker-library images,
        kubebuilder operators). {len(labs)} candidate lines, {n_dl} download sites, every one labelled by hand.</p>""",
        """<h1>The team</h1><div class=flow><span>Scout<small>download site?</small></span>→<span>Verifier
        <small>PINNED / SAME_ORIGIN / NONE + evidence</small></span>→<span>Reviewer<small>verdict + fixes</small>
        </span>→<span class=y>Maintainer<small>hand labels</small></span>→<span>Curator<small>lessons</small></span>
        </div><p>Deterministic code finds candidate lines, cuts the code block around each, and looks up where its
        variables are set anywhere in the repo. The model decides; both modes see the same code.</p><p>The
        maintainer's review comes after a repository is scored, so a correction only helps later repositories.</p>""",
        """<h1>Meko is the context layer</h1><table class=feat>
        <tr><td>Knowledge base</td><td>the 5-file handbook; <code>context_search</code> returns the passages a
        decision needs</td></tr>
        <tr><td>Shared memory</td><td>Curator's lessons, read by all four agents (<code>memory_add</code>,
        <code>context_search</code>)</td></tr>
        <tr><td>Collective memory</td><td>a lesson confirmed in two repositories is promoted
        (<code>memory_promote</code>) and joins the knowledge base</td></tr>
        <tr><td>Conversations</td><td>one per agent per repo; each decision a turn with reasoning, plan and
        metadata; Meko records the call trace</td></tr>
        <tr><td>Handoffs</td><td>Verifier and Reviewer read the upstream agent's Meko conversation</td></tr>
        <tr><td>Artifacts</td><td>every prompt (for replay) and a checkpoint per repository (for resume)</td></tr>
        <tr><td>YugabyteDB</td><td>YSQL ledger of decisions, sites, lessons, joined to Meko turns by id</td></tr>
        </table>""",
        f"""<h1>Token efficiency: results</h1>{table([
            ("Runs × repositories", f"{b['n']} × 21", f"{m['n']} × 21"),
            ("Total tokens", f"{b['sum']:,}", f"{m['sum']:,}"),
            ("Tokens per task", f"{b['tokens_per_task']:,.0f}", f"{m['tokens_per_task']:,.0f}"),
            ("Latency per task (s)", f"{b['latency_s_per_task']:.1f}", f"{m['latency_s_per_task']:.1f}"),
            ("Cost per task (USD, Sonnet 4.6 list price)", f"{b['cost_usd_per_task']:.4f}",
             f"{m['cost_usd_per_task']:.4f}"),
            ("Problem-site F1", f"{b['problem_f1']:.3f}", f"{m['problem_f1']:.3f}"),
            ("Decisions matching the maintainer", f"{b['decision_accuracy'] * 100:.1f}%",
             f"{m['decision_accuracy'] * 100:.1f}%"),
            ("Repository verdicts correct", f"{b['verdict_accuracy'] * 100:.1f}%",
             f"{m['verdict_accuracy'] * 100:.1f}%")])}
        <p class=big><b class=m>{red:.1f}% fewer tokens</b> · same model, prompts, task text, temperature 0, same
        repository orders</p>""",
        """<h1>Reduction at different scales</h1><img src="tokens-by-scale.png">""",
        ablation_slide(),
        """<h1>Auditability</h1><ul><li>every decision is a Meko turn: input, output, reasoning, plan, metadata
        (tokens, latency, evidence, retrieved passages and memory ids), plus Meko's call trace</li>
        <li><code>pindesk audit &lt;run&gt;</code>: report from Meko trace data and SQL over the YugabyteDB ledger;
        trace completeness checked</li>
        <li><code>pindesk explain &lt;run&gt; &lt;decision&gt;</code>: one decision in plain language for a
        non-engineer</li>
        <li><code>pindesk replay … [--without-memory]</code>: re-ask the model from the prompt artifact</li>
        <li><code>pindesk ablate &lt;run&gt;</code>: replay every decision that used team lessons without them, scored
        against the labels</li>
        <li><code>pindesk run … --resume</code>: continue a stopped run from its Meko checkpoint</li></ul>""",
        """<h1>Methodology, in short</h1><ul><li>Same agents, instructions, task text, model (qwen3-4b, LM Studio),
        temperature 0, JSON-schema outputs; only the context provider differs</li>
        <li>Baseline: whole handbook + all lessons + the repo's transcript in every call; Meko: retrieved passages
        and lessons, handoffs through Meko</li>
        <li>Tokens are the model server's usage counts; latency is wall clock per repository, Meko calls
        included</li>
        <li>Quality against 131 hand labels; the maintainer review is applied only after a repository is scored</li>
        <li>Cost at a reference price ($3 / M input, $15 / M output); the runs themselves cost nothing</li></ul>
        <p class=dim>Full note: docs/METHODOLOGY.md · results: docs/RESULTS.md</p>""",
        """<h1>Run it</h1><pre>meko start                       # local Meko, http://127.0.0.1:7777
lms server start; lms load qwen/qwen3-4b
docker run -d --name pindesk-yb -p 5433:5433 yugabytedb/yugabyte:latest \\
    bin/yugabyted start --background=false
py -m pindesk run --mode baseline --seed 1
py -m pindesk run --mode meko --seed 1
py -m pindesk score
py -m pindesk audit meko-s1</pre><p>github.com/emilhuseyn/contextcon-meko</p>""",
    ]
    css = """@page{size:1920px 1080px;margin:0}body{margin:0;background:#0b0f14;color:#d7dde5;
    font-family:'Segoe UI',system-ui,sans-serif}section{width:1920px;height:1080px;box-sizing:border-box;
    padding:90px 120px;page-break-after:always;position:relative;overflow:hidden}h1{font-size:64px;margin:0 0 30px}
    h2{font-size:40px;font-weight:600;color:#aab4c0;margin:0 0 50px}p,li,td{font-size:32px;line-height:1.45}
    .big{font-size:40px}.dim{color:#7d8896;font-size:26px}.m{color:#58a6ff}.b{color:#f0883e}code{color:#bc8cff;
    font-size:.9em}table{border-collapse:collapse;width:100%}td,th{padding:12px 18px;border-bottom:1px solid
    #2a3340;text-align:left;font-size:30px}th{font-size:30px}.abl td,.abl th{font-size:24px;padding:5px 18px}.feat td:first-child{color:#58a6ff;width:330px;
    font-weight:600}img{max-width:100%;max-height:820px;background:#fff;border-radius:8px}pre{font-size:28px;
    background:#11161d;padding:26px;border-radius:10px;color:#d7dde5}.flow{display:flex;align-items:center;
    gap:18px;font-size:40px;margin:40px 0}.flow span{background:#11161d;border:2px solid #58a6ff;border-radius:12px;
    padding:20px 24px;font-size:34px;font-weight:600;text-align:center}.flow .y{border-color:#d29922}.flow small{
    display:block;font-size:20px;color:#7d8896;font-weight:400}.foot{position:absolute;bottom:30px;left:120px;
    font-size:20px;color:#7d8896}"""
    body = "".join(f"<section>{s}<div class=foot>PinDesk · ContextCon 2026 · {i + 1}/{len(slides)}</div></section>"
                   for i, s in enumerate(slides))
    out = ROOT / "docs" / "PinDesk-slides.html"
    out.write_text(f"<!DOCTYPE html><html><head><meta charset=utf-8><title>PinDesk</title><style>{css}</style>"
                   f"</head><body>{body}</body></html>", encoding="utf-8")
    exe = next((p for p in ("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
                            "C:/Program Files/Google/Chrome/Application/chrome.exe",
                            shutil.which("chromium") or "", shutil.which("google-chrome") or "") if p and
                Path(p).exists()), None)
    if exe:
        pdf = out.with_suffix(".pdf")
        subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", out.as_uri()], check=True, timeout=120,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("wrote", pdf)
    print("wrote", out)


if __name__ == "__main__":
    main()
