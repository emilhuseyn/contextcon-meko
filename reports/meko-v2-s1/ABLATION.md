# What the team's lessons changed: run `meko-v2-s1`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (47 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 47 |
| Answer changed | 13 |
| Lessons made it right (wrong without them) | 13 |
| Lessons made it wrong (right without them) | 0 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 43 / 30 |
| Prompt tokens the lessons cost, in total | 4,904 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `vault-config-operator:verify:Makefile:519` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum verification: a download site,  |
| `vault-config-operator:verify:Makefile:553` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum verification: a download site,  |
| `awx-operator:verify:Makefile:142` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a tarball from a URL without checksum verification: a download site, |
| `awx-operator:verify:Makefile:206` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum verification: a download site,  |
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | a command to fetch a JSON file from a GitHub URL with jq: not a download site. the line re<br>a command to download a tarball from a URL without checksum verification: a download site, |
| `mysqld_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a script from a GitHub tag URL with curl: a download site, class NON |
| `redis:scout:7.2/debian/Dockerfile` | 45, 79 ✓ | 44, 45, 79 | 45, 79 | a command to download a detached signature from a GitHub release URL: not a download site. |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a script from a GitHub tag URL with curl: a download site, class NON |
| `onepassword-operator:verify:Makefile:347` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum verification: a download site,  |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a script from a GitHub tag URL with curl: a download site, class NON |
| `stargaze:verify:Dockerfile:19` | PINNED ✓ | SAME_ORIGIN | PINNED | a command to download a libwasmvm binary from a URL without checksum verification: a downl<br>a Dockerfile ADD command downloads a binary from a URL with a pinned hash: a download site |
| `stargaze:verify:Dockerfile:20` | PINNED ✓ | SAME_ORIGIN | PINNED | a Dockerfile ADD command downloads a binary from a URL with a pinned hash: a download site<br>a command to download a libwasmvm binary from a URL without checksum verification: a downl |
| `node_exporter:scout:Makefile.common` | 402, 415 ✓ | 402 | 402, 415 | a command to download a script from a GitHub tag URL with curl: a download site, class NON |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-v2-s1`.
