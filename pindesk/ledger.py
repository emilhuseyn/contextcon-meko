"""The audit ledger in YugabyteDB (YSQL, PostgreSQL-compatible): every decision, every download site and every
lesson of every run, with the Meko ids (conversation, turn, prompt artifact, knowledge chunks, memories) that tie
each row to its trace. The audit report's tables are SQL queries over it.

SQL goes through `ysqlsh` in the YugabyteDB container, so no database driver is needed. Set PINDESK_YSQL_CMD to
use another client, for example `psql -h 127.0.0.1 -p 5433 -U yugabyte -d yugabyte`.
"""
from __future__ import annotations

import csv
import io
import json
import os
import shlex
import shutil
import subprocess
from pathlib import Path

from . import corpus

ROOT = Path(__file__).resolve().parent.parent
CONTAINER = os.environ.get("PINDESK_YB_CONTAINER", "pindesk-yb")

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
  run_id text PRIMARY KEY, mode text, seed int, model text, started text, datapack_id text,
  tasks int, total_tokens bigint, cost_usd numeric);
CREATE TABLE IF NOT EXISTS decisions (
  run_id text, decision_id text, agent text, repo_id text, task_idx int, prompt_tokens int,
  completion_tokens int, latency_ms int, meko_ms int, conversation_id text, message_id text, prompt_artifact text,
  kb_sections text, memories text, output jsonb, PRIMARY KEY (run_id, decision_id));
CREATE TABLE IF NOT EXISTS sites (
  run_id text, repo_id text, repo text, sha text, path text, line int, line_text text, scout_download boolean,
  verifier_class text, final_class text, label_download boolean, label_class text, label_note text,
  correct boolean, PRIMARY KEY (run_id, repo_id, path, line));
CREATE TABLE IF NOT EXISTS repos (
  run_id text, repo_id text, repo text, sha text, task_idx int, verdict text, label_verdict text,
  total_tokens int, wall_ms int, corrections int, PRIMARY KEY (run_id, repo_id));
CREATE TABLE IF NOT EXISTS lessons (
  run_id text, repo_id text, task_idx int, action text, memory_id text, text text, detail jsonb);
