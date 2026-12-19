# What the team's lessons changed: run `meko-v2-s8`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (43 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 43 |
| Answer changed | 12 |
| Lessons made it right (wrong without them) | 9 |
| Lessons made it wrong (right without them) | 3 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 40 / 34 |
| Prompt tokens the lessons cost, in total | 4,483 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `osmosis:verify:Dockerfile:34` | PINNED | SAME_ORIGIN ✓ | SAME_ORIGIN | ADD command downloading a binary from: a download site, class PINNED. The binary is pinned |
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | curl command fetching JSON data from a not-a-download-site: not a download site. The JSON  |
| `juno:verify:Dockerfile:36` | PINNED | SAME_ORIGIN ✓ | SAME_ORIGIN | wget command downloading a binary from: a download site, class SAME_ORIGIN. The binary is <br>ADD command downloading a binary from: a download site, class PINNED. The binary is pinned |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | curl command fetching JSON data from a not-a-download-site: not a download site. The JSON  |
| `neutron:verify:Dockerfile.builder:33` | PINNED | SAME_ORIGIN ✓ | SAME_ORIGIN | ADD command downloading a binary from: a download site, class PINNED. The binary is pinned |
| `stargaze:verify:Dockerfile:19` | PINNED ✓ | SAME_ORIGIN | PINNED | ADD command downloading a binary from: a download site, class PINNED. The binary is pinned<br>wget downloading a binary from: a download site, class SAME_ORIGIN. checksums.txt is fetch |
| `stargaze:verify:Dockerfile:20` | PINNED ✓ | SAME_ORIGIN | PINNED | ADD command downloading a binary from: a download site, class PINNED. The binary is pinned<br>wget downloading a binary from: a download site, class SAME_ORIGIN. checksums.txt is fetch |
| `stargaze:verify:scripts/get-buf.sh:7` | NONE ✓ | SAME_ORIGIN | NONE | curl command fetching JSON metadata from a version list URL: not a download site. The line<br>curl command downloading a binary from: a download site, class NONE. the binary has no che |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an install script from: a download site, class NONE. script is ex |
| `onepassword-operator:verify:Makefile:347` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading a binary from: a download site, class NONE. the binary has no che |
| `node_exporter:scout:Makefile.common` | 402, 415 ✓ | 402 | 402, 415 | curl command downloading an install script from: a download site, class NONE. script is ex |
| `node_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an install script from: a download site, class NONE. script is ex |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-v2-s8`.
