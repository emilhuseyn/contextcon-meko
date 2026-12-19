# Methodology

How the numbers in [RESULTS.md](RESULTS.md) were measured, and what they do and do not show.

## Question

Does Meko, used as the context layer of a four-agent team, cut the tokens the team spends on the same work, and
what does it do to latency, cost and quality?

## Task

One task is the audit of one repository: Scout over each build file, Verifier over each download site the Scout
found, Reviewer over the repository, then the maintainer's review and Curator. A run audits all 21 repositories of
`corpus/repos.json` once, in an order set by its seed (`random.Random(seed).shuffle`). Seeds 1 to 10 were run in
both modes, so each mode has 10 runs × 21 tasks = 210 tasks, and each run order is the same in both modes. Baseline
and Meko runs alternated (baseline-s4, meko-s4, baseline-s5, ...), so any drift of the machine hits both modes.

Seeds 1-3 were run first (17 Dec) and were the measured set at first. Seeds 4-10 were added on 18 Dec to reach 10
runs per mode, with the same model, prompts, settings and decision code; nothing was tuned in between. The only code
change between the two sets is that a Meko run's checkpoint also stores which lessons were promoted, so that resume
can restore it; it does not change any prompt or decision. Every one of the 14 added runs was checked to start and
end on AC power, since on battery the laptop GPU throttles and latency would not be comparable. `docs/RESULTS.md`
reports both sets and all 10 seeds side by side.

## What is held fixed

- Model: `qwen/qwen3-4b` (Q4_K_M) in LM Studio on one laptop GPU (RTX 5070 Laptop, 8 GB), context 24,832 tokens,
  one request at a time, temperature 0, `/no_think`, JSON-schema constrained output (`pindesk/llm.py`).
- Agent instructions and task text (`pindesk/agents.py`): identical in both modes. The task text holds the code:
  for each candidate line, the block around it and the lines that set the variables it uses, found by
  deterministic code (`pindesk/sites.py`). Both modes see exactly the same code.
- The maintainer's review (`corpus/labels.csv`), applied after a repository is scored, in both modes.
- The repository verdict follows from the final classes by the handbook's rule, in both modes; the Reviewer's own
  verdict is recorded beside it.

## What differs (the context layer, `pindesk/context.py`)

| | Baseline (no Meko) | Meko |
|---|---|---|
| Policy | the whole handbook (5 files, about 3,200 tokens) in every call | `context_search` over the knowledge base: up to 4 passages, with the query phrased as the policy question |
| Lessons | every lesson so far (blackboard) in every call | `context_search` over shared memory: up to 3 lessons |
| Earlier work | the repository's transcript (every earlier agent output for it) in every call except the Curator's | none in the prompt; handoffs read back from the upstream agent's Meko conversation |
| Learning | lessons appended to the blackboard | `memory_add`; promotion to collective memory when a second repository confirms a lesson |
| Curator's context | every lesson so far, and the corrections | the 3 most similar lessons (`memory_search`), and the corrections |

The baseline is the common way to share context in a multi-agent pipeline without a context layer: shared
documents, a shared notes board and a shared transcript in every prompt. It is not a strawman: it is the
configuration that gives the model the most information, and its quality is the reference.

## Measures

- **Tokens**: `prompt_tokens` and `completion_tokens` from the model server's `usage` field for every call, summed
  per task and per run. No estimates. Each decision's counts are also stored in its Meko turn metadata and shown,
  with the cost, on its explain page. Meko's own usage view (`/datapacks/:id/usage`) shows 0 model tokens: its call
  log has `input_tokens` and `output_tokens` columns, filled by a `track_token_usage` tool, but Meko local
  1.20261215.0 does not offer that tool (40 tools in `tools/list`; a call returns `unknown tool`).
- **Latency**: wall-clock time per task, from the start of the Scout to the end of the Curator, including every
  Meko call (`meko_ms` is reported separately).
- **Cost**: tokens priced at the Anthropic API list price of Claude Sonnet 4.6, $3 per million input tokens and $15
  per million output tokens, as a public reference (the same price in `pindesk/llm.py`, overridable with
  `PINDESK_PRICE_IN` and `PINDESK_PRICE_OUT`); the local runs cost nothing. The counts are the qwen3 tokenizer's, so
  a Claude tokenizer would give somewhat different absolute numbers. Both modes are counted the same way, so the
  reduction, a ratio of two such counts, should move much less than the absolute numbers; we did not measure it with
  another tokenizer.
- **Quality**, against the 131 hand labels:
  - *Problem-site F1* (headline): a problem site is a download that is not PINNED. Predicted when the Scout calls
    the line a download and the final class is not PINNED.
  - *Decision accuracy*: share of candidate lines where (download?, class) matches the label.
  - *Repository verdict accuracy*, *Scout F1*, *Verifier class accuracy*.
- Mean ± standard deviation across the 10 runs of each mode. Every quality and cost measure is also compared per
  seed (Meko run minus baseline run on the same order) with a two-sided 95% Student t interval over the 10 paired
  differences (`docs/RESULTS.md`, "Paired differences").
- **Effective sample**: the model runs at temperature 0, and a seed only reorders the same 21 repositories (which
  changes which lessons exist when each repository is audited). The 10 runs are not 10 independent samples: the
  intervals cover run-to-run variation on this corpus, which has 131 labelled candidate lines labelled by one person.
  They say nothing about other repositories or another labeller.

