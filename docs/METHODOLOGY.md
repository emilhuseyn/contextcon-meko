# Methodology

How the numbers in [RESULTS.md](RESULTS.md) were measured, and what they do and do not show.

## Question

Does Meko, used as the context layer of a four-agent team, cut the tokens the team spends on the same work, and
what does it do to latency, cost and quality?

## Task

One task is the audit of one repository: Scout over each build file, Verifier over each download site the Scout
found, Reviewer over the repository, then the maintainer's review and Curator. A run audits all 21 repositories of
`corpus/repos.json` once, in an order set by its seed (`random.Random(seed).shuffle`). Seeds 1, 2 and 3 were run in
both modes, so each mode has 3 runs × 21 tasks = 63 tasks, and each run order is the same in both modes.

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
  per task and per run. No estimates.
- **Latency**: wall-clock time per task, from the start of the Scout to the end of the Curator, including every
  Meko call (`meko_ms` is reported separately).
- **Cost**: tokens priced at a reference API rate, $3 per million input tokens and $15 per million output tokens.
  The runs ran on a local model and cost nothing.
- **Quality**, against the 131 hand labels:
  - *Problem-site F1* (headline): a problem site is a download that is not PINNED. Predicted when the Scout calls
    the line a download and the final class is not PINNED.
  - *Decision accuracy*: share of candidate lines where (download?, class) matches the label.
  - *Repository verdict accuracy*, *Scout F1*, *Verifier class accuracy*.
- Mean ± standard deviation across the 3 runs of each mode.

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

## Reproduce

```
py -m pindesk run --mode baseline --seed 1      # and seeds 2, 3
py -m pindesk run --mode meko --seed 1          # and seeds 2, 3   (tools/run_all.sh 1 2 3 does all six)
py -m pindesk score                             # docs/RESULTS.md, docs/results.json, docs/tokens-by-scale.png
```

The code version of the measured runs is in `runs/CODE_VERSION`.
