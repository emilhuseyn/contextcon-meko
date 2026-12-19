# What the team's lessons changed: run `meko-v2-s2`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (59 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 59 |
| Answer changed | 15 |
| Lessons made it right (wrong without them) | 12 |
| Lessons made it wrong (right without them) | 3 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 53 / 44 |
| Prompt tokens the lessons cost, in total | 6,355 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads an install script from a URL and pipes it to sh with no checksum: a  |
| `mysqld_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads an install script from a URL and pipes it to sh with no checksum: a  |
| `redis:scout:7.2/debian/Dockerfile` | 45, 79 ✓ | 44, 45, 79 | 45, 79 | a line that downloads a file from a URL and saves it with a specific name: not a download  |
| `gaia:scout:contrib/statesync.bash` | 37 ✓ | 37, 59 | 37 | a line that fetches a JSON file from a GitHub repository for peer seeds: not a download si |
| `gaia:verify:Dockerfile:18` | PINNED ✓ | SAME_ORIGIN | PINNED | a line that downloads a binary from a GitHub release with a literal hash checked via sha25 |
| `gaia:verify:contrib/statesync.bash:37` | SAME_ORIGIN | NONE ✓ | NONE | a line that fetches a JSON file from a GitHub repository for peer seeds: not a download si |
| `onepassword-operator:verify:Makefile:347` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads an opm binary from a release page without checksum: a download site, |
| `node_exporter:scout:Makefile.common` | 402, 415 ✓ | 402 | 402, 415 | a line that downloads a tarball from a URL and pipes it to tar with no checksum: a downloa |
| `node_exporter:scout:test_image.sh` | 11 |  ✓ |  | a line that downloads an install script from a URL and pipes it to sh with no checksum: a  |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | a line that fetches a JSON file from a GitHub repository for peer seeds: not a download si<br>a line that downloads a genesis file from a GitHub raw URL with no checksum: a download si |
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | a line that fetches a JSON file from a GitHub repository for peer seeds: not a download si<br>a line that downloads a genesis file from a GitHub raw URL with no checksum: a download si |
| `juno:verify:Dockerfile:36` | PINNED | SAME_ORIGIN ✓ | SAME_ORIGIN | a line that downloads a binary from a GitHub release with a literal hash checked via sha25 |
| `awx-operator:verify:Makefile:206` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads an opm binary from a release page without checksum: a download site, |
| `vault-config-operator:verify:Makefile:519` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads an opm binary from a release page without checksum: a download site, |
| `vault-config-operator:verify:Makefile:553` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads an opm binary from a release page without checksum: a download site, |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-v2-s2`.
