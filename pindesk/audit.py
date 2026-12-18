"""The audit report, the plain-language "explain this decision" page and decision replay, all built from
what Meko recorded (conversation turns with reasoning, plan, metadata and the call trace; prompt artifacts) and
from the YugabyteDB ledger.
"""
from __future__ import annotations

import html
import json
import re
import time
from pathlib import Path

from . import agents, corpus, ledger, llm
from .meko import Meko

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "reports"

PLAIN = {
    "PINNED": ("Yes, it is checked.",
               "The build compares the downloaded file with a fingerprint (a SHA-256 hash or a signing key) that is "
               "written in the project itself, and stops if they differ. A swapped file would be caught."),
    "SAME_ORIGIN": ("Only weakly.",
                    "The build checks the file against a checksum list that it downloads from the same place as the "
                    "file. Whoever can replace the file can replace the list too, so a swapped file would pass."),
    "NONE": ("No, it is not checked.",
             "The build uses the downloaded file without checking it. If the file on the server were replaced, the "
             "build would use the replacement without noticing."),
}


# ---- reading Meko -------------------------------------------------------------------------------------------
def _datapack(m: Meko, run_id: str) -> str:
    for d in m.rest("GET", "/datapacks"):
        if d["datapack_name"] == f"pindesk-{run_id}":
            return d["datapack_id"]
    raise SystemExit(f"no Meko datapack pindesk-{run_id}: audit and explain need a Meko run")


def turns(m: Meko, dp: str) -> list[dict]:
    """Every turn of every conversation in the run's datapack, with its conversation and call trace."""
    out, off = [], 0
    convs = []
    while True:
        page = m.rest("GET", f"/datapacks/{dp}/conversations?limit=200&offset={off}")
        convs += page["conversations"]
        if not page.get("has_more"):
            break
        off += 200
    for c in convs:
        d = m.rest("GET", f"/datapacks/{dp}/conversations/{c['id']}?limit=500")["conversation"]
        # The REST thread carries the call trace; the MCP view of the same conversation carries each turn's metadata.
        g = m.call("conversation_get", datapack_id=dp, conversation_id=c["id"], agent_id=c["agent_id"],
                   include_messages=True, limit=500)
        meta = {x["message_id"]: x.get("metadata") or {} for x in g.get("messages") or []}
        for t in d.get("thread") or []:
            t["conversation_id"], t["conversation_title"], t["agent_id"] = c["id"], c["title"], c["agent_id"]
            t["metadata"] = meta.get(t["message_id"], {})
            out.append(t)
    return out


def _md(t: dict) -> dict:
    md = t.get("metadata") or {}
    return md if isinstance(md, dict) else {}


def _calls_line(calls: list[dict]) -> str:
    parts = []
    for c in calls or []:
        n = []
        for k, label in (("kb_n", "handbook"), ("memory_n", "memories"), ("conversation_n", "past turns")):
            if c.get(k):
                n.append(f"{c[k]} {label}")
        parts.append(f"{c['tool']} {c['ms']} ms" + (f" ({', '.join(n)})" if n else ""))
    return "; ".join(parts) or "none"


