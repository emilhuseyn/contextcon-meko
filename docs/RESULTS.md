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

Mean ± standard deviation across runs. Each run audits every repository once, in an order set by its seed; both modes use the same seeds.

Token reduction with Meko: **66.4%** (7,265,364 → 2,444,700 tokens over the same tasks).

Paired by seed (10 pairs): reduction 66.3 ± 0.9% (range 65.1-67.4%); problem-site F1, Meko minus baseline, -0.014 ± 0.013, Meko equal or higher in 2 of 10 seeds.

## Paired differences, Meko minus baseline (95% confidence intervals)

Each seed gives one baseline run and one Meko run on the same repository order, so the difference is taken per seed and the interval is a Student t interval over the 10 paired differences.

| Measure | Meko minus baseline | 95% CI | Meko equal or better |
|---|---|---|---|
| Token reduction, % | 66.3 | 65.7 to 67.0 |  |
| Problem-site F1 | -0.014 | -0.024 to -0.005 | 2 of 10 |
| Decision accuracy, points | -4.7 | -6.4 to -3.0 | 1 of 10 |
| Verifier class accuracy, points | -7.1 | -10.4 to -3.7 | 0 of 10 |
| Repository verdict accuracy, points | +3.3 | +1.7 to +5.0 | 10 of 10 |
| Maintainer corrections per run | +6.1 | +3.9 to +8.3 | 1 of 10 |
| Latency per task, s | +5.0 | +4.3 to +5.7 | 0 of 10 |

What the intervals cover: the model runs at temperature 0 and a seed only changes the order of the same 21 repositories (and with it which lessons exist when each repository is audited). The 10 runs are therefore not 10 independent samples of repositories: the intervals measure run-to-run variation on this corpus (21 repositories, 131 labelled candidate lines, labelled by one person), not how the result would carry to other repositories or another labeller.

## Meko's "up to 15x", tested

The challenge quotes Meko: multi-agent systems "burn up to 15x fewer tokens" with it. On this task the measured factor is **2.97x** (7,265,364 → 2,444,700 tokens, 66.4% fewer), counted by the model server for every call.

| Scale | Baseline tokens | Meko tokens | Factor |
|---|---|---|---|
| Repository #1 of a run (mean over seeds) | 26,233 | 9,299 | 2.82x |
| Repository #5 of a run (mean over seeds) | 29,379 | 9,701 | 3.03x |
| Repository #10 of a run (mean over seeds) | 37,377 | 12,816 | 2.92x |
| Repository #15 of a run (mean over seeds) | 38,564 | 12,449 | 3.10x |
| Repository #21 of a run (mean over seeds) | 42,124 | 13,270 | 3.17x |
| First 5 repositories of a run, cumulative | 145,599 | 49,111 | 2.96x |
| First 10 repositories of a run, cumulative | 313,777 | 108,438 | 2.89x |
| First 21 repositories of a run, cumulative | 726,536 | 244,470 | 2.97x |
| Reviewer, all runs | 1,077,693 | 324,596 | 3.32x |
| Verifier, all runs | 3,904,952 | 1,280,511 | 3.05x |
| Scout, all runs | 2,220,038 | 777,749 | 2.85x |
| Curator, all runs | 62,681 | 61,844 | 1.01x |

Where the saving comes from: input. Output tokens are about the same (149,045 vs 148,347); prompt tokens fall 3.10x. The whole handbook (12,491 characters) is 81% of the context characters the baseline sends; Meko sends the best few passages instead, and the team's lessons and the repository's earlier outputs as search results rather than in full. The factor grows slowly with position in a run, because the baseline's lesson board and transcript grow while Meko's prompts stay bounded by the retrieval limits. The Curator reads only the maintainer's corrections in both modes, so it saves nothing.

Why not 15x here: the factor is capped by how much of each prompt retrieval can remove. The handbook is small (five files), and the instructions, the task text (the build file lines) and the passages that are kept form a floor that both modes pay. A larger knowledge base or a longer shared history would widen the factor; we did not inflate the handbook to show that.

Meko's own counter, for calibration: over the 10 Meko runs its token-savings metric reports **84,212,800 tokens saved** (87.6%, 8.1x) across 2,858 searches; the measured saving is 4,820,664 tokens, 17.5 times smaller. Meko compares each search with sending the whole knowledge base, which its metrics size at 1,000 tokens per indexed chunk (34 chunks of 12,483 bytes in `meko-s1` count as 34,000 tokens). The table above counts what the model actually received. Source: `docs/meko-counter.json`, written by `py tools/meko_counter.py` from Meko's `/datapacks/:id/metrics`.

## Quality in detail

Final class of every download site the Scout found, against the maintainer's label, summed over all runs (rows: label; columns: the team's answer).

| Label | Mode | NONE | SAME_ORIGIN | PINNED |
|---|---|---|---|---|
| NONE | baseline | 543 | 0 | 12 |
| NONE | meko | 498 | 49 | 3 |
| SAME_ORIGIN | baseline | 0 | 40 | 0 |
| SAME_ORIGIN | meko | 5 | 33 | 2 |
| PINNED | baseline | 10 | 7 | 103 |
| PINNED | meko | 3 | 17 | 100 |

