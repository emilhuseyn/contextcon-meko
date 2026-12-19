"""Build the static demo site (site/) from the measured runs: results, the audit report, explain pages, slides.

Usage: py tools/build_site.py meko-s1      (run `pindesk score`, `pindesk audit` and `pindesk explain` first)
"""
from __future__ import annotations

import html
import json
import re
import shutil
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
e = html.escape


def inline(s: str) -> str:
    s = e(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


def md_to_html(md: str) -> str:
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            body = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                body.append(lines[i].strip())
                i += 1
            out.append("<pre><code>" + e("\n".join(body)) + "</code></pre>")
        elif ln.startswith("#"):
            n = len(ln) - len(ln.lstrip("#"))
            out.append(f"<h{n}>{inline(ln[n:].strip())}</h{n}>")
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                if not re.match(r"^\|[-| ]+\|$", lines[i]):
                    rows.append([c.strip() for c in lines[i].strip("|").split("|")])
                i += 1
            out.append("<table>" + "".join(
                "<tr>" + "".join(f"<{'th' if k == 0 else 'td'}>{inline(c)}</{'th' if k == 0 else 'td'}>" for c in r)
                + "</tr>" for k, r in enumerate(rows)) + "</table>")
            continue
        elif ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif ln.startswith("!["):
            m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", ln)
            if m:
                out.append(f'<img alt="{e(m.group(1))}" src="{e(m.group(2))}">')
        elif ln.strip():
            out.append(f"<p>{inline(ln)}</p>")
        i += 1
    return "\n".join(out)


CSS = """body{font:16px/1.55 system-ui,-apple-system,Segoe UI,sans-serif;max-width:1100px;margin:32px auto;
padding:0 20px;color:#1f2328}h1{font-size:30px}h2{margin-top:36px;border-bottom:1px solid #d1d9e0;padding-bottom:6px}
table{border-collapse:collapse;margin:12px 0;font-size:14px}td,th{border:1px solid #d1d9e0;padding:6px 10px;
text-align:left;vertical-align:top}th{background:#f6f8fa}code{font-size:13px;background:#f6f8fa;padding:1px 4px;
border-radius:4px}pre{background:#f6f8fa;padding:10px;border-radius:6px;overflow-x:auto}img{max-width:100%}.big{font-size:22px}.m{color:#0969da}.cards{display:flex;gap:14px;
flex-wrap:wrap}.card{border:1px solid #d1d9e0;border-radius:8px;padding:14px 18px;min-width:200px}
.card b{display:block;font-size:26px}"""


def page(title: str, body: str) -> str:
    return (f"<!DOCTYPE html><html lang=en><head><meta charset=utf-8><meta name=viewport "
            f"content='width=device-width, initial-scale=1'><title>{e(title)}</title><style>{CSS}</style></head>"
            f"<body>{body}</body></html>")


def main(run_id: str) -> None:
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "explain").mkdir(parents=True)
    rows = json.loads((ROOT / "docs" / "results.json").read_text(encoding="utf-8"))
    agg = {m: [r for r in rows if r["mode"] == m] for m in ("baseline", "meko")}
    tot = {m: sum(r["total_tokens"] for r in agg[m]) for m in agg}
    red = (1 - tot["meko"] / tot["baseline"]) * 100
    mean = lambda m, k: st.mean(r[k] for r in agg[m])  # noqa: E731
    shutil.copy(ROOT / "docs" / "tokens-by-scale.png", SITE / "tokens-by-scale.png")
    for f in ("PinDesk-slides.pdf", "frontier.png"):
        if (ROOT / "docs" / f).exists():
            shutil.copy(ROOT / "docs" / f, SITE / f)
    results_md = (ROOT / "docs" / "RESULTS.md").read_text(encoding="utf-8")
    (SITE / "results.html").write_text(page("PinDesk results", md_to_html(results_md)), encoding="utf-8")
    audit_md = (ROOT / "reports" / run_id / "AUDIT.md").read_text(encoding="utf-8")
    audit_md = re.sub(r"`py -m pindesk explain \S+ ([^`]+)`",
                      lambda m: f"[explain page](explain/{re.sub(r'[^\w.-]+', '_', m.group(1))}.html)"
                      if (ROOT / "reports" / run_id / "explain" /
                          (re.sub(r"[^\w.-]+", "_", m.group(1)) + ".html")).exists() else f"`{m.group(0)[1:-1]}`",
                      audit_md)
    (SITE / "audit.html").write_text(page(f"PinDesk audit report {run_id}", md_to_html(audit_md)), encoding="utf-8")
    abl = ROOT / "reports" / run_id / "ABLATION.md"
    if abl.exists():
        (SITE / "ablation.html").write_text(page(f"PinDesk lessons replay {run_id}",
                                                 md_to_html(abl.read_text(encoding="utf-8"))), encoding="utf-8")
    mem = ROOT / "docs" / "MEMORY.md"
    if mem.exists():
        (SITE / "memory.html").write_text(page("PinDesk shared memory", md_to_html(mem.read_text(encoding="utf-8"))),
                                          encoding="utf-8")
    explains = sorted((ROOT / "reports" / run_id / "explain").glob("*.html"))
    for p in explains:
        shutil.copy(p, SITE / "explain" / p.name)
    cards = "".join(f"<div class=card>{e(k)}<b>{v}</b></div>" for k, v in [
        ("Fewer tokens with Meko (Meko says up to 15x)", f"{100 / (100 - red):.2f}x · {red:.1f}%"),
        ("Tokens per task", f"{mean('baseline', 'tokens_per_task'):,.0f} → {mean('meko', 'tokens_per_task'):,.0f}"),
        ("Problem-site F1", f"{mean('baseline', 'problem_f1'):.3f} → {mean('meko', 'problem_f1'):.3f}"),
        ("Runs × tasks per mode", f"{len(agg['meko'])} × 21")])
    body = f"""<h1>PinDesk</h1><p class=big>Four agents audit how open-source builds download binaries, and remember
    what the maintainer taught them. <b class=m>Meko</b> is the context layer: knowledge base, shared and collective
    memory, conversations with decision traces, artifacts. A YugabyteDB ledger holds every decision.</p>
    <div class=cards>{cards}</div>
    <h2>Look at the output</h2><ul>
    <li><a href="results.html">Results table and methodology numbers</a> (baseline vs Meko, {len(agg['meko'])} runs each, every run covers all 21 repositories): the factor by scale, Meko's own counter, paired 95% intervals and where quality dropped, and a post-hoc Meko v2 that tried to close the quality gap and widened it</li>
    <li><a href="audit.html">Audit report for run {e(run_id)}</a>, built from Meko trace data and the YugabyteDB
    ledger</li>
    <li><a href="memory.html">Shared memory across all runs</a>: how lessons are written, shared, promoted to
    collective memory, and what they changed in every Meko run (each decision that used a lesson replayed
    without it)</li>
    <li><a href="ablation.html">The same replay, decision by decision, for run {e(run_id)}</a></li>
    <li>Explain this decision (plain language, one page each):<ul>
    {''.join(f'<li><a href="explain/{e(p.name)}">{e(p.stem.replace("_", " "))}</a></li>' for p in explains)}
    </ul></li>
    <li><a href="PinDesk-slides.pdf">Slides (PDF)</a></li>
    <li>Source, setup and architecture: <a href="https://github.com/emilhuseyn/contextcon-meko">
    github.com/emilhuseyn/contextcon-meko</a></li></ul>
    <h2>Tokens by scale</h2><img src="tokens-by-scale.png" alt="Cumulative tokens by repositories audited">
    {'<h2>Tokens against quality</h2><img src="frontier.png" alt="Tokens per task against F1 and decision accuracy, one dot per run">' if (ROOT / "docs" / "frontier.png").exists() else ''}
    <p>Everything here was generated from the measured runs in the repository's <code>runs/</code> folder.</p>"""
    (SITE / "index.html").write_text(page("PinDesk", body), encoding="utf-8")
    print("wrote", SITE, len(explains), "explain pages")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "meko-s1")
