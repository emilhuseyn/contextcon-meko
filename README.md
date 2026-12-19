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

Built for ContextCon 2026, Theme 08 (Token efficiency). Every decision is traced in Meko, so the token
saving can be checked decision by decision.

## Meko's "up to 15x", tested

The challenge quotes Meko: multi-agent systems "burn up to 15x fewer tokens" with it. Measured here, over 10 runs
of the same 21 repository audits per mode: **2.97x fewer tokens** (7,265,364 → 2,444,700, 66.4% fewer).

- **By scale**: 2.82x on the first repository of a run, rising to 3.17x on the 21st, because the baseline's shared
  lesson board and transcript grow while Meko's retrieved context stays bounded. By agent: Reviewer 3.32x, Verifier
  3.05x, Scout 2.85x, Curator 1.01x (it reads only the maintainer's corrections in both modes).
- **Where it comes from**: all of it is input; output tokens are the same (149,045 vs 148,347). The whole handbook
  is 81% of the context the baseline sends; Meko sends its best few passages and the relevant lessons instead.
- **Why not 15x**: the instructions, the build-file lines under review and the passages that are kept are a floor
  both modes pay, and the handbook is small (five files). A bigger knowledge base or a longer shared history would
  widen the gap; we did not inflate the handbook to show that.
- **Meko's own counter** says 84,212,800 tokens saved over the same 10 runs (8.1x), 17.5 times the measured
  4,820,664. It compares each search with sending the whole knowledge base, sized at 1,000 tokens per indexed chunk;
  the numbers above are the model server's counts of what it actually received.

Details: [docs/RESULTS.md](docs/RESULTS.md#mekos-up-to-15x-tested).

## Results

Same four agents, same model (qwen3-4b, local), same instructions and code, same repository orders; only the
context layer differs. **10 runs per mode (seeds 1-10). Each run audits all 21 repositories, so each mode has
210 tasks** (one task = one repository). Mean ± standard deviation across the 10 runs:

| | Baseline (no Meko) | Meko |
|---|---|---|
| Total tokens, 10 runs | 7,265,364 | 2,444,700 |
| Tokens per task | 34,597 ± 985 | 11,641 ± 225 |
| Latency per task (s) | 12.8 ± 0.9 | 17.8 ± 1.2 |
| Cost per task (USD, at the Claude Sonnet 4.6 list price) | 0.1123 ± 0.0031 | 0.0434 ± 0.0009 |
| Quality: problem-site F1 | 0.936 ± 0.018 | 0.921 ± 0.016 |
| Decisions matching the maintainer | 91.3% ± 1.8 | 86.6% ± 2.5 |
| Verifier class accuracy | 95.9% ± 2.6 | 88.9% ± 3.8 |
| Maintainer corrections per run | 11.4 ± 2.4 | 17.5 ± 3.2 |
| Repository verdicts correct | 96.7% ± 2.3 | 100.0% ± 0.0 |

**66.4% fewer tokens with Meko** (paired by seed: 66.3%, 95% CI 65.7-67.0%).

**Quality is not equal, and we do not claim it is.** The challenge asks to keep quality equal; this build does not
fully do that. Paired by seed, Meko's problem-site F1 is 0.014 lower (95% CI 0.005-0.024 lower; lower in 8 of 10
seeds), it matches the maintainer on 4.7 points fewer lines, its Verifier picks the right class 7.1 points less
often (lower in all 10 seeds), and the maintainer has to correct 17.5 answers per run instead of 11.4. Most of that
is one confusion: Meko's Verifier calls 49 NONE downloads SAME_ORIGIN over the 10 runs (the baseline never does).
Both are problem sites, so the line is still flagged, but with the wrong class, which the maintainer corrects. In the other
direction, Meko called an unsafe download PINNED 5 times against the baseline's 12, which is the miss that matters
most. Repository verdicts: Meko was right on all 21 in every run and the baseline on 96.7%, but the labels make 17
of 21 repositories FAIL, so always answering FAIL scores 81%, and all 7 wrong baseline verdicts are on one
repository (postgres). The confusion table and the intervals are in
[docs/RESULTS.md](docs/RESULTS.md#quality-in-detail).

On this machine Meko mode is slower (17.8 s vs 12.8 s per repository): local Meko's search adds about 7.0 s per repository, while the long
baseline prompts are cheap on a local GPU. Cost is estimated at the Anthropic API list price of Claude Sonnet 4.6
($3 per million input tokens, $15 per million output) applied to the qwen3 token counts; the local runs cost nothing.

The first measured set was seeds 1-3 (66.8% fewer tokens, F1 0.922 vs 0.914); seeds 4-10 were added later with the
same model, prompts and decision code, nothing tuned in between. [docs/RESULTS.md](docs/RESULTS.md) shows both sets
side by side.

We tried to close the quality gap once, and it did not work. A post-hoc Meko v2, declared in the methodology before
its 10 runs, always shows the Verifier the handbook's "NONE: common shapes" passage, rewords its search question and
hides lessons that match below 0.5. It made the gap wider: Verifier class accuracy 85.3% (v1 88.9%, baseline 95.9%),
21.8 corrections per run (v1 17.5), problem-site F1 unchanged at 0.921, tokens about the same (12,142 per task vs
11,641). The new search question pulled in more SAME_ORIGIN guidance, and the floor hid the weak "no checksum: NONE"
lessons that had fixed this error in v1. Measured cause, frontier chart and intervals:
[docs/RESULTS.md](docs/RESULTS.md#post-hoc-variant-meko-v2). We did not tune a third variant on the same 21
repositories; v1 stays the result.

Did the shared memory matter? Every Scout and Verifier decision that used a team lesson from Meko was asked again
without it (1,192 decisions over the 10 Meko runs, same prompt artifact otherwise). 203 answers changed: the lessons
fixed 142 and broke 53, so 980 answers were right with the lessons and 891 without (`reports/meko-s*/ABLATION.md`).
How lessons are written, shared, promoted to collective memory and reused, run by run:
[docs/MEMORY.md](docs/MEMORY.md).

![Tokens by scale](docs/tokens-by-scale.png)

Full table: [docs/RESULTS.md](docs/RESULTS.md). How it was measured: [docs/METHODOLOGY.md](docs/METHODOLOGY.md).
Architecture and every Meko feature used: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Auditability

| Command | What it gives |
|---|---|
| `py -m pindesk audit <run>` | `reports/<run>/AUDIT.md`: verdicts, every finding with its reason, fix, the Meko context it used and its trace, lessons and where they were reused, trace completeness, and Meko's Context Gaps (searches it answered poorly). Built from Meko's REST trace data and SQL over the YugabyteDB ledger. |
| `py -m pindesk explain <run> <decision>` | one decision as a plain-language page a non-engineer can follow in two minutes |
| `py -m pindesk replay <run> <decision> [--without-memory]` | re-asks the model with the exact recorded prompt (a Meko artifact), or without the team's lessons; the replay is recorded as a Meko turn |
| `py -m pindesk ablate <run>` | replays every Scout and Verifier decision that used team lessons, without them, and scores both answers against the labels: `reports/<run>/ABLATION.md` |
| `py -m pindesk run ... --stop-after N`, then `--resume` | stops a run, then continues it from the checkpoint artifact in its Meko orchestrator conversation |
| Meko web UI, `http://127.0.0.1:7777` | each agent's conversations, every decision's trace (searches, memories seen, reasoning, plan), memories, collective memory, Context Gaps |

Examples from run `meko-s1`: [reports/meko-s1/AUDIT.md](reports/meko-s1/AUDIT.md) and the pages in
[reports/meko-s1/explain/](reports/meko-s1/explain/).

## Setup

Needs Python 3.11+ with `py -m pip install -r requirements.txt` (matplotlib for the chart, Pillow for the video;
the pipeline itself uses only the standard library), ffmpeg for the video, Node 22+ for screenshots, and:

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
bash tools/run_all.sh 1 2 3 4 5 6 7 8 9 10       # the measured set: 10 seeds x 2 modes
py tools/meko_counter.py                         # Meko's own savings counters -> docs/meko-counter.json
py -m pindesk score                              # every runs/baseline-s<N> and runs/meko-s<N> -> docs/RESULTS.md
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
