# What the team's lessons changed: run `meko-v2-s5`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (32 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 32 |
| Answer changed | 5 |
| Lessons made it right (wrong without them) | 5 |
| Lessons made it wrong (right without them) | 0 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 27 / 22 |
| Prompt tokens the lessons cost, in total | 3,047 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `stargaze:verify:scripts/get-buf.sh:7` | NONE ✓ | SAME_ORIGIN | NONE | using curl to fetch command-line arguments as a URL: not a download site. this is a local <br>Downloading binary from a URL without checksum using curl in Makefile: a download site, cl |
| `gaia:verify:Dockerfile:18` | PINNED ✓ | SAME_ORIGIN | PINNED | Downloading a binary from a URL with a versioned path in Dockerfile: a download site, clas |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | curl fetching peer seeds from a chain registry JSON file: not a download site. this is not |
| `awx-operator:verify:Makefile:206` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading an operator binary from a GitHub release with no checksum: a download sit |
| `vault-config-operator:verify:Makefile:519` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading an operator binary from a GitHub release with no checksum: a download sit |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-v2-s5`.
