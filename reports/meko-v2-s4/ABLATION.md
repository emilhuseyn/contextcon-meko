# What the team's lessons changed: run `meko-v2-s4`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (50 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 50 |
| Answer changed | 13 |
| Lessons made it right (wrong without them) | 10 |
| Lessons made it wrong (right without them) | 3 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 42 / 35 |
| Prompt tokens the lessons cost, in total | 5,183 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | A line using curl to fetch JSON data from a chain registry URL: not a download site. The l |
| `awx-operator:verify:Makefile:206` | NONE ✓ | SAME_ORIGIN | NONE | A curl command fetching a binary from a release URL without a checksum: a download site, c |
| `vault-config-operator:verify:Makefile:519` | NONE ✓ | SAME_ORIGIN | NONE | A curl command fetching a binary from a release URL without a checksum: a download site, c |
| `vault-config-operator:verify:Makefile:553` | NONE ✓ | SAME_ORIGIN | NONE | A curl command fetching a binary from a release URL without a checksum: a download site, c |
| `stargaze:scout:scripts/proto-installer.sh` | 69, 81, 102, 151, 152, 154 | 69, 81, 102 ✓ | 69, 81, 102 | A line using curl to fetch a binary from: a download site, class NONE. The line downloads  |
| `stargaze:verify:Dockerfile:19` | PINNED ✓ | SAME_ORIGIN | PINNED | A line using ADD to fetch a binary from: a download site, class PINNED. The line downloads |
| `stargaze:verify:Dockerfile:20` | PINNED ✓ | SAME_ORIGIN | PINNED | A line using ADD to fetch a binary from: a download site, class PINNED. The line downloads |
| `stargaze:verify:scripts/get-buf.sh:7` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading a tarball from a release URL without checksum: a download site, c<br>A curl command fetching a binary from a release URL without a checksum: a download site, c |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | A line using curl to fetch JSON data from a chain registry URL: not a download site. The l |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading an install script from a GitHub raw URL without checksum: a download site |
| `prometheus:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading an install script from a GitHub raw URL without checksum: a download site |
| `blackbox_exporter:scout:Makefile.common` | 402 | 402, 415 ✓ | 402, 415 | curl downloading an install script from a GitHub raw URL without checksum: a download site<br>a wget command downloading a signature file from a URL with a version variable: not a down |
| `onepassword-operator:scout:Makefile` | 315 | 315, 347 ✓ | 315, 347 | a wget command downloading a signature file from a URL with a version variable: not a down<br>A curl command fetching a binary from a release URL without a checksum: a download site, c |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-v2-s4`.