## Scale

Two views in `docs/tokens-by-scale.png`: cumulative tokens as more repositories are audited, and tokens per
repository by position in the run. The baseline grows with the blackboard and the transcript; Meko's prompts stay
bounded by the retrieval limits. Larger handbooks or more lessons widen the gap; we did not inflate the handbook to
show this.

## Limits

- One small local model. A larger model would read long prompts better, which may narrow the quality gap; the token
  gap comes from what is sent, not from the model.
- Meko runs locally (SQLite + sqlite-vec, CPU reranker in WSL). Its search adds about a second per decision on this
  machine, and on a local GPU prompt tokens are cheap, so Meko mode is slower here. With a hosted model, where
  latency grows with prompt size, the balance shifts; we did not measure that.
- The corpus is 21 repositories in 4 families, chosen to share patterns so that lessons can transfer. Labels are by
  one person.
- Temperature 0 makes each run close to deterministic for a given context; variance across seeds comes from the
  order of repositories, which changes what has been learned when.

## Post-hoc variant: Meko v2 (declared before its runs)

The measured configuration above (v1) does not keep quality equal: its Verifier calls NONE downloads SAME_ORIGIN
(49 times over 10 runs) and some lessons are injected at low match scores. After an outside review of v1's results
we defined v2, a separate mode (`--mode meko-v2`, runs `meko-v2-s<N>`). v1's runs, numbers and code path are kept
unchanged; v2 is reported next to them, never in their place, and it is post-hoc: it was designed after seeing
v1's errors on this same corpus, so its numbers are not a clean test.

What v2 changes, all in the Meko context layer (`pindesk/context.py`, `pindesk/pipeline.py`):

1. **Verifier search question**: v1 asks whether the file is checked "against a pinned hash, a signature with a
   pinned key, a checksum from the same release, or not at all"; v2 names the shapes of all three classes.
2. **Pinned passage**: v1's Verifier never retrieved the handbook's "NONE: common shapes" passage (0 of 796
   Verifier decisions), and the v2 question alone did not change that. v2 finds that passage once per run in
   Meko's knowledge base and adds it to every Verifier decision.
3. **Lessons below a match score of 0.5 are not shown** (v1 showed the top 3 whatever their score; the median
   score of a shown lesson was 0.32).
4. **Promoted lessons get their own slots** (up to 3, same 0.5 floor) instead of competing with handbook passages
   for the 4 handbook slots.
5. **No duplicate lessons from one repository**: a lesson the same repository already taught (similarity 0.85 or
   more) is not stored again.

How it was fixed: the settings above were set from the review's suggestions and the v1 error analysis. Two smoke
runs on two repositories (alertmanager, juno) checked the code path; the first showed that change 1 alone did not
retrieve the passage, so change 2 was added. Nothing was changed after that. v2 then runs once on seeds 1-10
against the same baseline runs (the baseline code path is unchanged), followed by the same lesson ablation.

One restart, not a method change: the first attempt at v2 seed 1 stopped at repository 11 of 21 when the model
server answered one request with HTTP 400 (the laptop had just moved between battery and mains). That attempt and
its Meko datapack were deleted, the model client was changed to retry a failed request after a pause and log the
server's error text (`pindesk/llm.py`; prompts, settings and scoring unchanged), and seed 1 was run again from
the start.

## Reproduce

```
py -m pip install -r requirements.txt
bash tools/run_all.sh 1 2 3 4 5 6 7 8 9 10      # all 20 runs, as runs/baseline-s<N> and runs/meko-s<N>
py tools/meko_counter.py                        # Meko's own savings counters -> docs/meko-counter.json
py -m pindesk score                             # scores every runs/baseline-s<N> and runs/meko-s<N>:
                                                # docs/RESULTS.md, docs/results.json, docs/tokens-by-scale.png
```

`tools/run_all.sh` stops if any `runs/<mode>-s<N>` it would write already exists, and `pindesk run` refuses to
append to a run that has results (use `--resume`, or a new `--run-id`); the run files are append-only, so a reused
ID would mix two runs. `py -m pindesk score runs/<a> runs/<b> ...` scores a chosen set instead.

Versions used for the measured runs:

| Part | Version |
|---|---|
| Pipeline code | `runs/CODE_VERSION` (git commit per seed set) |
| Meko | 1.20261215.0 (commit 073f3bb), local, in WSL Ubuntu 24.04; the only Meko version installed |
| Model | `qwen/qwen3-4b`, GGUF Q4_K_M (lmstudio-community/Qwen3-4B-GGUF), context 32,768, parallel 1, temperature 0 |
| Model server | LM Studio, llama.cpp CUDA 12 runtime 2.87.0 (installed 17 Dec 2026 before the first run; selected now) |
| YugabyteDB | `yugabytedb/yugabyte` 2026.1.3.3 |
| Python | 3.13.7; matplotlib 3.11.1, Pillow 13.0.0 |
| GPU | NVIDIA RTX 5070 Laptop; the 14 runs of seeds 4-10 were checked to run on mains power (seeds 1-3 were not logged) |

New runs also write the Python, Meko and model-server versions into `runs/<id>/meta.json` (`versions`).
