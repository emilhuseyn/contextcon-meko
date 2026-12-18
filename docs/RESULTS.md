# Results

Each run audits all 21 repositories of the corpus once (one task = one repository). Each mode has 10 runs, seeds 1-10; a seed sets the repository order, and both modes use the same seeds and the same inputs.

Model: `qwen/qwen3-4b` (local, LM Studio, temperature 0). Cost is estimated at the Anthropic API list price of Claude Sonnet 4.6, $3 per million input tokens and $15 per million output tokens, as a reference; the local runs themselves cost nothing.

| | Baseline (no Meko) | Meko |
|---|---|---|
| Runs (seeds) × repositories | 10 × 21 = 210 tasks | 10 × 21 = 210 tasks |
| Total tokens, all runs | 7,265,364 | 2,444,700 |
| Tokens per run | 726,536 ± 20,691 | 244,470 ± 4,732 |
| Tokens per task (repository) | 34,597 ± 985 | 11,641 ± 225 |
| Model calls per run | 154.8 ± 2.4 | 157.1 ± 2.1 |
| Latency per task, s (wall clock) | 12.8 ± 0.9 | 17.8 ± 1.2 |
| of which model, s | 12.8 ± 0.8 | 10.8 ± 0.4 |
| of which Meko calls, s | 0.0 ± 0.0 | 7.0 ± 0.9 |
| Cost per task, USD (reference price) | 0.1123 ± 0.0031 | 0.0434 ± 0.0009 |
| Cost per run, USD (reference price) | 2.358 ± 0.065 | 0.911 ± 0.018 |
| Quality: problem-site F1 | 0.936 ± 0.018 | 0.921 ± 0.016 |
| Problem-site precision | 0.903 ± 0.019 | 0.874 ± 0.021 |
| Problem-site recall | 0.972 ± 0.027 | 0.975 ± 0.024 |
| Decision accuracy (agrees with maintainer) | 0.913 ± 0.018 | 0.866 ± 0.025 |
| Repository verdict accuracy | 0.967 ± 0.023 | 1.000 ± 0.000 |
| Scout F1 (download detection) | 0.944 ± 0.009 | 0.937 ± 0.013 |
| Verifier class accuracy | 0.959 ± 0.026 | 0.889 ± 0.038 |
| Maintainer corrections per run | 11.4 ± 2.4 | 17.5 ± 3.2 |
| Lessons added per run | 10.7 ± 2.4 | 14.1 ± 2.7 |
| Lessons promoted to collective memory per run | 0.0 ± 0.0 | 4.5 ± 1.6 |

Token reduction with Meko: **66.4%** (7,265,364 → 2,444,700 tokens over the same tasks).

Paired by seed (10 pairs): reduction 66.3 ± 0.9% (range 65.1-67.4%); problem-site F1, Meko minus baseline, -0.014 ± 0.013, Meko equal or higher in 2 of 10 seeds.

Mean ± standard deviation across runs. Each run audits every repository once, in an order set by its seed; both modes use the same seeds.

## By seed set

The first three seeds were the whole measured set at first; they stay here so the numbers can be compared.

| Seeds | Runs per mode | Tokens/task baseline | Tokens/task Meko | Reduction | F1 baseline | F1 Meko | Decision acc. baseline | Decision acc. Meko | Latency/task s baseline | Latency/task s Meko |
|---|---|---|---|---|---|---|---|---|---|---|
| Seeds 1-3 (first measured set) | 3 | 35,013 | 11,640 | 66.8% | 0.922 | 0.914 | 0.901 | 0.870 | 12.5 | 16.9 |
| Seeds 4-10 (added later, same code path) | 7 | 34,419 | 11,642 | 66.2% | 0.942 | 0.924 | 0.918 | 0.865 | 12.9 | 18.2 |
| All seeds 1-10 | 10 | 34,597 | 11,641 | 66.4% | 0.936 | 0.921 | 0.913 | 0.866 | 12.8 | 17.8 |

## By agent (tokens per run)

| Agent | baseline | meko |
|---|---|---|
| scout | 222,004 ± 5,021 | 77,775 ± 719 |
| verifier | 390,495 ± 13,381 | 128,051 ± 3,609 |
| reviewer | 107,769 ± 2,420 | 32,460 ± 905 |
| curator | 6,268 ± 1,440 | 6,184 ± 829 |

## Runs

| Run | Mode | Seed | Tasks | Tokens | Problem F1 | Corrections | Latency/task s |
|---|---|---|---|---|---|---|---|
| baseline-s1 | baseline | 1 | 21 | 736,866 | 0.937 | 12 | 12.4 |
| baseline-s2 | baseline | 2 | 21 | 734,769 | 0.919 | 14 | 12.4 |
| baseline-s3 | baseline | 3 | 21 | 734,175 | 0.911 | 13 | 12.7 |
| baseline-s4 | baseline | 4 | 21 | 752,640 | 0.927 | 13 | 15.3 |
| baseline-s5 | baseline | 5 | 21 | 709,010 | 0.968 | 8 | 12.5 |
| baseline-s6 | baseline | 6 | 21 | 752,872 | 0.930 | 13 | 12.8 |
| baseline-s7 | baseline | 7 | 21 | 704,875 | 0.944 | 10 | 12.2 |
| baseline-s8 | baseline | 8 | 21 | 735,783 | 0.918 | 13 | 13.2 |
| baseline-s9 | baseline | 9 | 21 | 712,131 | 0.944 | 11 | 12.7 |
| baseline-s10 | baseline | 10 | 21 | 692,243 | 0.960 | 7 | 11.9 |
| meko-s1 | meko | 1 | 21 | 240,254 | 0.945 | 12 | 16.1 |
| meko-s2 | meko | 2 | 21 | 253,366 | 0.908 | 19 | 18.0 |
| meko-s3 | meko | 3 | 21 | 239,682 | 0.889 | 20 | 16.7 |
| meko-s4 | meko | 4 | 21 | 247,470 | 0.919 | 16 | 20.1 |
| meko-s5 | meko | 5 | 21 | 241,583 | 0.929 | 15 | 18.9 |
| meko-s6 | meko | 6 | 21 | 250,816 | 0.916 | 23 | 18.4 |
| meko-s7 | meko | 7 | 21 | 245,874 | 0.922 | 19 | 17.7 |
| meko-s8 | meko | 8 | 21 | 241,198 | 0.919 | 20 | 16.7 |
| meko-s9 | meko | 9 | 21 | 243,046 | 0.928 | 15 | 18.2 |
| meko-s10 | meko | 10 | 21 | 241,411 | 0.938 | 16 | 17.2 |

![Tokens by scale](tokens-by-scale.png)
