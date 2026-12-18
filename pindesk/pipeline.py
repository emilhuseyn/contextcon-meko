"""One run: every repository in the corpus, in a seeded order, through Scout, Verifier, Reviewer and Curator.

A run writes runs/<run_id>/meta.json, calls.jsonl (one row per model call), tasks.jsonl (one row per repository)
and checkpoint.json. The same code runs both modes; only the context provider differs.
"""
from __future__ import annotations

import json
import random
import re
import time
from pathlib import Path

from . import agents, corpus, llm, sites
from .context import Baseline, MekoMode

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "runs"
DECISION_WORDS = re.compile(r"\s*[(,:;-]*\s*(?:(?:is\s+)?(?:not\s+)?a\s+download\s+site|class\s+(?:PINNED|SAME_ORIGIN|NONE)"
                            r"|\(?verification material\)?).*$", re.I)
SCOUT_Q = ("Which lines are download sites, and which are not (package installs, checksum or signature fetches, "
           "metadata lookups, health checks, function calls)? ")
VERIFY_Q = ("Is the downloaded file checked against a pinned hash, a signature with a pinned key, a checksum from the "
            "same release, or not at all? ")
# v2 (post-hoc): v1's question names the checked classes and only "not at all" for NONE; v2 names the shapes of all
# three classes. (It still does not rank the "NONE: common shapes" passage, so v2 also pins that passage.)
VERIFY_Q2 = ("Which class fits: PINNED (compared with a hash or a key written in the repository), SAME_ORIGIN (the "
             "expected checksum is downloaded from the same release), or NONE (no check at all: a script piped into "
             "sh, an archive piped into tar, ADD without --checksum, a tool downloaded and made executable)? ")
CHECK_WORDS = re.compile(r"sha256|sha512|shasum|sha1sum|checksum|gpg|cosign|verify|--checksum|signature", re.I)


def order(seed: int, ids: list[str]) -> list[str]:
    ids = list(ids)
    random.Random(seed).shuffle(ids)
    return ids


def _groups(text: str, cands: list[sites.Candidate]) -> list[tuple[int, int, list[sites.Candidate]]]:
    out: list[list] = []
    for c in cands:
        if out and out[-1][0] <= c.line <= out[-1][1]:
            out[-1][2].append(c)
            continue
        first, last, _ = sites.block(text, c.line)
        if out and first <= out[-1][1]:
            out[-1][1] = max(out[-1][1], last)
            out[-1][2].append(c)
        else:
            out.append([first, last, [c]])
    return [(a, b, cs) for a, b, cs in out]


def _evidence(repo: corpus.Repo, site_path: str, ev: str) -> tuple[str, str]:
    m = re.search(r"([\w./-]+):(\d+)", ev or "") or re.search(r"(?:line\s*)?(\d+)", ev or "")
    if not m:
        return "", ""
    if m.lastindex == 2:
        path, line = m.group(1), int(m.group(2))
        path = next((p for p in repo.files if p == path or p.endswith("/" + path) or path.endswith(p)), site_path)
    else:
        path, line = site_path, int(m.group(1))
    lines = repo.texts.get(path, "").splitlines()
    if not 1 <= line <= len(lines):
        return f"{path}:{line}", ""
    return f"{path}:{line}", lines[line - 1].strip()[:200]


def versions() -> dict:
    """What the run used, best effort: Python, the Meko CLI and the model as the model server describes it."""
    import platform
    import shlex
    import subprocess
    import urllib.request
    out = {"python": platform.python_version()}
    for cmd in ("meko --version", "wsl -e bash -lc '$HOME/.local/bin/meko --version'"):
        try:
            r = subprocess.run(shlex.split(cmd), capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL)
        except (OSError, subprocess.SubprocessError):
            continue
        if r.returncode == 0 and r.stdout.strip():
            out["meko"] = r.stdout.strip().splitlines()[0]
            break
    try:
        url = llm.BASE_URL.rsplit("/v1", 1)[0] + "/api/v0/models/" + llm.MODEL
        with urllib.request.urlopen(url, timeout=5) as r:
            out["model"] = json.loads(r.read())
    except (OSError, ValueError):
        pass
    return out


