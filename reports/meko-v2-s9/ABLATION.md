# What the team's lessons changed: run `meko-v2-s9`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (49 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 49 |
| Answer changed | 9 |
| Lessons made it right (wrong without them) | 8 |
| Lessons made it wrong (right without them) | 1 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 44 / 37 |
| Prompt tokens the lessons cost, in total | 5,703 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `onepassword-operator:verify:Makefile:347` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an opm binary from a release URL: a download site, class NONE. th |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | curl command fetching JSON data from a chain registry URL for peer seeds: not a download s |
| `osmosis:verify:Dockerfile:34` | NONE | SAME_ORIGIN ✓ | SAME_ORIGIN | ADD command downloading a binary from a release URL with a literal hash checked via sha256<br>curl command downloading a binary from a release URL without hash check: a download site,  |
| `prometheus:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an install script from a GitHub release URL: a download site, cla |
| `python:scout:3.12/slim-bookworm/Dockerfile` | 63 ✓ | 63, 65 | 63 | wget command downloading a signature file from a URL: not a download site. signature files |
| `gaia:scout:contrib/statesync.bash` | 37 ✓ | 37, 59 | 37 | curl command fetching JSON data from a chain registry URL for peer seeds: not a download s |
| `gaia:verify:Dockerfile:18` | PINNED ✓ | SAME_ORIGIN | PINNED | ADD command downloading a binary from a release URL with a literal hash checked via sha256<br>wget command downloading a binary from a release URL with checksums.txt fetched from same <br>curl command downloading a binary from a release URL without hash check: a download site,  |
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | curl command fetching JSON data from a chain registry URL for peer seeds: not a download s |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an install script from a GitHub URL without hash check: a downloa |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-v2-s9`.