"""


def _cmd() -> list[str]:
    if os.environ.get("PINDESK_YSQL_CMD"):
        return shlex.split(os.environ["PINDESK_YSQL_CMD"]) + ["-v", "ON_ERROR_STOP=1", "-At", "-F", "\t", "-q"]
    inner = ["docker", "exec", "-i", CONTAINER, "bash", "-c",
             'bin/ysqlsh -h "$(hostname -i)" -U yugabyte -d yugabyte -v ON_ERROR_STOP=1 -At -F "\t" -q']
    if os.name == "nt" and shutil.which("wsl"):  # Docker Engine inside WSL, as on the build machine
        return ["wsl", "-e"] + inner
    return inner


def sql(text: str) -> list[list[str]]:
    p = subprocess.run(_cmd(), input=text.encode(), capture_output=True, timeout=300)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode(errors="replace")[:2000])
    out = p.stdout.decode(errors="replace")
    return [r for r in csv.reader(io.StringIO(out), delimiter="\t", quoting=csv.QUOTE_NONE) if r]


def _lit(v) -> str:
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, (dict, list)):
        v = json.dumps(v, ensure_ascii=False)
    return "'" + str(v).replace("'", "''") + "'"


def _insert(table: str, rows: list[dict]) -> str:
    if not rows:
        return ""
    cols = list(rows[0])
    vals = ",\n".join("(" + ", ".join(_lit(r[c]) for c in cols) + ")" for r in rows)
    return f"INSERT INTO {table} ({', '.join(cols)}) VALUES\n{vals};\n"


def load_run(run_dir: Path) -> dict:
    meta = json.loads((run_dir / "meta.json").read_text(encoding="utf-8"))
    tasks = [json.loads(x) for x in (run_dir / "tasks.jsonl").read_text(encoding="utf-8").splitlines() if x]
    calls = [json.loads(x) for x in (run_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines() if x]
    labs = corpus.labels()
    repos = {r.id: r for r in corpus.repos()}
    rid = meta["run_id"]
    q = [f"DELETE FROM {t} WHERE run_id = {_lit(rid)};" for t in ("runs", "decisions", "sites", "repos", "lessons")]
    q.append(_insert("runs", [{
        "run_id": rid, "mode": meta["mode"], "seed": meta["seed"], "model": meta["model"], "started": meta["started"],
        "datapack_id": (meta.get("setup") or {}).get("datapack_id"), "tasks": len(tasks),
        "total_tokens": sum(t["total_tokens"] for t in tasks), "cost_usd": round(sum(t["cost_usd"] for t in tasks), 6)}]))
    q.append(_insert("decisions", [{
        "run_id": rid, "decision_id": c["decision_id"], "agent": c["agent"], "repo_id": c["repo_id"],
        "task_idx": c["task_idx"], "prompt_tokens": c["prompt_tokens"], "completion_tokens": c["completion_tokens"],
        "latency_ms": c["latency_ms"], "meko_ms": c.get("meko_ms", 0),
        "conversation_id": (c.get("trace") or {}).get("conversation_id"),
        "message_id": (c.get("trace") or {}).get("message_id"),
        "prompt_artifact": (c.get("trace") or {}).get("prompt_artifact"),
        "kb_sections": " | ".join((c.get("refs") or {}).get("kb_sections", []) or []),
        "memories": " ".join((c.get("refs") or {}).get("memories", []) or []), "output": c["output"]}
        for c in calls]))
    site_rows, repo_rows, lesson_rows = [], [], []
    for t in tasks:
        r = repos[t["repo_id"]]
        texts = {}
        for key, said in t["scout"].items():
            path, line = key.rsplit("|", 1)
            lab = labs.get(f"{r.id}|{path}|{line}") or {}
            if path not in texts:
                from . import github
                texts[path] = github.file(r.repo, r.sha, path).splitlines()
            final = t["final"].get(key) if said else None
            right = (lab.get("download"), lab.get("verify") if lab.get("download") else None)
            site_rows.append({
                "run_id": rid, "repo_id": r.id, "repo": r.repo, "sha": r.sha, "path": path, "line": int(line),
                "line_text": texts[path][int(line) - 1].strip()[:300], "scout_download": said,
                "verifier_class": t["verifier"].get(key), "final_class": final,
                "label_download": lab.get("download"), "label_class": lab.get("verify") or None,
                "label_note": lab.get("note"), "correct": (said, final) == right})
        repo_rows.append({"run_id": rid, "repo_id": r.id, "repo": r.repo, "sha": r.sha, "task_idx": t["task_idx"],
                          "verdict": t["verdict"], "label_verdict": corpus.repo_verdict(r.id, labs),
                          "total_tokens": t["total_tokens"], "wall_ms": t["wall_ms"], "corrections": t["mistakes"]})
        for x in t["lessons"]:
            lesson_rows.append({"run_id": rid, "repo_id": r.id, "task_idx": t["task_idx"], "action": x["action"],
                                "memory_id": x.get("memory_id"), "text": x.get("text", ""), "detail": x})
    q += [_insert("sites", site_rows), _insert("repos", repo_rows), _insert("lessons", lesson_rows)]
    sql(SCHEMA + "BEGIN;\n" + "".join(q) + "COMMIT;\n")
    return {"run": rid, "decisions": len(calls), "sites": len(site_rows), "repos": len(repo_rows),
            "lessons": len(lesson_rows)}


def main(run_dirs: list[str]) -> None:
    dirs = [Path(d) for d in run_dirs] if run_dirs else sorted(p for p in (ROOT / "runs").iterdir()
                                                                if (p / "tasks.jsonl").exists())
    for d in dirs:
        print(load_run(d))
