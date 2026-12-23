# ContextCon: Remember Everything, submission

Page: https://www.hackerearth.com/community/challenges/hackathon/contextcon-remember-everything/
(rules and submission guide re-read on 23 Dec 2026).

**Deadline: publish before 17 Jan 2027, 21:30 Baku (17:30 UTC).** The two official pages disagree. The challenge
page's own data closes the hackathon at `2027-01-17T17:30:00Z`, while the landing page
(hackerearth.com/lp/challenges/contextcon) counts down to 17 Jan 23:59 PT (18 Jan 11:59 Baku). The form is on the
challenge page, so the earlier time is the one to trust. A published submission can still be edited until the
deadline.

What the rules ask for: a video under 5 minutes, given as a URL; a presentation, uploaded as a file; a demo link;
a public or open-source repository with setup and run instructions; documentation (optional). The entrant must be
18 or older; teams are 1-4 people. The pages set no licence or AI-use rule. The repository is Apache-2.0, like Meko.

Every field is filled in below. The repository is public and the demo site is live (23 Dec). The form fields
below follow the live HackerEarth form as it was on 23 Dec.

## Theme (select one)

Challenge 8: Do More with Fewer Tokens (Token efficiency). This is the only theme claimed. The special awards
(Best use of shared memory, People's choice) are open to every theme and need no separate entry.

## Project name

PinDesk: four agents that audit release downloads and remember

## Tagline (if the form asks for one)

Four agents audit how open-source builds download binaries. With Meko as the context layer they used 2.97x fewer
tokens over 210 audits, measured against a baseline.

## 1. Video URL (under 5 minutes)

https://youtu.be/WXHnfik6bYs

File to upload: `video/pindesk-demo.mp4`. It runs 3:57 at 1920x1080 and 30 fps, with captions and no voice. Rebuild
it with `py video/render_demo.py video/frames video/pindesk-demo.mp4`.

## 2. Presentation (file upload)

`docs/PinDesk-slides.pdf` (13 slides, 0.36 MB)

## 3. Demo link

https://emilhuseyn.github.io/contextcon-meko/

This is the static site in `site/`, deployed to GitHub Pages by `.github/workflows/pages.yml` (run it again from the
Actions tab after any change to `site/`).

## 4. Repository URL

https://github.com/emilhuseyn/contextcon-meko

## 5. Source Code (file upload, required by the form)

A zip of the repository at the submitted commit, made with
`git archive --format=zip --prefix=contextcon-meko/ -o contextcon-meko-src.zip HEAD` (about 3.4 MB). It holds
exactly what the public repository holds.

## 6. Instructions to Run (form field)

Setup: Python 3.11+ (`py -m pip install -r requirements.txt`), a local Meko (`meko start`), a model behind an
OpenAI-compatible API (the runs used LM Studio with qwen/qwen3-4b), and YugabyteDB in Docker for the ledger. The
README's Setup section has the exact commands and environment variables.

Run one audit without and with Meko: `py -m pindesk run --mode baseline --seed 1` and
`py -m pindesk run --mode meko --seed 1`. The measured set is `bash tools/run_all.sh 1 2 3 4 5 6 7 8 9 10`. Score
every run with `py -m pindesk score` (writes docs/RESULTS.md), load the ledger with `py -m pindesk ledger`, and
inspect a run with `py -m pindesk audit meko-s1`, `py -m pindesk explain meko-s1 <decision>` and
`py -m pindesk replay meko-s1 <decision> --without-memory`. All 30 measured runs (10 baseline, 10 Meko, 10 Meko v2) are committed under runs/, so
scoring and the reports work without rerunning the models.

## 7. Documentation (optional)

If the field takes a link, use https://github.com/emilhuseyn/contextcon-meko#readme

If it takes text, paste:

Architecture and every Meko feature used: docs/ARCHITECTURE.md. How we measured and scored quality:
docs/METHODOLOGY.md. Results (total tokens, tokens per task, latency, cost and quality, 10 runs per mode, each run
covering all 21 repositories, with paired 95% intervals and the reduction by scale): docs/RESULTS.md. How lessons
are shared, promoted and replayed: docs/MEMORY.md. An audit report built from Meko trace data:
reports/meko-s1/AUDIT.md. All of these are in https://github.com/emilhuseyn/contextcon-meko

## Description (paste)

PinDesk is a team of four agents (Scout, Verifier, Reviewer, Curator) that audits how open-source builds
download binaries: is each download checked against a hash or key written in the repository? Meko is the
context layer. The policy handbook is its knowledge base. The maintainer's corrections become shared memory, and
are promoted to collective memory when a second repository confirms them. Every decision is a Meko turn with
reasoning, plan, metadata and Meko's call trace, and every prompt and checkpoint is a Meko artifact. A
YugabyteDB ledger holds every decision, joined to its Meko turn.

Measured on 21 real repositories, 10 runs per mode (each run audits all 21) with the same model, instructions
and code: Meko cut tokens 2.97x, by 66.4% (7,265,364 to 2,444,700; 34,597 to 11,641 per task), against Meko's
"up to 15x"; the factor rises from 2.82x on a run's first repository to 3.17x on its 21st. Quality is not
equal and the write-up says so: paired by seed, problem-site F1 is 0.014 lower with Meko (95% CI 0.005-0.024)
and Verifier class accuracy 7.1 points lower, mostly from one confusion (NONE called SAME_ORIGIN); Meko
called fewer unsafe downloads PINNED (5 against 12) and got every repository verdict right. A post-hoc v2,
declared before its 10 runs, tried to close the gap and widened it (Verifier 85.3% vs v1's 88.9%); the measured
cause is in the results, and v1 stays the result. Replaying every decision that used a lesson without it
(1,192 decisions over the 10 Meko runs): the lessons fixed 142 answers and broke 53. Every one of 155
decisions in the audited run has a Meko trace; the audit report, plain-language explain pages, replay and
resume are built from that trace data.

## Tech stack (if asked)

Python 3.13 (standard library plus matplotlib and Pillow for charts and video), Meko 1.20261215.0 (local, MCP and
REST), YugabyteDB 2026.1 (YSQL ledger), qwen3-4b on LM Studio (local GPU), GitHub Pages.

## YouTube upload

- Title: `PinDesk: testing Meko's "up to 15x fewer tokens" with four agents (ContextCon 2026, Challenge 8)`
- Visibility: Unlisted (anyone with the link can watch, and the video is not listed on the channel). Choose Public
  instead if you want it to collect views for People's choice.
- Audience: No, it's not made for kids. Altered or synthetic content: No. The video is rendered from real run data
  and screenshots, with no people or real events depicted.
- Category: Science & Technology. Video language: English.
- Description:

```
PinDesk: four agents (Scout, Verifier, Reviewer, Curator) audit how 21 open-source builds download binaries, with Meko as the shared context layer. ContextCon: Remember Everything (HackerEarth, Yugabyte), Challenge 8: Do More with Fewer Tokens.

Measured over 10 runs per mode, each run covering all 21 repositories: 2.97x fewer tokens with Meko (66.4%), against Meko's "up to 15x". Quality is not equal, and the video shows where it drops.

No voice: every number, line and screenshot comes from the measured runs or from Meko's own web UI.

Code and data: https://github.com/emilhuseyn/contextcon-meko
Results, audit report, explain pages: https://emilhuseyn.github.io/contextcon-meko/

0:00 Title and the problem
0:19 The four agents
0:31 Every decision is a Meko turn
0:51 Same task, two context layers
1:06 The same 21 audits, side by side
1:34 Results
1:52 Meko's "up to 15x", tested
2:06 What the saving cost in quality
2:21 Post-hoc v2: tokens against quality
2:33 Reduction at different scales
2:43 Shared and collective memory
2:59 Did the shared memory matter? (replay)
3:13 Explain a decision, audit report
3:30 Resume, YugabyteDB ledger, summary
```

Every chapter is at least 10 seconds long, as YouTube requires.

## Before publishing

1. Done 23 Dec: the repository is public.
2. Done 23 Dec: GitHub Pages from the "pages" workflow; the demo site opens.
3. `video/pindesk-demo.mp4` uploaded to YouTube as https://youtu.be/WXHnfik6bYs, visibility Public.
4. Open every link above in a signed-out window.
5. On HackerEarth: My Dashboard, New Submission, select Challenge 8, paste the fields, upload
   `docs/PinDesk-slides.pdf` and the source zip, then Submit, before 17 Jan, 21:30 Baku.
