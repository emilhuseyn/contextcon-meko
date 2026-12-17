# PinDesk: four agents that audit release downloads and remember

When a build downloads a tool with `curl`, `wget` or Dockerfile `ADD`, does it check the bytes against a value
written in the repository? If not, whoever can replace the file on the server decides what the build ships.

PinDesk is a team of four agents that answers that question for real repositories, and gets better as the
maintainer corrects it:

- **Scout** decides which candidate lines of a build file are download sites.
- **Verifier** classes each site PINNED (hash or key written in the repo), SAME_ORIGIN (checksum fetched from the
  same place) or NONE, with the evidence line.
- **Reviewer** checks the findings, writes the verdict and one fix per unsafe site.
- **Curator** turns the maintainer's corrections into lessons that all four agents share.

[Meko](https://mekodata.ai) is the context layer: the policy handbook is its knowledge base, lessons are shared
memory (promoted to collective memory when a second repository confirms them), every decision is a turn in the
agent's Meko conversation with reasoning, plan, metadata and Meko's own call trace, and prompts and checkpoints are
Meko artifacts. A YugabyteDB (YSQL) ledger holds every decision, joined to its Meko turn.

Built for ContextCon 2026, Theme 08 (Token efficiency) and Theme 07 (Auditability).

## Results

Same four agents, same model (qwen3-4b, local), same instructions and code, same repository orders; only the
context layer differs. 3 runs per mode, each auditing all 21 repositories (63 tasks per mode):

| | Baseline (no Meko) | Meko |
|---|---|---|
| Total tokens | 2,205,810 | 733,302 |
| Tokens per task | 35,013 | 11,640 |
| Latency per task (s) | 12.5 | 16.9 |
| Cost per task (USD, reference price) | 0.1136 | 0.0433 |
| Problem-site F1 | 0.922 ± 0.013 | 0.914 ± 0.028 |
| Decisions matching the maintainer | 90.1% | 87.0% |
| Repository verdicts correct | 95.2% | 100.0% |

**66.8% fewer tokens with Meko.** Problem-site F1 is within one standard deviation; Meko matched the maintainer
on 87.0% of lines against 90.1%, and got every repository verdict right. On this
machine Meko mode is slower (16.9 s vs 12.5 s per repository): local Meko's search adds about
6.4 s per repository, while the long baseline prompts are cheap on a local GPU.

![Tokens by scale](docs/tokens-by-scale.png)

Full table: [docs/RESULTS.md](docs/RESULTS.md). How it was measured: [docs/METHODOLOGY.md](docs/METHODOLOGY.md).
Architecture and every Meko feature used: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Auditability

| Command | What it gives |
|---|---|
| `py -m pindesk audit <run>` | `reports/<run>/AUDIT.md`: verdicts, every finding with its reason, fix, the Meko context it used and its trace, lessons and where they were reused, trace completeness. Built from Meko's REST trace data and SQL over the YugabyteDB ledger. |
| `py -m pindesk explain <run> <decision>` | one decision as a plain-language page a non-engineer can follow in two minutes |
| `py -m pindesk replay <run> <decision> [--without-memory]` | re-asks the model with the exact recorded prompt (a Meko artifact), or without the team's lessons; the replay is recorded as a Meko turn |
| `py -m pindesk ablate <run>` | replays every Scout and Verifier decision that used team lessons, without them, and scores both answers against the labels: `reports/<run>/ABLATION.md` |
| `py -m pindesk run ... --stop-after N`, then `--resume` | stops a run, then continues it from the checkpoint artifact in its Meko orchestrator conversation |
| Meko web UI, `http://127.0.0.1:7777` | each agent's conversations, every decision's trace (searches, memories seen, reasoning, plan), memories, collective memory, Context Gaps |

Examples from run `meko-s1`: [reports/meko-s1/AUDIT.md](reports/meko-s1/AUDIT.md) and the pages in
[reports/meko-s1/explain/](reports/meko-s1/explain/).

## Setup

Needs Python 3.11+ (standard library only), Pillow and ffmpeg for the video, Node 22+ for screenshots, and:

1. **Meko** (local): `curl -fsSL https://mekodata.ai/install.sh | sh`, then `meko start`. The client reads the token with
   `meko token`, or set `MEKO_TOKEN`. On Windows, Meko runs in WSL and the client finds it through
   `wsl -e bash -lc '$HOME/.local/bin/meko token'`. `MEKO_URL` defaults to `http://127.0.0.1:7777`.
2. **A model** behind an OpenAI-compatible API. The runs used LM Studio:
   `lms server start` and `lms load qwen/qwen3-4b`. Set `PINDESK_LLM_URL` and `PINDESK_MODEL` for another server.
3. **YugabyteDB** for the ledger:
   `docker run -d --name pindesk-yb -p 127.0.0.1:5433:5433 yugabytedb/yugabyte:latest bin/yugabyted start --background=false`.
   The ledger talks to it through `ysqlsh` in the container; set `PINDESK_YSQL_CMD` to use `psql` instead.
4. **GitHub**: the corpus files are fetched at their pinned commits and cached in `.cache/`; a token from
   `GITHUB_TOKEN` or `gh auth token` raises the rate limit.

## Run

```
py -m pindesk run --mode baseline --seed 1       # without Meko
py -m pindesk run --mode meko --seed 1           # with Meko
bash tools/run_all.sh 1 2 3                      # the measured set: 3 seeds x 2 modes
py -m pindesk score                              # docs/RESULTS.md, docs/results.json, docs/tokens-by-scale.png
py -m pindesk ledger                             # load every run into YugabyteDB
py -m pindesk audit meko-s1
py -m pindesk explain meko-s1 prometheus:verify:Makefile.common:402
py -m pindesk replay meko-s1 prometheus:verify:Makefile.common:402 --without-memory
```

## Layout

| Path | What |
|---|---|
| `pindesk/agents.py` | the four agents: instructions, task text, output schemas |
| `pindesk/context.py` | the two context layers: baseline and Meko |
| `pindesk/pipeline.py` | one run: Scout → Verifier → Reviewer → maintainer review → Curator, checkpoints, resume |
| `pindesk/meko.py` | Meko client: MCP tools and REST |
| `pindesk/sites.py` | deterministic extraction: candidate lines, code blocks, variable definitions |
| `pindesk/score.py`, `ledger.py`, `audit.py` | scoring, YugabyteDB ledger, audit report, explain, replay |
| `handbook/` | the policy the agents follow (Meko knowledge base) |
| `corpus/` | 21 repositories at pinned commits and 131 hand labels |
| `runs/` | the measured runs: `meta.json`, `calls.jsonl` (every model call), `tasks.jsonl`, checkpoints |
| `reports/` | audit reports and explain pages |
| `video/` | the demo video renderer (from run output, no voice) |

## License

Apache-2.0.