# ---- the audit report ---------------------------------------------------------------------------------------
def report(run_id: str, out: str | None = None) -> Path:
    m = Meko()
    dp = _datapack(m, run_id)
    ts = turns(m, dp)
    by_did = {_md(t).get("decision_id"): t for t in ts if _md(t).get("decision_id")}
    n_calls = sum(len(t.get("calls") or []) for t in ts)
    run_dir = ROOT / "runs" / run_id
    ledger.load_run(run_dir)
    meta = json.loads((run_dir / "meta.json").read_text(encoding="utf-8"))
    q = lambda s: ledger.sql(s.replace(":run", ledger._lit(run_id)))  # noqa: E731

    decided = q("SELECT decision_id, agent FROM decisions WHERE run_id = :run ORDER BY task_idx, decision_id;")
    missing = [d for d, _ in decided if d not in by_did]
    lines = [f"# Audit report: run `{run_id}`", "",
             f"Built on {time.strftime('%Y-%m-%d %H:%M')} from Meko trace data (datapack `pindesk-{run_id}`: "
             f"{len({t['conversation_id'] for t in ts})} conversations, {len(ts)} turns, {n_calls} traced Meko calls) "
             f"and the YugabyteDB ledger (`decisions`, `sites`, `repos`, `lessons`). Model `{meta['model']}`, "
             f"repository order seed {meta['seed']}.", "",
             "## Trace completeness", "",
             f"{len(decided)} decisions in the ledger; {len(decided) - len(missing)} have a Meko turn with reasoning, "
             f"plan, metadata, prompt artifact and call trace; {len(missing)} missing."
             + (f" Missing: {', '.join(missing[:10])}" if missing else ""), "",
             "| Agent | Decisions | Model tokens | Median Meko trace calls per decision |", "|---|---|---|---|"]
    for agent, n, tok in q("SELECT agent, count(*), sum(prompt_tokens + completion_tokens) FROM decisions "
                           "WHERE run_id = :run GROUP BY agent ORDER BY min(task_idx), agent;"):
        ks = sorted(len(by_did[d].get("calls") or []) for d, a in decided if a == agent and d in by_did)
        lines.append(f"| {agent} | {n} | {int(tok):,} | {ks[len(ks) // 2] if ks else 0} |")

    lines += ["", "## Verdicts", "",
              "| # | Repository | Commit | Verdict | Download sites | NONE | SAME_ORIGIN | PINNED | Maintainer's verdict |"
              " Corrections |", "|---|---|---|---|---|---|---|---|---|---|"]
    for row in q("""SELECT r.task_idx, r.repo, r.sha, r.verdict, r.label_verdict, r.corrections,
                    count(*) FILTER (WHERE s.scout_download),
                    count(*) FILTER (WHERE s.final_class = 'NONE'),
                    count(*) FILTER (WHERE s.final_class = 'SAME_ORIGIN'),
                    count(*) FILTER (WHERE s.final_class = 'PINNED')
                    FROM repos r LEFT JOIN sites s ON s.run_id = r.run_id AND s.repo_id = r.repo_id
                    WHERE r.run_id = :run GROUP BY 1,2,3,4,5,6 ORDER BY 1;"""):
        idx, repo, sha, verdict, lab, corr, n, none, same, pinned = row
        mark = "" if verdict == lab else " (differs)"
        lines.append(f"| {int(idx) + 1} | [{repo}](https://github.com/{repo}/tree/{sha}) | `{sha[:7]}` | **{verdict}** "
                     f"| {n} | {none} | {same} | {pinned} | {lab}{mark} | {corr} |")

    lines += ["", "## Findings that need a fix", "",
              "Every download site the team classed NONE or SAME_ORIGIN, with the Verifier's reason, the Reviewer's "
              "fix, the context Meko supplied and the trace of the decision.", ""]
    fixes = {}
    for t in ts:
        md = _md(t)
        if md.get("agent") == "reviewer":
            fixes[md.get("repo_id")] = json.loads(t["output"]).get("fixes", [])
    for row in q("""SELECT repo_id, repo, sha, path, line, line_text, final_class, label_class, correct
                    FROM sites WHERE run_id = :run AND scout_download AND final_class IN ('NONE', 'SAME_ORIGIN')
                    ORDER BY repo_id, path, line;"""):
        rid, repo, sha, path, line, text, cls, lab, ok = row
        did = f"{rid}:verify:{path}:{line}"
        t = by_did.get(did)
        md = _md(t) if t else {}
        out_j = json.loads(t["output"]) if t else {}
        refs = md.get("retrieved") or {}
        lines.append(f"### {repo} `{path}:{line}`: {cls}")
        lines.append("")
        lines.append(f"- Line: [`{text[:150]}`](https://github.com/{repo}/blob/{sha}/{path}#L{line})")
        why = (out_j.get("why") or "").strip().rstrip(".")
        lines.append(f"- Verifier: {why}." + (f" Evidence `{md.get('evidence')}`." if md.get("evidence") else ""))
        rv = _fix_for(fixes.get(rid, []), by_did, rid, path, line)
        if rv:
            head, _, rest = rv.strip().partition("\n")
            lines.append(f"- Fix (Reviewer): {head.strip()}")
            if rest.strip():
                lines += ["", "  ```sh"] + [f"  {x}" for x in rest.strip().splitlines()] + ["  ```", ""]
        lines.append(f"- Maintainer: {'agrees' if ok == 't' else f'disagrees, label {lab}'}")
        if refs:
            lines.append(f"- Context from Meko: {', '.join(dict.fromkeys(refs.get('kb_sections') or [])) or 'no handbook excerpt'}; "
                         f"{len(refs.get('memories') or [])} team lessons")
        if t:
            lines.append(f"- Trace: turn `{t['message_id']}` in conversation `{t['conversation_id']}`; "
                         f"calls: {_calls_line(t.get('calls'))}; prompt artifact `{md.get('prompt_artifact', '')[:16]}`")
            lines.append(f"- Explain: `py -m pindesk explain {run_id} {did}`")
        lines.append("")

    lines += ["## What the team learned", "",
              "Lessons the Curator wrote from the maintainer's corrections, and the later decisions whose Meko search "
              "returned them (as a shared memory, or after promotion as a collective-memory passage). A lesson is "
              "promoted when a second repository teaches it again or confirms it.", "", "| After | Action | Lesson | Returned to later decisions |", "|---|---|---|---|"]
    for rid, idx, action, mid, text in q("SELECT repo_id, task_idx, action, memory_id, text FROM lessons "
                                         "WHERE run_id = :run ORDER BY task_idx;"):
        cond = [f"memories LIKE {ledger._lit('%' + mid + '%')}"] if mid else []
        cond.append(f"kb_sections LIKE {ledger._lit('%collective memory): ' + text[:60].replace('%', '') + '%')}")
        used = q(f"SELECT count(*) FROM decisions WHERE run_id = :run AND task_idx > {int(idx)} "
                 f"AND ({' OR '.join(cond)});")[0][0]
        lines.append(f"| {rid} | {action} | {text[:160].replace('|', '/')} | {used} |")

    lines += context_gaps(m, dp)

    acc = q("""SELECT count(*), count(*) FILTER (WHERE correct) FROM sites WHERE run_id = :run;""")[0]
    lines += ["", "## Agreement with the maintainer", "",
              f"{acc[1]} of {acc[0]} candidate lines decided as the maintainer's labels say "
              f"({int(acc[1]) / max(1, int(acc[0])) * 100:.1f}%). Labels: `corpus/labels.csv`.", ""]
    path = Path(out) if out else REPORTS / run_id / "AUDIT.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {path} ({len(decided)} decisions, {len(missing)} without a trace)")
    return path


