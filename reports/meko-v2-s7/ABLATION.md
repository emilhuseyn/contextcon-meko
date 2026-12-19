# What the team's lessons changed: run `meko-v2-s7`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (30 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 30 |
| Answer changed | 6 |
| Lessons made it right (wrong without them) | 6 |
| Lessons made it wrong (right without them) | 0 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 28 / 22 |
| Prompt tokens the lessons cost, in total | 2,964 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `awx-operator:verify:Makefile:206` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading an operator-sdk binary with no checksum: a download site, class |
| `redis:scout:7.2/debian/Dockerfile` | 45, 79 ✓ | 44, 45, 79 | 45, 79 | wget downloading a file from a GitHub release URL for signature verification: not a downlo |
| `stargaze:verify:Dockerfile:19` | PINNED ✓ | SAME_ORIGIN | PINNED | ADD command downloading a binary from: a download site, class PINNED. the binary is fetche |
| `stargaze:verify:Dockerfile:20` | PINNED ✓ | SAME_ORIGIN | PINNED | ADD command downloading a binary from: a download site, class PINNED. the binary is fetche |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading an install.sh script from a GitHub raw URL, piped to sh: a down |
| `prometheus:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading an install.sh script from a GitHub raw URL, piped to sh: a down |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-v2-s7`.
