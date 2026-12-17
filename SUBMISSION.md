# ContextCon: Remember Everything, submission

Deadline: 17 Jan 2027, 23:59 PT (18 Jan 2027, 11:59 Baku). Page:
https://www.hackerearth.com/community/challenges/hackathon/contextcon-remember-everything/

The fields below follow the challenge's Submission Guide (read 17 Dec 2026). The live form, behind "Submit Now"
after sign-in, has not been read yet: check it against this list before filling it in.

## Theme

Theme 08: Token Efficiency (primary). The build also covers Theme 07 (Auditability) and the Best use of shared
memory prize; the guide says to select one theme per submission.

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
- Results (token and quality metrics, 3 seeds × 2 modes): `docs/RESULTS.md`
- Audit report example: `reports/meko-s1/AUDIT.md`; what the lessons changed: `reports/meko-s*/ABLATION.md`

## Short description (if the form asks for one)

PinDesk is a team of four agents (Scout, Verifier, Reviewer, Curator) that audits how open-source builds
download binaries: is each download checked against a hash or key written in the repository? Meko is the
context layer: the policy handbook is its knowledge base, the maintainer's corrections become shared memory
(promoted to collective memory when a second repository confirms them), every decision is a turn with
reasoning, plan, metadata and Meko's call trace, and every prompt and checkpoint is a Meko artifact. A
YugabyteDB ledger holds every decision, joined to its Meko turn.

Measured on 21 real repositories, 3 runs per mode with the same model, instructions and code: Meko cut tokens
by 66.8% (2,205,810 to 733,302), problem-site F1 0.922 without Meko and 0.914 with it. Replaying every decision
that used a lesson without it: the lessons fixed 48 answers and broke 15. Every one of 155 decisions in the
audited run has a Meko trace; the audit report, plain-language explain pages, replay and resume are built
from that trace data.

## Before publishing

- [ ] Repository public (Emil's approval), GitHub Pages on from `site/` (or `docs/` branch setting)
- [ ] Video uploaded, link opens without sign-in
- [ ] Every link above opens in a private window
- [ ] Theme selected: 08 Token Efficiency
- [ ] Publish Now is Emil's click
