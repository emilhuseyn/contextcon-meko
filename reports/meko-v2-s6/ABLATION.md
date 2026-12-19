# What the team's lessons changed: run `meko-v2-s6`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (43 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 43 |
| Answer changed | 11 |
| Lessons made it right (wrong without them) | 9 |
| Lessons made it wrong (right without them) | 2 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 37 / 30 |
| Prompt tokens the lessons cost, in total | 4,528 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `redis:scout:7.2/debian/Dockerfile` | 45, 79 ✓ | 44, 45, 79 | 45, 79 | wget command downloading a detached signature from a GitHub release: not a download site.  |
| `mysqld_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an install script from a GitHub repository: a download site, clas |
| `onepassword-operator:verify:Makefile:347` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an opm binary from a GitHub release with no checksum: a download  |
| `node_exporter:scout:Makefile.common` | 402, 415 ✓ | 402 | 402, 415 | curl command downloading an install script from a GitHub repository: a download site, clas |
| `node_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an install script from a GitHub repository: a download site, clas |
| `gaia:scout:contrib/statesync.bash` | 37 ✓ | 37, 59 | 37 | curl command fetching JSON data from a chain registry for peer seeds: not a download site. |
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | curl command fetching JSON data from a chain registry for peer seeds: not a download site. |
| `argocd-operator:verify:Makefile:344` | SAME_ORIGIN | NONE ✓ | NONE | curl command downloading a binary from a GitHub release with no checksum: a download site, |
| `stargaze:scout:scripts/proto-installer.sh` | 69, 81, 102, 151, 152, 154 | 69, 81, 102 ✓ | 69, 81, 102 | curl command downloading a binary from a GitHub release with no checksum: a download site, |
| `stargaze:verify:Dockerfile:20` | PINNED ✓ | SAME_ORIGIN | PINNED | curl command downloading a specific architecture library file from a URL: a download site, |
| `stargaze:verify:scripts/get-buf.sh:7` | NONE ✓ | SAME_ORIGIN | NONE | curl command using arguments as URL parameters, not a direct download site: not a download<br>curl command fetching JSON metadata from a version URL: not a download site. the line fetc<br>curl command downloading a tarball from a GitHub release with no checksum: a download site |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-v2-s6`.