def context_gaps(m: Meko, dp: str, top: int = 5) -> list[str]:
    g = m.rest("GET", f"/datapacks/{dp}/questions")
    qs, opened = g.get("questions") or [], g.get("open") or {}
    lines = ["", "## Context Gaps (from Meko)", "",
             f"Meko grades every search and lists the ones it answered poorly (`/datapacks/:id/questions`, the "
             f"Context Gaps page of its web UI). This run made {g.get('searches', '?')} searches; "
             f"{g['counts']['open']} questions are open: {opened.get('weak', 0)} weak (low best score) and "
             f"{opened.get('empty', 0)} empty (nothing found). None were taught or dismissed: the pipeline does "
             f"not answer gaps itself, a maintainer would teach them in Meko's UI.", ""]
    if not qs:
        return lines
    by: dict[str, list[int]] = {}
    for x in qs:
        for a in x.get("agents") or ["?"]:
            by.setdefault(a, [0, 0])[0 if x["quality"] == "weak" else 1] += 1
    lines += [f"By agent, over the {len(qs)} questions Meko lists first:", "", "| Agent | Weak | Empty |",
              "|---|---|---|"] + [f"| {a} | {w} | {e} |" for a, (w, e) in sorted(by.items(), key=lambda kv: -sum(kv[1]))]
    lines += ["", f"The {top} asked most often:", "", "| Agent | Asks | Best score | Search |", "|---|---|---|---|"]
    for x in sorted(qs, key=lambda x: (-x.get("asks", 0), x.get("top_score") or 0))[:top]:
        lines.append(f"| {', '.join(x.get('agents') or [])} | {x.get('asks', 0)} | {x.get('top_score') or 0:.2f} | "
                     f"{x['query'].strip()[:110].replace('|', '/')} |")
    return lines