class Run:
    def __init__(self, mode: str, seed: int, run_id: str | None = None, repo_ids: list[str] | None = None,
                 out_dir: Path = RUNS):
        self.mode, self.seed = mode, seed
        self.run_id = run_id or f"{mode}-s{seed}-{time.strftime('%Y%m%d-%H%M%S')}"
        self.dir = out_dir / self.run_id
        self.dir.mkdir(parents=True, exist_ok=True)
        self.prov = MekoMode(self.run_id, v2=mode == "meko-v2") if mode.startswith("meko") else Baseline(self.run_id)
        self.repos = {r.id: r for r in corpus.repos()}
        ids = repo_ids or list(self.repos)
        self.order = order(seed, ids)
        self.labels = corpus.labels()
        self.done: list[dict] = []

    # ---- logging -------------------------------------------------------------------------------------------
    def _log(self, name: str, row: dict) -> None:
        with (self.dir / name).open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    def _call(self, task_idx: int, repo: corpus.Repo, agent: str, decision_id: str, ctx, task: str, call,
              rec: dict) -> None:
        self._log("calls.jsonl", {
            "run": self.run_id, "mode": self.mode, "task_idx": task_idx, "repo_id": repo.id, "agent": agent,
            "decision_id": decision_id, "prompt_tokens": call.prompt_tokens,
            "completion_tokens": call.completion_tokens, "total_tokens": call.total_tokens,
            "latency_ms": call.latency_ms, "cost_usd": round(call.cost_usd, 6), "context_chars": len(ctx.text),
            "task_chars": len(task), "refs": ctx.refs, "meko_ms": ctx.meko_ms, "trace": rec, "output": call.output})

    def _plan(self, agent: str, extra: list[str]) -> list[str]:
        first = ("search Meko (knowledge base + shared memory) for the rules and lessons that fit"
                 if self.mode.startswith("meko") else "read the whole handbook, the lessons blackboard and the transcript")
        return [first] + extra

    def _ask(self, agent: str, ctx, task: str) -> llm.Call:
        return llm.chat(agents.system(agent, ctx.text), task, agents.SCHEMA[agent], agents.MAX_TOKENS[agent], agent)

    # ---- one repository ------------------------------------------------------------------------------------
    def audit(self, task_idx: int, repo: corpus.Repo) -> dict:
        t0 = time.perf_counter()
        meko0 = self.prov.meko_ms
        repo.load()
        self.prov.start_repo(repo)
        calls: list[llm.Call] = []
        uses: list[tuple[dict, list[str]]] = []
        cands = repo.candidates()

        # Scout: one call per file
        scout_local: list[dict] = []
        for path in repo.files:
            fc = [c for c in cands if c.path == path]
            if not fc:
                continue
            text = repo.texts[path]
            groups, ids = [], {}
            n = 0
            for first, last, cs in _groups(text, fc):
                items = []
                for c in cs:
                    n += 1
                    ids[f"C{n}"] = c
                    items.append((f"C{n}", c.line, c.text[:200]))
                groups.append((sites.numbered(text.splitlines(), first, last), items))
            task = agents.scout_task(repo.repo, path, groups)
            lines = " | ".join(c.text[:100] for c in fc[:8])
            query = f"{path}: {lines}"
            ctx = self.prov.context("scout", query, repo, kb_query=SCOUT_Q + query)
            call = self._ask("scout", ctx, task)
            calls.append(call)
            got = {s.get("id"): s for s in call.output.get("sites", []) if isinstance(s, dict)}
            decisions = []
            for cid, c in ids.items():
                s = got.get(cid, {})
                decisions.append({"path": path, "line": c.line, "text": c.text[:200], "kind": c.kind,
                                  "download": bool(s.get("download", False)), "why": str(s.get("why", ""))[:300],
                                  "missing": cid not in got})
            did = f"{repo.id}:scout:{path}"
            found = [d for d in decisions if d["download"]]
            out = {"downloads": [{"line": d["line"], "why": d["why"]} for d in found],
                   "not_downloads": [{"line": d["line"], "why": d["why"]} for d in decisions if not d["download"]]}
            rec = self.prov.record(
                "scout", repo, did, f"Which of {len(decisions)} candidate lines in {path} are download sites?",
                out, f"{len(found)} of {len(decisions)} candidate lines fetch a build input",
                self._plan("scout", [f"read {len(groups)} code blocks of {path}", "decide each candidate line"]),
                {"path": path, "candidates": len(decisions), "downloads": [d["line"] for d in found],
                 "prompt_tokens": call.prompt_tokens, "completion_tokens": call.completion_tokens,
                 "latency_ms": call.latency_ms, "model": call.model, "retrieved": ctx.refs},
                {"system": agents.system("scout", ctx.text), "user": task})
            self._call(task_idx, repo, "scout", did, ctx, task, call, rec)
            uses.append((ctx.refs, [f"{path}|{d['line']}" for d in decisions]))
            scout_local.append({"decision_id": did, "output": out, "meta": {"path": path, "decisions": decisions}})
            for d in decisions:
                d["decision_id"] = did
            scout_local[-1]["decisions"] = decisions

        scout_all = [d for s in scout_local for d in s["decisions"]]
        # Handoff: the Verifier's work list comes from the Scout's recorded decisions (Meko: read back from Meko)
        ups = self.prov.upstream("verifier", repo, scout_local)
        work = []
        for u in ups:
            path = u["meta"].get("path") or u["decision_id"].split(":scout:", 1)[1]
            for d in u["output"].get("downloads", []):
                work.append((path, int(d["line"])))

        # Verifier: one call per download site
        ver_local: list[dict] = []
        for path, line in work:
            text = repo.texts[path]
            c = next((c for c in cands if c.path == path and c.line == line), None)
            first, last, blk = sites.block(text, line)
            defs = sites.definitions(repo.texts, blk, (path, first, last))
            helper = ""
            if c and c.kind == "helper":
                name = next((h for h in repo.helpers() if re.search(rf"(?<![\w-]){re.escape(h)}(?![\w-])", c.text)),
                            "")
                helper = sites.helper_body(repo.texts, name) if name else ""
            line_text = text.splitlines()[line - 1].strip()[:200]
            task = agents.verifier_task(repo.repo, path, line, line_text, blk, defs, helper)
            checks = [x.strip()[:120] for x in blk.splitlines() if CHECK_WORDS.search(x)][:3]
            query = f"{path}: {line_text} " + " ".join(checks)
            ctx = self.prov.context("verifier", query, repo,
                                    kb_query=(VERIFY_Q2 if self.mode == "meko-v2" else VERIFY_Q) + query)
            call = self._ask("verifier", ctx, task)
            calls.append(call)
            cls = call.output.get("class", "NONE")
            ev, ev_text = _evidence(repo, path, call.output.get("evidence", ""))
            out = {"path": path, "line": line, "class": cls, "evidence": ev, "why": call.output.get("why", "")[:300]}
            did = f"{repo.id}:verify:{path}:{line}"
            rec = self.prov.record(
                "verifier", repo, did, f"How is the download at {path}:{line} checked? `{line_text[:120]}`", out,
                out["why"], self._plan("verifier", [f"read lines {first}-{last} of {path}",
                                                    "look up where its variables are set",
                                                    f"classify: {cls}" + (f", evidence {ev}" if ev else "")]),
                {"path": path, "line": line, "class": cls, "evidence": ev, "evidence_text": ev_text,
                 "prompt_tokens": call.prompt_tokens, "completion_tokens": call.completion_tokens,
                 "latency_ms": call.latency_ms, "model": call.model, "retrieved": ctx.refs},
                {"system": agents.system("verifier", ctx.text), "user": task})
            self._call(task_idx, repo, "verifier", did, ctx, task, call, rec)
            uses.append((ctx.refs, [f"{path}|{line}"]))
            ver_local.append({"decision_id": did, "output": out, "meta": {"evidence_text": ev_text}})

        # Reviewer: one call per repository, over the Verifier's decisions (Meko: read back from Meko)
        ups = self.prov.upstream("reviewer", repo, ver_local)
        findings = []
        for i, u in enumerate(ups, 1):
            o = u["output"]
            findings.append({"id": f"S{i}", "path": o["path"], "line": o["line"], "class": o["class"],
                             "why": o["why"], "evidence": o.get("evidence", ""),
                             "evidence_text": (u.get("meta") or {}).get("evidence_text", ""),
                             "text": repo.texts[o["path"]].splitlines()[o["line"] - 1].strip()[:160]})
        task = agents.reviewer_task(repo.repo, findings)
        tools = sorted({re.sub(r"[^\w.-].*", "", f["text"].split("/")[-1])[:20] for f in findings})[:6]
        query = ("Repository verdict rules and fix templates for downloads classed " +
                 ", ".join(sorted({f["class"] for f in findings}) or ["none"]) + ". " + " ".join(tools))
        ctx = self.prov.context("reviewer", query, repo)
        call = self._ask("reviewer", ctx, task)
        calls.append(call)
        rv = call.output
        final = {f"{f['path']}|{f['line']}": f["class"] for f in findings}
        by_id = {f["id"]: f for f in findings}
        for o in rv.get("overrides", []) or []:
            f = by_id.get(o.get("id"))
            if f and o.get("class") in corpus.VERIFY:
                final[f"{f['path']}|{f['line']}"] = o["class"]
        # The verdict follows from the final classes by the policy's rule; the Reviewer's own verdict is kept beside it.
        reviewer_verdict = rv.get("verdict", "FAIL")
        verdict = ("NO_DOWNLOADS" if not final else
                   "PASS" if all(v == "PINNED" for v in final.values()) else "FAIL")
        did = f"{repo.id}:review"
        out = {"verdict": verdict, "reviewer_verdict": reviewer_verdict, "overrides": rv.get("overrides", []),
               "fixes": rv.get("fixes", []),
               "summary": rv.get("summary", "")}
        rec = self.prov.record(
            "reviewer", repo, did, f"Verdict for {repo.repo}@{repo.sha[:7]} over {len(findings)} download sites",
            out, out["summary"][:400], self._plan("reviewer", ["check each finding's evidence line",
                                                              f"verdict {verdict}",
                                                              f"{len(out['fixes'])} fixes"]),
            {"verdict": verdict, "sites": len(findings), "overrides": len(out["overrides"]),
             "prompt_tokens": call.prompt_tokens, "completion_tokens": call.completion_tokens,
             "latency_ms": call.latency_ms, "model": call.model, "retrieved": ctx.refs},
            {"system": agents.system("reviewer", ctx.text), "user": task})
        self._call(task_idx, repo, "reviewer", did, ctx, task, call, rec)

        # Maintainer review (the hand labels), then Curator lessons for the next repositories
        feedback, n_ok = self.feedback(repo, scout_all, final)
        wrong = {c["key"] for c in feedback}
        learned: list[dict] = self.prov.confirm([(r, not any(k in wrong for k in keys)) for r, keys in uses], repo)
        did = f"{repo.id}:curate"
        if feedback:
            task = agents.curator_task(repo.repo, feedback, n_ok)
            prior = self.prov.similar_lessons("\n".join(f"{c['text']} {c['right']}" for c in feedback), repo)
            ctx = type(prior)("## Lessons the team already has\n" + prior.text, prior.refs, prior.meko_ms)
            call = self._ask("curator", ctx, task)
            calls.append(call)
            by_id = {c["id"]: c for c in feedback}
            lessons = []
            for x in call.output.get("lessons", []) or []:
                c = by_id.get(x.get("id")) if isinstance(x, dict) else None
                if not c or not x.get("pattern") or any(y["id"] == c["id"] for y in lessons):
                    continue
                why = str(x.get("why", "")).strip().rstrip(".")
                x["pattern"] = DECISION_WORDS.sub("", str(x["pattern"])).strip(" ,:;-")
                if not x["pattern"]:
                    continue
                lessons.append({"id": c["id"], "applies_to": x["pattern"][:200],
                                "text": f"{x['pattern'].strip().rstrip('.')}: {c['right']}." +
                                        (f" {why}." if why else "") + f" Example: `{c['text'][:110]}`"})
            learned += self.prov.learn(lessons[:3], repo)
            out = {"lessons": learned}
            rec = self.prov.record(
                "curator", repo, did, f"Maintainer corrected {len(feedback)} answers in {repo.repo}; what to remember?",
                out, f"{sum(1 for x in learned if x['action'] == 'added')} lessons added, "
                     f"{sum(1 for x in learned if x['action'] == 'promoted')} promoted to collective memory",
                self._plan("curator", ["read the maintainer's corrections", "generalise each into a pattern",
                                       "add new lessons to shared memory; promote ones another repo confirmed"]),
                {"mistakes": len(feedback), "correct": n_ok, "prompt_tokens": call.prompt_tokens,
                 "completion_tokens": call.completion_tokens, "latency_ms": call.latency_ms, "model": call.model,
                 "retrieved": ctx.refs, "corrections": feedback},
                {"system": agents.system("curator", ctx.text), "user": task})
            self._call(task_idx, repo, "curator", did, ctx, task, call, rec)
        elif learned:
            self.prov.record(
                "curator", repo, did, f"Maintainer confirmed every answer in {repo.repo}; which lessons held up?",
                {"lessons": learned}, f"{len(learned)} lessons promoted to collective memory after use in "
                                      f"repositories other than the one that taught them",
                ["count lessons that matched confirmed decisions", "promote lessons confirmed in 2 repositories"],
                {"mistakes": 0, "correct": n_ok}, {"system": "", "user": ""})

        row = {
            "run": self.run_id, "mode": self.mode, "seed": self.seed, "task_idx": task_idx, "repo_id": repo.id,
            "wall_ms": int((time.perf_counter() - t0) * 1000), "llm_ms": sum(c.latency_ms for c in calls),
            "meko_ms": self.prov.meko_ms - meko0, "calls": len(calls),
            "prompt_tokens": sum(c.prompt_tokens for c in calls),
            "completion_tokens": sum(c.completion_tokens for c in calls),
            "total_tokens": sum(c.total_tokens for c in calls), "cost_usd": round(sum(c.cost_usd for c in calls), 6),
            "scout": {f"{d['path']}|{d['line']}": d["download"] for d in scout_all},
            "scout_missing": sum(1 for d in scout_all if d["missing"]),
            "verifier": {f"{f['path']}|{f['line']}": f["class"] for f in findings}, "final": final,
            "verdict": verdict, "reviewer_verdict": reviewer_verdict, "mistakes": len(feedback), "lessons": learned,
        }
        self._log("tasks.jsonl", row)
        return row

    @staticmethod
    def _decision(download: bool, cls: str | None) -> str:
        return f"a download site, class {cls}" if download else "not a download site"

    def feedback(self, repo: corpus.Repo, scout_all: list[dict], final: dict) -> tuple[list[dict], int]:
        """The maintainer's review: every team answer compared with the hand label."""
        out, ok = [], 0
        for d in scout_all:
            lab = self.labels.get(f"{repo.id}|{d['path']}|{d['line']}")
            if not lab:
                continue
            pred = final.get(f"{d['path']}|{d['line']}") if d["download"] else None
            said = self._decision(d["download"], pred)
            right = self._decision(lab["download"], lab["verify"] or None)
            if said == right:
                ok += 1
                continue
            out.append({"id": f"M{len(out) + 1}", "key": f"{d['path']}|{d['line']}", "path": d["path"],
                        "text": d["text"][:160], "said": said,
                        "right": right, "note": lab["note"][:140]})
        return out, ok

    # ---- the run -------------------------------------------------------------------------------------------
    def state(self) -> dict:
        st = {"run_id": self.run_id, "mode": self.mode, "seed": self.seed, "order": self.order, "done": self.done}
        if isinstance(self.prov, Baseline):
            st["lessons"] = self.prov.lessons
        else:
            st["memory_support"] = {k: sorted(v) for k, v in self.prov.support.items()}
            st["promoted"] = sorted(self.prov.promoted)
        return st

    def go(self, stop_after: int | None = None, resume: bool = False, log=print) -> list[dict]:
        meta_path = self.dir / "meta.json"
        if resume:
            st = None
            if isinstance(self.prov, MekoMode):
                info = self.prov.setup(resume=True)
                st = self.prov.last_checkpoint()
                log(f"resume: read checkpoint from Meko conversation {info['orchestrator_conversation']}")
            if st is None and (self.dir / "checkpoint.json").exists():
                st = json.loads((self.dir / "checkpoint.json").read_text(encoding="utf-8"))
            if st:
                self.order, self.done = st["order"], st["done"]
                if isinstance(self.prov, Baseline):
                    self.prov.lessons = st.get("lessons", [])
                else:
                    self.prov.support = {k: set(v) for k, v in st.get("memory_support", {}).items()}
                    self.prov.promoted = set(st.get("promoted", []))
            log(f"resume: {len(self.done)} of {len(self.order)} repositories already done")
        else:
            if (self.dir / "tasks.jsonl").exists() or (self.dir / "calls.jsonl").exists():
                raise SystemExit(f"runs/{self.run_id} already has results: use --resume, or a new --run-id")
            info = self.prov.setup()
            meta = {"run_id": self.run_id, "mode": self.mode, "seed": self.seed, "order": self.order,
                    "model": llm.MODEL, "price_in_per_m": llm.PRICE_IN, "price_out_per_m": llm.PRICE_OUT,
                    "started": time.strftime("%Y-%m-%dT%H:%M:%S"), "setup": info, "versions": versions()}
            meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
        rows = []
        done_ids = {d["repo_id"] for d in self.done}
        for idx, rid in enumerate(self.order):
            if rid in done_ids:
                continue
            if stop_after is not None and len(self.done) >= stop_after:
                log(f"stopping after {stop_after} repositories (simulated crash)")
                break
            row = self.audit(idx, self.repos[rid])
            rows.append(row)
            self.done.append({"repo_id": rid, "verdict": row["verdict"], "task_idx": idx})
            st = self.state()
            (self.dir / "checkpoint.json").write_text(json.dumps(st, indent=1), encoding="utf-8")
            self.prov.checkpoint(st)
            log(f"[{self.mode} s{self.seed}] {idx + 1:2d}/{len(self.order)} {rid:22s} {row['verdict']:12s} "
                f"tokens {row['total_tokens']:6d} calls {row['calls']:2d} wall {row['wall_ms'] / 1000:6.1f}s "
                f"mistakes {row['mistakes']}")
        return rows
