# What the team's lessons changed: run `meko-s1`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (122 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 122 |
| Answer changed | 21 |
| Lessons made it right (wrong without them) | 18 |
| Lessons made it wrong (right without them) | 3 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 106 / 91 |
| Prompt tokens the lessons cost, in total | 21,591 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret<br>a command to download a binary from a URL without checksum, in Makefile: a download site,  |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret<br>a command to download a binary from a URL without checksum, in Makefile: a download site,  |
| `prometheus:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret |
| `postgres:scout:16/bookworm/Dockerfile` | 48 ✓ | 48, 49 | 48 | a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret<br>a command to download a binary from a URL without checksum, in Makefile: a download site,  |
| `gonka:verify:inference-chain/Makefile:91` | PINNED ✓ | SAME_ORIGIN | PINNED | a script curling a JSON version list from a URL: not a download site. the line fetches ver<br>a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a script curling a JSON download config from a URL: not a download site. the line retrieve |
| `gonka:verify:inference-chain/Makefile:261` | NONE ✓ | SAME_ORIGIN | NONE | a script curling a JSON version list from a URL: not a download site. the line fetches ver<br>a script curling a JSON download config from a URL: not a download site. the line retrieve<br>a command to download a binary from a URL without checksum, in Makefile: a download site,  |
| `gonka:verify:inference-chain/Makefile:297` | NONE ✓ | SAME_ORIGIN | NONE | a script curling a JSON version list from a URL: not a download site. the line fetches ver<br>a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret |
| `mysqld_exporter:verify:Makefile.common:415` | SAME_ORIGIN | NONE ✓ | NONE | a script curling a JSON download config from a URL: not a download site. the line retrieve<br>a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret<br>a curl command downloading a binary from a URL with expected SHA256 hash: a download site, |
| `redis:scout:7.2/debian/Dockerfile` | 45, 79 ✓ | 44, 45, 79 | 45, 79 | a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret<br>a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a script curling a JSON download config from a URL: not a download site. the line retrieve |
| `python:scout:3.12/slim-bookworm/Dockerfile` | 63 ✓ | 63, 65 | 63 | a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret<br>a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a script curling a JSON download config from a URL: not a download site. the line retrieve |
| `gaia:scout:contrib/statesync.bash` | 37 ✓ | 37, 59 | 37 | a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret<br>a script curling a JSON download config from a URL: not a download site. the line retrieve<br>a command to download a binary from a URL without checksum, in Makefile: a download site,  |
| `gaia:verify:Dockerfile:18` | PINNED ✓ | SAME_ORIGIN | PINNED | a curl command downloading a binary from a URL with expected SHA256 hash: a download site, |
| `gaia:verify:contrib/devtools/Makefile:99` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading a binary from a URL with expected SHA256 hash: a download site,<br>a script curling a JSON download config from a URL: not a download site. the line retrieve<br>a command to download a binary from a URL without checksum, in Makefile: a download site,  |
| `gaia:verify:contrib/statesync.bash:37` | SAME_ORIGIN | NONE ✓ | NONE | a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret<br>a script curling a JSON version list from a URL: not a download site. the line fetches ver<br>a script curling a JSON download config from a URL: not a download site. the line retrieve |
| `kube-green:verify:Makefile:332` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret<br>a curl command downloading a binary from a URL with expected SHA256 hash: a download site, |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading an install script from a GitHub URL: a download site, class NON<br>a script curling a JSON download config from a URL: not a download site. the line retrieve<br>a curl command downloading a binary from a URL with expected SHA256 hash: a download site, |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading an install script from a GitHub URL: a download site, class NON<br>curl downloading operator-sdk binary from GitHub release URL with no checksum: a download <br>a script curling a JSON download config from a URL: not a download site. the line retrieve |
| `stargaze:scout:scripts/proto-installer.sh` | 69, 81, 102, 151, 152, 154 | 69, 81, 102 ✓ | 69, 81, 102 | a script curling a JSON version list from a URL: not a download site. the line fetches ver<br>curl downloading operator-sdk binary from GitHub release URL with no checksum: a download <br>a script curling a JSON download config from a URL: not a download site. the line retrieve |
| `stargaze:verify:Dockerfile:19` | PINNED ✓ | SAME_ORIGIN | PINNED | curl downloading operator-sdk binary from GitHub release URL with no checksum: a download <br>a wget command downloading a genesis file from a GitHub raw URL: a download site, class NO<br>a curl command downloading a binary from a URL with expected SHA256 hash: a download site, |
| `node_exporter:scout:Makefile.common` | 402, 415 ✓ | 402 | 402, 415 | a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it ret<br>a script curling a JSON version list from a URL: not a download site. the line fetches ver<br>a curl command downloading a binary from a URL with expected SHA256 hash: a download site, |
| `node_exporter:scout:end-to-end-test.sh` |  ✓ | 318, 321 |  | a script curling a JSON download config from a URL: not a download site. the line retrieve<br>curl downloading operator-sdk binary from GitHub release URL with no checksum: a download <br>a script curling a JSON version list from a URL: not a download site. the line fetches ver |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-s1`.
