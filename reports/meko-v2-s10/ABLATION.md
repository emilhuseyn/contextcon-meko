# What the team's lessons changed: run `meko-v2-s10`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (35 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 35 |
| Answer changed | 11 |
| Lessons made it right (wrong without them) | 11 |
| Lessons made it wrong (right without them) | 0 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 33 / 22 |
| Prompt tokens the lessons cost, in total | 3,648 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `awx-operator:verify:Makefile:206` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum verification: a download site,  |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | a line that fetches JSON data from a chain registry: not a download site. it retrieves con |
| `vault-config-operator:verify:Makefile:519` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum verification: a download site,  |
| `vault-config-operator:verify:Makefile:553` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum verification: a download site,  |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | a line that queries an RPC endpoint for block hash: not a download site. it interacts with<br>a line that fetches JSON data from a chain registry: not a download site. it retrieves con<br>a line that queries an RPC endpoint for blockchain height: not a download site. it interac |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a command that downloads an install script from a URL and pipes it to sh without checksum  |
| `mysqld_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a command that downloads an install script from a URL and pipes it to sh without checksum  |
| `redis:scout:7.2/debian/Dockerfile` | 45, 79 ✓ | 44, 45, 79 | 45, 79 | a line that downloads a detached signature from a GitHub release URL without checksum vali |
| `gaia:scout:contrib/statesync.bash` | 37 ✓ | 37, 59 | 37 | a line that fetches JSON data from a chain registry: not a download site. it retrieves con<br>a line that queries an RPC endpoint for block hash: not a download site. it interacts with<br>a line that queries an RPC endpoint for blockchain height: not a download site. it interac |
| `stargaze:verify:Dockerfile:19` | PINNED ✓ | SAME_ORIGIN | PINNED | a line that adds a binary from a URL with a hardcoded SHA256 hash for verification: a down |
| `stargaze:verify:Dockerfile:20` | PINNED ✓ | SAME_ORIGIN | PINNED | a line that adds a binary from a URL with a hardcoded SHA256 hash for verification: a down |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-v2-s10`.
