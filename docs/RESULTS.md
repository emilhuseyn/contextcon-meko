# Results

Model: `qwen/qwen3-4b` (local, LM Studio, temperature 0). Cost at a reference API price of $3 per million input tokens and $15 per million output tokens; the runs themselves cost nothing.

| | Baseline (no Meko) | Meko |
|---|---|---|
| Runs (seeds) × repositories | 3 × 21 = 63 tasks | 3 × 21 = 63 tasks |
| Total tokens, all runs | 2,205,810 | 733,302 |
| Tokens per run | 735,270 ± 1,414 | 244,434 ± 7,741 |
| Tokens per task (repository) | 35,013 ± 67 | 11,640 ± 369 |
| Model calls per run | 155.7 ± 1.5 | 157.0 ± 2.6 |
| Latency per task, s (wall clock) | 12.5 ± 0.2 | 16.9 ± 0.9 |
| of which model, s | 12.5 ± 0.2 | 10.5 ± 0.4 |
| of which Meko calls, s | 0.0 ± 0.0 | 6.4 ± 0.7 |
| Cost per task, USD (reference price) | 0.1136 ± 0.0003 | 0.0433 ± 0.0012 |
| Cost per run, USD (reference price) | 2.385 ± 0.006 | 0.909 ± 0.025 |
| Quality: problem-site F1 | 0.922 ± 0.013 | 0.914 ± 0.028 |
| Problem-site precision | 0.891 ± 0.003 | 0.862 ± 0.029 |
| Problem-site recall | 0.956 ± 0.025 | 0.972 ± 0.035 |
| Decision accuracy (agrees with maintainer) | 0.901 ± 0.008 | 0.870 ± 0.033 |
| Repository verdict accuracy | 0.952 ± 0.000 | 1.000 ± 0.000 |
| Scout F1 (download detection) | 0.941 ± 0.006 | 0.932 ± 0.019 |
| Verifier class accuracy | 0.944 ± 0.024 | 0.906 ± 0.031 |
| Maintainer corrections per run | 13.0 ± 1.0 | 17.0 ± 4.4 |
| Lessons added per run | 12.7 ± 0.6 | 13.3 ± 1.5 |
| Lessons promoted to collective memory per run | 0.0 ± 0.0 | 3.0 ± 1.0 |

Token reduction with Meko: **66.8%** (2,205,810 → 733,302 tokens over the same tasks).

Mean ± standard deviation across runs. Each run audits every repository once, in an order set by its seed; both modes use the same seeds.

## By agent (tokens per run)

| Agent | baseline | meko |
|---|---|---|
| scout | 224,141 ± 2,316 | 77,624 ± 934 |
| verifier | 395,345 ± 4,268 | 128,857 ± 5,865 |
| reviewer | 108,540 ± 1,402 | 32,257 ± 1,258 |
| curator | 7,245 ± 162 | 5,695 ± 751 |

## Runs

| Run | Mode | Seed | Tasks | Tokens | Problem F1 | Corrections | Latency/task s |
|---|---|---|---|---|---|---|---|
| baseline-s1 | baseline | 1 | 21 | 736,866 | 0.937 | 12 | 12.4 |
| baseline-s2 | baseline | 2 | 21 | 734,769 | 0.919 | 14 | 12.4 |
| baseline-s3 | baseline | 3 | 21 | 734,175 | 0.911 | 13 | 12.7 |
| meko-s1 | meko | 1 | 21 | 240,254 | 0.945 | 12 | 16.1 |
| meko-s2 | meko | 2 | 21 | 253,366 | 0.908 | 19 | 18.0 |
| meko-s3 | meko | 3 | 21 | 239,682 | 0.889 | 20 | 16.7 |

![Tokens by scale](tokens-by-scale.png)