def _fix_for(fixes: list[dict], by_did: dict, rid: str, path: str, line: int) -> str:
    """The Reviewer saw the findings as S1..Sn, in the order the Verifier recorded them."""
    sid = None
    order = [d for d in by_did if d.startswith(f"{rid}:verify:")]
    order.sort(key=lambda d: by_did[d]["started_at"])
    key = f"{rid}:verify:{path}:{line}"
    if key in order:
        sid = f"S{order.index(key) + 1}"
    for f in fixes:
        if f.get("id") == sid:
            return f.get("fix", "")
    return ""


# ---- explain one decision -----------------------------------------------------------------------------------
def _decision(m: Meko, run_id: str, did: str) -> tuple[str, dict, dict]:
    dp = _datapack(m, run_id)
    for c in (ROOT / "runs" / run_id / "calls.jsonl").read_text(encoding="utf-8").splitlines():
        row = json.loads(c)
        if row["decision_id"] == did:
            tr = row.get("trace") or {}
            d = m.rest("GET", f"/datapacks/{dp}/conversations/{tr['conversation_id']}?limit=500")["conversation"]
            g = m.call("conversation_get", datapack_id=dp, conversation_id=tr["conversation_id"],
                       agent_id=row["agent"], include_messages=True, limit=500)
            meta = {x["message_id"]: x.get("metadata") or {} for x in g.get("messages") or []}
            for t in d.get("thread") or []:
                if t["message_id"] == tr["message_id"]:
                    t["conversation_id"], t["metadata"] = tr["conversation_id"], meta.get(t["message_id"], {})
                    return dp, t, row
    raise SystemExit(f"decision {did} not found in run {run_id}")


def _section_of(text: str, head: str) -> str:
    m = re.search(rf"^## {re.escape(head)}[^\n]*\n(.*?)(?=^## |\nAnswer with one JSON object only\.)", text,
                  flags=re.S | re.M)
    return m.group(1).strip() if m else ""