- Unsafe downloads called PINNED (the costly miss): baseline 12, Meko 5.
- Pinned downloads flagged as a problem (a false alarm): baseline 17, Meko 20.
- NONE called SAME_ORIGIN: baseline 0, Meko 49. Both classes are problem sites, so this lowers Verifier class accuracy and adds maintainer corrections but not problem-site F1. Meko makes 50 more wrong classes than the baseline in all; this confusion is 49 of them.
- Repository verdicts: 17 of 21 repositories are FAIL by the labels, so always answering FAIL would score 81%. Wrong verdicts over all runs: baseline 7 (postgres: PASS said FAIL), Meko 0 (none). Every wrong verdict is on postgres.

## Post-hoc variant: Meko v2

Declared in `docs/METHODOLOGY.md` before its runs and designed after seeing v1's errors on this same corpus, so it is not a clean test. 10 runs (seeds 1, 2, 3, 4, 5, 6, 7, 8, 9, 10), compared with the same baseline runs. v1 stays the measured result.

| | Baseline (no Meko) | Meko v1 (measured) | Meko v2 (post-hoc) |
|---|---|---|---|
| Tokens per task | 34,597 ± 985 | 11,641 ± 225 | 12,142 ± 191 |
| Latency per task, s | 12.8 ± 0.9 | 17.8 ± 1.2 | 17.9 ± 0.8 |
| Problem-site F1 | 0.936 ± 0.018 | 0.921 ± 0.016 | 0.921 ± 0.011 |
| Decision accuracy | 0.913 ± 0.018 | 0.866 ± 0.025 | 0.834 ± 0.016 |
| Verifier class accuracy | 0.959 ± 0.026 | 0.889 ± 0.038 | 0.853 ± 0.020 |
| Repository verdict accuracy | 0.967 ± 0.023 | 1.000 ± 0.000 | 0.986 ± 0.023 |
| Maintainer corrections per run | 11.4 ± 2.4 | 17.5 ± 3.2 | 21.8 ± 2.1 |
| Fewer tokens than the baseline (mean tokens per task) | | 66.4% (2.97x) | 64.9% (2.85x) |

Paired by seed, 95% intervals:

| Measure | v2 minus baseline | v2 minus v1 |
|---|---|---|
| Problem-site F1 | -0.014 (-0.029 to +0.000) | +0.000 (-0.013 to +0.013) |
| Decision accuracy, points | -7.9 (-9.8 to -6.1) | -3.3 (-5.2 to -1.3) |
| Verifier class accuracy, points | -10.6 (-13.0 to -8.2) | -3.5 (-6.3 to -0.8) |
| Maintainer corrections per run | +10.4 (+7.9 to +12.9) | +4.3 (+1.7 to +6.9) |
| Tokens per task | -22,455 (-23,159 to -21,750) | +501 (+327 to +675) |

v2 Verifier, summed over its runs: NONE called SAME_ORIGIN 87 times (v1: 49), unsafe downloads called PINNED 4 (v1: 5), wrong repository verdicts 3.

![Tokens against quality](frontier.png)

### Why v2 did worse

v2 was meant to fix v1's main error (unchecked downloads called SAME_ORIGIN) and made it more common. What its Verifier was shown, against v1 on the same seeds:

| Verifier prompts that carried | v1 | v2 |
|---|---|---|
| A SAME_ORIGIN passage of the handbook | 100% | 93% |
| "How to tell SAME_ORIGIN from PINNED quickly" | 0% | 64% |
| "NONE: common shapes" | 0% | 100% |
| "grep of a literal hash" (a PINNED idiom) | 59% | 5% |
| At least one team lesson | 95% | 29% |

Both changes contributed, and they were made together, so their shares cannot be separated exactly:

- The handbook passages. The rewritten search question names all three classes; it brings in "How to tell SAME_ORIGIN from PINNED quickly" and pushes out the PINNED idioms. The model then gives reasons like "the hash is fetched from the same release" for lines that fetch no hash. Lines labelled NONE that v2 called SAME_ORIGIN in most runs: vault-config-operator Makefile:747 (10 of 10; v1's own prompt with its lessons removed answers NONE in 10 of 10 replays), gonka inference-chain/Makefile:261 (10 of 10; v1's own prompt with its lessons removed answers NONE in 0 of 10 replays), gonka inference-chain/Makefile:278 (10 of 10; v1's own prompt with its lessons removed answers NONE in 10 of 10 replays), gaia contrib/devtools/Makefile:106 (10 of 10; v1's own prompt with its lessons removed answers NONE in 5 of 9 replays).
- The 0.5 floor on lessons. It hid most of them (the last row above). On lines labelled NONE, v2's Verifier answered SAME_ORIGIN in 80 of 383 decisions without a lesson (21%) and 7 of 173 with one (4%; not a controlled comparison, since lessons exist only for some lines). The lessons v2 kept were more precise in the replay (fixed 93, broke 13 of 442; v1: fixed 142, broke 53 of 1192), but there were far fewer of them.
- A further variant tuned on the same 21 repositories would be a third look at the same data. We stop here and keep v1 as the result.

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
