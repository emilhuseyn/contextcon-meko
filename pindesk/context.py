"""Where each agent's context comes from. The two modes get the same task text; only this layer differs.

Baseline (no Meko): the usual multi-agent setup. Every call carries the whole handbook, every lesson the team has
written so far (a shared blackboard), and the earlier agents' outputs for the repository (a shared transcript).
Handoffs and lessons live in this process.

Meko: the handbook is a Meko knowledge base, lessons are Meko memories shared by all four agents (and promoted to
collective memory when a second repository confirms them), and each call carries only what one context_search
returns for it. Every decision is a turn in the agent's own Meko conversation, with reasoning, plan and metadata,
so the call log builds its decision trace; prompts and checkpoints are Meko artifacts. Handoffs are read back
from the upstream agent's Meko conversation.
"""
from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass, field
from pathlib import Path

from .meko import Meko

ROOT = Path(__file__).resolve().parent.parent
HANDBOOK = sorted((ROOT / "handbook").glob("*.md"))
AGENTS = ("scout", "verifier", "reviewer", "curator")
LESSONS_NOTE = " (from maintainer corrections; follow them when they match)"


@dataclass
class Ctx:
    text: str
    refs: dict = field(default_factory=dict)  # what was retrieved: kb chunk ids, memory ids, sizes
    meko_ms: int = 0


def _section(chunk: str) -> str:
    head = dict(x.split(": ", 1) for x in chunk.splitlines()[:2] if ": " in x)
    if "Document" in head:
        return f"{head['Document']} > {head.get('Section', '').split(' > ')[-1]}".strip(" >")
    return "team lesson (collective memory): " + chunk[:120]


def _bullets(items: list[str]) -> str:
    return "\n".join(f"- {x}" for x in items)


class Baseline:
    mode = "baseline"

    def __init__(self, run_id: str):
        self.run_id = run_id
        self.handbook = "\n\n".join(p.read_text(encoding="utf-8") for p in HANDBOOK)
        self.lessons: list[dict] = []
        self.transcript: list[str] = []
        self.meko_ms = 0

    def setup(self, resume: bool = False) -> dict:
        return {"handbook_chars": len(self.handbook)}

    def start_repo(self, repo) -> None:
        self.transcript = []

    def context(self, agent: str, query: str, repo, kb_query: str | None = None) -> Ctx:
        parts = ["## Handbook", self.handbook, "## Team lessons so far" + LESSONS_NOTE,
                 _bullets([x["text"] for x in self.lessons]) or "(none yet)"]
        if self.transcript and agent != "curator":
            parts += ["## Earlier work on this repository", "\n".join(self.transcript)]
        return Ctx("\n\n".join(parts), {"lessons": len(self.lessons), "transcript_items": len(self.transcript)})

    def record(self, agent: str, repo, decision_id: str, summary: str, output: dict, why: str, plan: list[str],
               meta: dict, prompt: dict) -> dict:
        self.transcript.append(f"[{agent}] {summary} -> {json.dumps(output, ensure_ascii=False)}")
        return {}

    def upstream(self, agent: str, repo, local: list[dict]) -> list[dict]:
        return local

    def similar_lessons(self, text: str, repo) -> Ctx:
        return Ctx(_bullets([x["text"] for x in self.lessons]) or "(none yet)", {"lessons": len(self.lessons)})

    def learn(self, lessons: list[dict], repo, conv_owner: str = "curator") -> list[dict]:
        out = []
        for x in lessons:
            self.lessons.append({"text": x["text"], "repo": repo.id})
            out.append({"text": x["text"], "action": "added"})
        return out

    def confirm(self, uses: list[tuple[dict, bool]], repo) -> list[dict]:
        return []

    def checkpoint(self, state: dict) -> dict:
        return {}

    def finish_repo(self, repo, verdict: str) -> None:
        pass