def explain(run_id: str, did: str, out: str | None = None) -> Path:
    m = Meko()
    dp, t, row = _decision(m, run_id, did)
    md = _md(t)
    agent = md.get("agent") or row["agent"]
    prompt = json.loads(m.get_artifact(dp, t["conversation_id"], agent, md["prompt_artifact"]))
    out_j = json.loads(t["output"])
    repo = {r.id: r for r in corpus.repos()}[md["repo_id"]]
    lab = corpus.labels()
    lessons = [x[2:] for x in _section_of(prompt["system"], "Team lessons").splitlines() if x.startswith("- ")]
    sections = (md.get("retrieved") or {}).get("kb_sections") or []
    code = re.search(r"```\n(.*?)\n```", prompt["user"], flags=re.S)
    e = html.escape

    if agent == "verifier":
        path, line, cls = md["path"], int(md["line"]), md["class"]
        label = lab.get(f"{repo.id}|{path}|{line}") or {}
        short, long_ = PLAIN[cls]
        what = (f"When <b>{e(repo.repo)}</b> builds, line {line} of <code>{e(path)}</code> downloads a file from the "
                f"internet. Does the build check that it got the right file?")
        verdict = f"<b>{e(short)}</b> {e(long_)}"
        agreed = label.get("verify") == cls
        maint = ("The maintainer's review agrees." if agreed else
                 f"The maintainer's review disagrees: the right answer is {e(label.get('verify') or 'not a download')}"
                 f" ({e(label.get('note', ''))}).")
        link = repo.url(path, line)
    elif agent == "scout":
        path = did.split(":", 2)[2]
        what = e(t.get("input") or "")
        verdict = e(out_j.get("why") or t.get("reasoning") or "")
        ids = dict(re.findall(r"^(C\d+): line (\d+):", prompt["user"], flags=re.M))
        said = {int(ids[x["id"]]): bool(x.get("download")) for x in out_j.get("sites", []) if x.get("id") in ids}
        ok = [ln for ln, d in said.items() if (lab.get(f"{repo.id}|{path}|{ln}") or {}).get("download") == d]
        bad = sorted(set(said) - set(ok))
        maint = (f"The maintainer's labels agree on {len(ok)} of {len(said)} candidate lines"
                 + (f"; they disagree on line {', '.join(map(str, bad))}." if bad else "."))
        link = repo.url(path)
    elif agent == "reviewer":
        what = e(t.get("input") or "")
        verdict = e(t.get("reasoning") or "")
        rows = [v for k, v in lab.items() if k.startswith(f"{repo.id}|") and v["download"]]
        right = "NO_DOWNLOADS" if not rows else "PASS" if all(v["verify"] == "PINNED" for v in rows) else "FAIL"
        got = md.get("verdict") or out_j.get("verdict")
        maint = (f"The verdict is {e(str(got))}; from the maintainer's labels it is {right}: "
                 + ("agrees." if got == right else "disagrees."))
        link = f"https://github.com/{repo.repo}/tree/{repo.sha}"
    else:
        what = e(t.get("input") or "")
        verdict = e(t.get("reasoning") or "")
        maint = ("The Curator does not decide about code: it turns the maintainer's corrections into lessons, and "
                 "the next repositories show whether they help (see the audit report).")
        link = f"https://github.com/{repo.repo}/tree/{repo.sha}"
    calls = t.get("calls") or []
    steps, searched = [], False
    for c in calls:
        if c["tool"] == "context_search":
            if c.get("kb_n") or not c.get("memory_n"):
                steps.append(f"Searched the handbook in Meko ({c['ms']} ms): {c.get('kb_n', 0)} passages matched.")
            else:
                steps.append(f"Searched the team's shared memory in Meko ({c['ms']} ms): {c.get('memory_n', 0)} "
                             "lessons matched.")
            searched = True
        elif c["tool"] == "artifact_put":
            steps.append(f"Saved the exact prompt in Meko as an artifact (<code>{e(md['prompt_artifact'][:12])}</code>), "
                         "so the decision can be replayed.")
        elif c["tool"] == "memory_search":
            steps.append(f"Searched the team's shared memory for similar lessons ({c['ms']} ms)." if not any(
                "similar lessons" in x for x in steps) else
                f"Checked whether the new lesson is already in shared memory ({c['ms']} ms).")
        elif c["tool"] == "memory_add":
            steps.append(f"Added a new lesson to the team's shared memory in Meko ({c['ms']} ms).")
        elif c["tool"] == "memory_promote":
            steps.append(f"Promoted a lesson confirmed by another repository to collective memory ({c['ms']} ms).")
        else:
            steps.append(f"{e(c['tool'])} ({c['ms']} ms)")
    at = max((i + 1 for i, c in enumerate(calls) if c["tool"] == "context_search"), default=0)
    if agent == "curator" and calls and calls[0]["tool"] == "memory_search":
        at = 1
    model_step = (f"Asked the model <code>{e(md.get('model', ''))}</code> "
                  f"({md.get('prompt_tokens', 0):,} tokens in, {md.get('completion_tokens', 0)} out, "
                  f"{md.get('latency_ms', 0) / 1000:.1f} s; "
                  f"${(md.get('prompt_tokens', 0) * llm.PRICE_IN + md.get('completion_tokens', 0) * llm.PRICE_OUT) / 1e6:.4f} "
                  f"at the Claude Sonnet 4.6 list price). The token counts are stored in this turn's Meko metadata.")
    if searched:
        steps.insert(at, f"Gave the agent the best {len(sections)} handbook passages and {len(lessons)} lessons.")
        at += 1
    steps.insert(at, model_step)
    steps.append(f"Recorded the decision as turn <code>{e(t['message_id'][:12])}</code> in the {e(agent)}'s Meko "
                 f"conversation, with its reasoning and plan.")
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Why PinDesk decided: {e(did)}</title>
<style>
body{{font:16px/1.55 system-ui,-apple-system,Segoe UI,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;
color:#1f2328}} h1{{font-size:24px;margin:0 0 6px}} .sub{{color:#59636e;margin:0 0 28px}}
h2{{font-size:15px;text-transform:uppercase;letter-spacing:.04em;color:#59636e;margin:30px 0 8px}}
.answer{{font-size:18px;padding:14px 18px;border-radius:8px;background:#f6f8fa;border-left:5px solid
{'#1a7f37' if md.get('class') == 'PINNED' else '#cf222e' if md.get('class') == 'NONE' else '#9a6700'}}}
pre{{background:#f6f8fa;padding:12px;border-radius:6px;overflow-x:auto;font-size:12.5px;line-height:1.45}}
li{{margin:4px 0}} code{{font-size:13px}} .muted{{color:#59636e;font-size:13px}}
</style></head><body>
<h1>Why did PinDesk decide this?</h1>
<p class="sub">Run <code>{e(run_id)}</code> · decision <code>{e(did)}</code> · {e(agent)} agent</p>
<h2>The question</h2><p>{what}</p>
<h2>The answer</h2><div class="answer">{verdict}</div>
<p>The agent's own words: “{e(out_j.get('why', '') or t.get('reasoning', ''))}”</p>
{f'<p>Evidence line: <code>{e(md.get("evidence", ""))}</code></p>' if md.get('evidence') else ''}
<h2>Was it right?</h2><p>{maint}</p>
<h2>What the agent looked at</h2>
<pre>{_mark(e(code.group(1) if code else prompt['user'][:2500]), md.get('line'))}</pre>
<p class="muted">Source: <a href="{e(link)}">{e(link)}</a></p>
<h2>What it knew from the team (Meko)</h2>
<ul>{''.join(f'<li>Collective memory: {e(s.split(": ", 1)[1])}</li>' if s.startswith('team lesson') else f'<li>Handbook: {e(s)}</li>' for s in dict.fromkeys(sections)) or '<li>No handbook passage</li>'}
{''.join(f'<li>Lesson: {e(x[:300])}</li>' for x in lessons if x and not x.startswith('(none'))}</ul>
<h2>What happened, step by step</h2><ol>{''.join(f'<li>{s}</li>' for s in steps)}</ol>
<p class="muted">Plan recorded with the decision: {e(' → '.join(t.get('plan') or []))}</p>
<p class="muted">Replay it: <code>py -m pindesk replay {e(run_id)} {e(did)}</code> (add
<code>--without-memory</code> to see the answer without the team's lessons).</p>
</body></html>"""
    path = Path(out) if out else REPORTS / run_id / "explain" / (re.sub(r"[^\w.-]+", "_", did) + ".html")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(doc, encoding="utf-8")
    print(f"wrote {path}")
    return path


def _mark(code: str, line) -> str:
    if not line:
        return code
    return re.sub(rf"^(\s*{int(line)}\|.*)$", r'<mark style="background:#fff8c5">\1</mark>', code, count=1,
                  flags=re.M)


# ---- replay -------------------------------------------------------------------------------------------------
def _say(core, agent: str) -> str:
    if agent == "scout":
        return "download sites at lines " + ", ".join(map(str, core)) if core else "no download sites"
    if agent == "verifier":
        return f"class {core}"
    if agent == "reviewer":
        return f"verdict {core}"
    return core[:100]


def replay(run_id: str, did: str, without_memory: bool = False, as_json: bool = False) -> dict:
    m = Meko()
    dp, t, row = _decision(m, run_id, did)
    md = _md(t)
    agent = md.get("agent") or row["agent"]
    prompt = json.loads(m.get_artifact(dp, t["conversation_id"], agent, md["prompt_artifact"]))
    system = prompt["system"]
    if without_memory:
        system = re.sub(r"## Team lessons[^\n]*\n.*?(?=\n## |\n\nAnswer with one JSON object only\.)", "", system,
                        flags=re.S)
    call = llm.chat(system, prompt["user"], agents.SCHEMA[agent], agents.MAX_TOKENS[agent], agent)
    before = json.loads(t["output"])
    res = {"decision_id": did, "without_memory": without_memory, "recorded": before, "replayed": call.output,
           "prompt_tokens": call.prompt_tokens,
           "same": _core(before, agent, prompt["user"]) == _core(call.output, agent, prompt["user"])}
    conv = m.conversation(dp, "auditor", f"{run_id}:replays", f"Replays of run {run_id}",
                          {"run": run_id, "stage": "auditor"}, run_id)
    m.turn(dp, conv, "auditor", f"Replay {did}" + (" without the team's lessons" if without_memory else ""),
           json.dumps(call.output, ensure_ascii=False),
           "same answer as recorded" if res["same"] else "answer differs from the recorded one",
           ["read the prompt artifact " + md["prompt_artifact"][:12],
            "drop the team lessons" if without_memory else "keep the prompt as recorded", "ask the same model"],
           {"replay_of": did, "original_message_id": t["message_id"], "without_memory": without_memory,
            "same": res["same"], "prompt_tokens": call.prompt_tokens},
           f"{run_id}:replay:{did}:{int(without_memory)}:{int(time.time())}")
    if as_json:
        print(json.dumps(res, indent=1, ensure_ascii=False))
        return res
    lessons = [x[2:] for x in _section_of(prompt["system"], "Team lessons").splitlines() if x.startswith("- ")]
    print(f"decision     {did}")
    print(f"recorded as  turn {t['message_id'][:12]} in the {agent}'s Meko conversation; "
          f"prompt artifact {md['prompt_artifact'][:12]}")
    if without_memory:
        print(f"prompt       {call.prompt_tokens:,} tokens, the recorded prompt minus {len(lessons)} team lessons:")
        for x in lessons:
            print(f"               - {x[:110]}")
    else:
        print(f"prompt       {call.prompt_tokens:,} tokens, exactly as recorded")
    print(f"recorded     {_say(_core(before, agent, prompt['user']), agent)}")
    print(f"replayed     {_say(_core(call.output, agent, prompt['user']), agent)}")
    print(f"result       {'same answer' if res['same'] else 'DIFFERENT answer'}; logged as an auditor turn in Meko")
    return res


def _core(o: dict, agent: str, user: str = ""):
    if agent == "verifier":
        return o.get("class")
    if agent == "scout":
        if o.get("downloads") is not None:
            return sorted(int(x["line"]) for x in o["downloads"])
        lines = dict(re.findall(r"^(C\d+): line (\d+):", user, flags=re.M))
        return sorted(int(lines[s["id"]]) for s in o.get("sites", []) if s.get("download") and s.get("id") in lines)
    if agent == "reviewer":
        return o.get("verdict")
    return json.dumps(o, sort_keys=True)


# ---- what did the lessons change? ---------------------------------------------------------------------------
def _right(agent: str, did: str, core, lab: dict):
    if agent == "verifier":
        rid, _, path, line = did.split(":", 3)
        return core == ((lab.get(f"{rid}|{path}|{line}") or {}).get("verify") or None)
    rid, _, path = did.split(":", 2)
    return core == sorted(int(k.split("|")[2]) for k, v in lab.items()
                          if k.startswith(f"{rid}|{path}|") and v["download"])


def ablate(run_id: str) -> Path:
    """Replay every Scout and Verifier decision that had team lessons in its prompt, without them, and compare."""
    m = Meko()
    lab = corpus.labels()
    rows = [json.loads(x) for x in (ROOT / "runs" / run_id / "calls.jsonl").read_text(encoding="utf-8").splitlines()]
    res = []
    for r in rows:
        if r["agent"] not in ("scout", "verifier"):
            continue
        did = r["decision_id"]
        dp, t, _ = _decision(m, run_id, did)
        md = _md(t)
        prompt = json.loads(m.get_artifact(dp, t["conversation_id"], r["agent"], md["prompt_artifact"]))
        lessons = [x[2:] for x in _section_of(prompt["system"], "Team lessons").splitlines() if x.startswith("- ")]
        if not lessons:
            continue
        system = re.sub(r"## Team lessons[^\n]*\n.*?(?=\n## |\n\nAnswer with one JSON object only\.)", "",
                        prompt["system"], flags=re.S)
        call = llm.chat(system, prompt["user"], agents.SCHEMA[r["agent"]], agents.MAX_TOKENS[r["agent"]], r["agent"])
        with_ = _core(json.loads(t["output"]), r["agent"], prompt["user"])
        without = _core(call.output, r["agent"], prompt["user"])
        res.append({"decision_id": did, "agent": r["agent"], "task_idx": r.get("task_idx"), "with": with_,
                    "without": without, "right_with": _right(r["agent"], did, with_, lab),
                    "right_without": _right(r["agent"], did, without, lab), "lessons": lessons,
                    "prompt_tokens_with": md.get("prompt_tokens"), "prompt_tokens_without": call.prompt_tokens,
                    "message_id": t["message_id"]})
        print(f"{did}: {'same' if with_ == without else 'CHANGED'}", flush=True)
    changed = [x for x in res if x["with"] != x["without"]]
    helped = [x for x in changed if x["right_with"] and not x["right_without"]]
    hurt = [x for x in changed if x["right_without"] and not x["right_with"]]
    cost = sum(x["prompt_tokens_with"] - x["prompt_tokens_without"] for x in res)
    summary = {"run": run_id, "replayed": len(res), "changed": len(changed), "helped": len(helped),
               "hurt": len(hurt), "neither": len(changed) - len(helped) - len(hurt),
               "right_with": sum(x["right_with"] for x in res), "right_without": sum(x["right_without"] for x in res),
               "lesson_tokens": cost}
    out_dir = REPORTS / run_id
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "ablation.json").write_text(json.dumps({"summary": summary, "decisions": res}, indent=1,
                                                      ensure_ascii=False), encoding="utf-8")
    fmt = lambda v: "not a download" if v is None else ", ".join(map(str, v)) if isinstance(v, list) else str(v)  # noqa
    lines = [f"# What the team's lessons changed: run `{run_id}`", "",
             f"Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory "
             f"({len(res)} decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the "
             "lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.", "",
             "| | Decisions |", "|---|---|",
             f"| Replayed without lessons | {len(res)} |",
             f"| Answer changed | {len(changed)} |",
             f"| Lessons made it right (wrong without them) | {len(helped)} |",
             f"| Lessons made it wrong (right without them) | {len(hurt)} |",
             f"| Changed, wrong both ways | {summary['neither']} |",
             f"| Right with lessons / without | {summary['right_with']} / {summary['right_without']} |",
             f"| Prompt tokens the lessons cost, in total | {cost:,} |", "",
             "## Decisions the lessons changed", "",
             "| Decision | With lessons | Without | Right answer | Lessons in the prompt |", "|---|---|---|---|---|"]
    for x in changed:
        rid = x["decision_id"].split(":")[0]
        if x["agent"] == "verifier":
            _, _, path, line = x["decision_id"].split(":", 3)
            right = (lab.get(f"{rid}|{path}|{line}") or {}).get("verify") or "not a download"
        else:
            path = x["decision_id"].split(":", 2)[2]
            right = fmt(sorted(int(k.split("|")[2]) for k, v in lab.items()
                               if k.startswith(f"{rid}|{path}|") and v["download"]))
        mark = " ✓" if x["right_with"] else ""
        mark2 = " ✓" if x["right_without"] else ""
        ls = "<br>".join(e[:90].replace("|", "/") for e in x["lessons"])
        lines.append(f"| `{x['decision_id']}` | {fmt(x['with'])}{mark} | {fmt(x['without'])}{mark2} | {right} | {ls} |")
    lines += ["", "Scout answers list the candidate lines it called download sites. ✓ marks agreement with the "
              "maintainer's labels. Reproduce: `py -m pindesk ablate " + run_id + "`.", ""]
    path = out_dir / "ABLATION.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    dp = _datapack(m, run_id)
    conv = m.conversation(dp, "auditor", f"{run_id}:replays", f"Replays of run {run_id}",
                          {"run": run_id, "stage": "auditor"}, run_id)
    h = m.put_artifact(dp, conv, "auditor", f"ablation-{run_id}.json",
                       json.dumps({"summary": summary, "decisions": res}, ensure_ascii=False).encode(),
                       "application/json")
    m.turn(dp, conv, "auditor", f"Replay every decision of {run_id} that used team lessons, without them",
           json.dumps(summary), f"lessons changed {len(changed)} of {len(res)} answers: {len(helped)} for the better, "
           f"{len(hurt)} for the worse", ["read each prompt artifact", "drop the team lessons", "ask the same model",
                                          "compare with the recorded answer and the labels"],
           {"ablation": summary, "artifact": h}, f"{run_id}:ablation:{int(time.time())}")
    print(json.dumps(summary))
    return path
