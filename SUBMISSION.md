# ContextCon: Remember Everything, submission

Deadline: 17 Jan 2027, 23:59 PT (18 Jan 2027, 11:59 Baku). Page:
https://www.hackerearth.com/community/challenges/hackathon/contextcon-remember-everything/

The fields below follow the challenge's Submission Guide (read 17 Dec 2026). The live form, behind "Submit Now"
after sign-in, has not been read yet: check it against this list before filling it in.

## Theme

Theme 08: Token Efficiency. This is the only theme claimed; the guide says to select one theme per submission.
The build is also eligible for the Best use of shared memory prize.

## Project name

PinDesk: four agents that audit release downloads and remember

## 1. Video URL (under 5 minutes)

VIDEO_URL (upload `video/pindesk-demo.mp4`: 4:12, 1920x1080, captions only, no voice; rebuild with `py video/render_demo.py video/frames video/pindesk-demo.mp4`)

## 2. Presentation (file upload)

`docs/PinDesk-slides.pdf`

## 3. Demo link

DEMO_URL (the static site in `site/`, served by GitHub Pages once the repository is public:
https://emilhuseyn.github.io/contextcon-meko/)

## 4. Repository URL

https://github.com/emilhuseyn/contextcon-meko (private until Emil approves making it public)

## 5. Documentation (optional)

- Architecture and every Meko feature used: `docs/ARCHITECTURE.md`
- Methodology: `docs/METHODOLOGY.md`
- Results (token, latency, cost and quality metrics; 10 runs per mode, each run covers all 21 repositories): `docs/RESULTS.md`
- Audit report example: `reports/meko-s1/AUDIT.md`; what the lessons changed: `reports/meko-s*/ABLATION.md`

## Short description (if the form asks for one)

PinDesk is a team of four agents (Scout, Verifier, Reviewer, Curator) that audits how open-source builds
download binaries: is each download checked against a hash or key written in the repository? Meko is the
context layer: the policy handbook is its knowledge base, the maintainer's corrections become shared memory
(promoted to collective memory when a second repository confirms them), every decision is a turn with
reasoning, plan, metadata and Meko's call trace, and every prompt and checkpoint is a Meko artifact. A
YugabyteDB ledger holds every decision, joined to its Meko turn.

Measured on 21 real repositories, 10 runs per mode (each run audits all 21) with the same model, instructions
and code: Meko cut tokens by 66.4% (7,265,364 to 2,444,700; 34,597 to 11,641 per task). Quality drops a
little: problem-site F1 0.936 without Meko and 0.921 with it, decisions matching the maintainer 91.3% and
86.6%; repository verdicts were all right with Meko. Replaying every decision that used a lesson without it
(1,192 decisions over the 10 Meko runs): the lessons fixed 142 answers and broke 53. Every one of 155
decisions in the audited run has a Meko trace; the audit report, plain-language explain pages, replay and
resume are built from that trace data.

## Before publishing

- [ ] Repository public (Emil's approval), GitHub Pages on from `site/` (or `docs/` branch setting)
- [ ] Video uploaded, link opens without sign-in
- [ ] Every link above opens in a private window
- [ ] Theme selected: 08 Token Efficiency
- [ ] Publish Now is Emil's click