class MekoMode:
    mode = "meko"

    def __init__(self, run_id: str, meko: Meko | None = None, k_kb: int = 4, k_mem: int = 3,
                 promote_at: float = 0.85, v2: bool = False):
        self.run_id = run_id
        # v2 (post-hoc, declared in docs/METHODOLOGY.md): lessons below min_lesson are not shown, promoted lessons
        # get their own slots instead of competing with handbook passages, and a lesson the same repository
        # already taught is not stored twice. v1 (v2=False) is the measured configuration and is unchanged.
        self.v2, self.min_lesson = v2, 0.5
        self.pinned: list[dict] | None = None
        self.m = meko or Meko()
        self.k_kb, self.k_mem, self.promote_at = k_kb, k_mem, promote_at
        self.dp = ""
        self.orch = ""
        self.conv: dict[str, str] = {}
        self.repo_id = ""
        self.meko_ms = 0
        self.support: dict[str, set[str]] = {}
        self.promoted: set[str] = set()
        self.use_at, self.promote_after = 0.6, 2

    # ---- setup ---------------------------------------------------------------------------------------------
    def _t(self):
        return time.perf_counter()

    def _ms(self, t0) -> int:
        ms = int((time.perf_counter() - t0) * 1000)
        self.meko_ms += ms
        return ms

    def setup(self, resume: bool = False) -> dict:
        t0 = self._t()
        self.orch = ""
        boot = hashlib.sha256(self.run_id.encode()).hexdigest()[:32]
        name = f"pindesk-{self.run_id}"
        exists = any(d["datapack_name"] == name for d in self.m.call("datapack_list", conversation_id=boot,
                                                                      query=name) or [])
        if exists and not resume:
            raise SystemExit(f"datapack {name} already exists: pick a new --run-id or pass --resume")
        self.dp = self.m.datapack(name, "PinDesk run: release-integrity audits by four agents sharing one memory",
                                  boot)
        self.orch = self.m.conversation(self.dp, "orchestrator", f"{self.run_id}:orchestrator",
                                        f"PinDesk run {self.run_id}", {"run": self.run_id, "stage": "orchestrator"},
                                        self.run_id)
        docs = []
        for p in HANDBOOK:
            st = self.m.upload_knowledge(self.dp, p, self.orch)
            docs.append({"file": p.name, "state": st.get("state")})
        return {"datapack_id": self.dp, "orchestrator_conversation": self.orch, "handbook": docs,
                "setup_ms": self._ms(t0)}

    def start_repo(self, repo) -> None:
        t0 = self._t()
        self.repo_id = repo.id
        self.conv = {}
        for a in AGENTS:
            self.conv[a] = self.m.conversation(
                self.dp, a, f"{self.run_id}:{repo.id}:{a}", f"{a} on {repo.repo}@{repo.sha[:7]}",
                {"run": self.run_id, "repo": repo.repo, "repo_id": repo.id, "sha": repo.sha, "stage": a},
                self.run_id)
        self._ms(t0)

    # ---- retrieval -----------------------------------------------------------------------------------------
    def context(self, agent: str, query: str, repo, kb_query: str | None = None) -> Ctx:
        """Two context_search calls: the knowledge base (handbook passages and promoted lessons) for a question
        about the policy, and shared memory (lessons) for the code at hand."""
        t0 = self._t()
        r = self.m.search(self.dp, self.conv[agent], agent, (kb_query or query)[:1500],
                          limit=self.k_kb + (self.k_mem if self.v2 else 0), source="knowledge_base")
        seen, kb, kb_lessons = set(), [], []
        for c in (r.get("results") or {}).get("knowledge_base") or []:
            if c["id"] in seen:
                continue
            seen.add(c["id"])
            if self.v2 and _section(c.get("chunk_text", "")).startswith("team lesson"):
                if c.get("rerank_score", 0) >= self.min_lesson and len(kb_lessons) < self.k_mem:
                    kb_lessons.append(c)
            elif len(kb) < self.k_kb:
                kb.append(c)
        r2 = self.m.search(self.dp, self.conv[agent], agent, query[:1500], limit=self.k_mem, source="memory")
        mem = ((r2.get("results") or {}).get("memory") or [])[: self.k_mem]
        if self.v2:
            mem = [x for x in mem if x.get("score", 0) >= self.min_lesson]
            if agent == "verifier":
                kb += [c for c in self._pinned(agent) if c["id"] not in {k["id"] for k in kb}]
        parts = ["## Handbook excerpts (Meko knowledge base)"]
        parts += [c["chunk_text"] for c in kb] or ["(no excerpt matched)"]
        lessons = [c["chunk_text"].split("\n\n", 1)[-1] for c in kb_lessons] + [x["memory"] for x in mem]
        parts += ["## Team lessons (Meko shared memory)" + LESSONS_NOTE, _bullets(lessons) or "(none matched)"]
        kb = kb + kb_lessons
        refs = {"query": query[:300], "kb_query": (kb_query or query)[:300], "kb": [c["id"] for c in kb],
                "kb_docs": [c.get("document_id") for c in kb],
                "kb_sections": [_section(c.get("chunk_text", "")) for c in kb],
                "memories": [x["id"] for x in mem], "memory_scores": [round(x.get("score", 0), 3) for x in mem],
                "memory_raw": [round(x.get("raw_similarity_score", x.get("score", 0)), 3) for x in mem],
                "memory_repos": [(x.get("metadata") or {}).get("repo_id") for x in mem],
                "meko_token_savings": [r.get("token_savings"), r2.get("token_savings")]}
        return Ctx("\n\n".join(parts), refs, self._ms(t0))

    def _pinned(self, agent: str) -> list[dict]:
        """v2: the handbook's "NONE: common shapes" passage, found once in Meko's knowledge base and then given to
        every Verifier decision, because the Verifier's own search does not rank it (v1 never retrieved it)."""
        if self.pinned is None:
            r = self.m.search(self.dp, self.conv[agent], agent, "NONE: common shapes of an unchecked download",
                              limit=4, source="knowledge_base")
            self.pinned = [c for c in (r.get("results") or {}).get("knowledge_base") or []
                           if _section(c.get("chunk_text", "")).endswith("NONE: common shapes")]
        return self.pinned

    # ---- decision traces -----------------------------------------------------------------------------------
    def record(self, agent: str, repo, decision_id: str, summary: str, output: dict, why: str, plan: list[str],
               meta: dict, prompt: dict) -> dict:
        t0 = self._t()
        blob = json.dumps(prompt, ensure_ascii=False, sort_keys=True).encode()
        h = self.m.put_artifact(self.dp, self.conv[agent], agent, f"prompt-{decision_id}.json", blob,
                                "application/json")
        meta = {**meta, "decision_id": decision_id, "prompt_artifact": h, "agent": agent, "run": self.run_id,
                "repo_id": repo.id}
        r = self.m.turn(self.dp, self.conv[agent], agent, summary, json.dumps(output, ensure_ascii=False), why,
                        plan, meta, f"{self.run_id}:{decision_id}")
        self._ms(t0)
        return {"message_id": r.get("message_id"), "conversation_id": self.conv[agent], "prompt_artifact": h}

    def upstream(self, agent: str, repo, local: list[dict]) -> list[dict]:
        """The upstream agent's decisions for this repository, read back from its Meko conversation."""
        t0 = self._t()
        src = {"verifier": "scout", "reviewer": "verifier", "curator": "reviewer"}[agent]
        g = self.m.call("conversation_get", datapack_id=self.dp, conversation_id=self.conv[src], agent_id=src,
                        include_messages=True, limit=500)
        out = []
        for msg in g.get("messages") or []:
            md = msg.get("metadata") or {}
            out.append({"decision_id": md.get("decision_id"), "output": json.loads(msg["output"]), "meta": md})
        self._ms(t0)
        return out

    # ---- learning ------------------------------------------------------------------------------------------
    def similar_lessons(self, text: str, repo) -> Ctx:
        t0 = self._t()
        r = self.m.call("memory_search", datapack_id=self.dp, conversation_id=self.conv["curator"],
                        agent_id="curator", query=text[:1500], limit=self.k_mem)
        mem = r.get("results") or []
        return Ctx(_bullets([x["memory"] for x in mem]) or "(none matched)",
                   {"memories": [x["id"] for x in mem]}, self._ms(t0))

    def learn(self, lessons: list[dict], repo, conv_owner: str = "curator") -> list[dict]:
        """Add each lesson as a shared memory. A lesson another repository already taught is not added twice: the
        existing memory is promoted to collective memory instead (confirmed by two repositories)."""
        t0 = self._t()
        out = []
        for x in lessons:
            hits = self.m.call("memory_search", datapack_id=self.dp, conversation_id=self.conv["curator"],
                               agent_id="curator", query=x["text"], limit=1).get("results") or []
            top = hits[0] if hits else None
            raw = top.get("raw_similarity_score", top.get("score", 0)) if top else 0
            if self.v2 and top and raw >= self.promote_at and (top.get("metadata") or {}).get("repo_id") == repo.id:
                out.append({"text": x["text"], "action": "duplicate", "memory_id": top["id"],
                            "reason": "this repository already taught it", "similarity": round(raw, 3)})
                continue
            if top and raw >= self.promote_at and top["id"] not in self.promoted and \
                    (top.get("metadata") or {}).get("repo_id") != repo.id:
                self.m.call("memory_promote", datapack_id=self.dp, conversation_id=self.conv["curator"],
                            agent_id="curator", memory_ids=[top["id"]])
                self.promoted.add(top["id"])
                out.append({"text": top["memory"], "action": "promoted", "memory_id": top["id"],
                            "reason": "the maintainer made the same correction in a second repository",
                            "new_wording": x["text"], "similarity": round(raw, 3),
                            "first_repo": (top.get("metadata") or {}).get("repo_id")})
                continue
            mid = self.m.remember(self.dp, self.conv["curator"], "curator", x["text"],
                                  {"kind": "lesson", "repo_id": repo.id, "repo": repo.repo,
                                   "applies_to": x.get("applies_to", ""), "run": self.run_id})
            out.append({"text": x["text"], "action": "added", "memory_id": mid})
        self._ms(t0)
        return out

    def confirm(self, uses: list[tuple[dict, bool]], repo) -> list[dict]:
        """A lesson that matched (score >= use_at) a decision the maintainer then confirmed, in a repository other
        than the one that taught it, gains support; with support from promote_after repositories it is promoted
        to the datapack's collective memory."""
        t0 = self._t()
        out = []
        for refs, ok in uses:
            if not ok:
                continue
            for mid, score, origin in zip(refs.get("memories", []), refs.get("memory_raw", []),
                                          refs.get("memory_repos", [])):
                if score >= self.use_at and origin and origin != repo.id and mid not in self.promoted:
                    self.support.setdefault(mid, set()).add(repo.id)
        for mid, repos in self.support.items():
            if len(repos) >= self.promote_after and mid not in self.promoted:
                try:
                    got = self.m.call("memory_get_by_id", datapack_id=self.dp, conversation_id=self.conv["curator"],
                                      agent_id="curator", memory_id=mid)
                    self.m.call("memory_promote", datapack_id=self.dp, conversation_id=self.conv["curator"],
                                agent_id="curator", memory_ids=[mid])
                except Exception as e:  # already promoted or gone
                    out.append({"action": "promote_failed", "memory_id": mid, "error": str(e)[:200]})
                    self.promoted.add(mid)
                    continue
                self.promoted.add(mid)
                out.append({"action": "promoted", "memory_id": mid, "text": (got or {}).get("memory", ""),
                            "confirmed_in": sorted(repos)})
        self._ms(t0)
        return out

    # ---- checkpoints ---------------------------------------------------------------------------------------
    def checkpoint(self, state: dict) -> dict:
        t0 = self._t()
        blob = json.dumps(state, ensure_ascii=False, sort_keys=True).encode()
        h = self.m.put_artifact(self.dp, self.orch, "orchestrator", f"checkpoint-{len(state['done']):02d}.json",
                                blob, "application/json")
        last = state["done"][-1]
        self.m.turn(self.dp, self.orch, "orchestrator", f"Audit {last['repo_id']} finished",
                    f"verdict {last['verdict']}; {len(state['done'])} of {len(state['order'])} repositories done",
                    "checkpoint after each repository so a stopped run can resume",
                    ["save checkpoint artifact", "record progress turn"],
                    {"checkpoint": h, "done": len(state["done"]), "repo_id": last["repo_id"], "run": self.run_id},
                    f"{self.run_id}:checkpoint:{len(state['done'])}")
        self._ms(t0)
        return {"checkpoint": h}

    def last_checkpoint(self) -> dict | None:
        g = self.m.call("conversation_get", datapack_id=self.dp, conversation_id=self.orch, agent_id="orchestrator",
                        include_messages=True, limit=500)
        cps = [msg["metadata"]["checkpoint"] for msg in g.get("messages") or []
               if (msg.get("metadata") or {}).get("checkpoint")]
        if not cps:
            return None
        return json.loads(self.m.get_artifact(self.dp, self.orch, "orchestrator", cps[-1]))

    def finish_repo(self, repo, verdict: str) -> None:
        pass
