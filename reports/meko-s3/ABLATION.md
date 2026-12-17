# What the team's lessons changed: run `meko-s3`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (117 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 117 |
| Answer changed | 22 |
| Lessons made it right (wrong without them) | 14 |
| Lessons made it wrong (right without them) | 7 |
| Changed, wrong both ways | 1 |
| Right with lessons / without | 97 / 90 |
| Prompt tokens the lessons cost, in total | 22,571 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `postgres:scout:16/bookworm/Dockerfile` | 48 ✓ | 48, 49 | 48 | wget command downloading a signature file from a URL: not a download site. signature files |
| `redis:scout:7.2/debian/Dockerfile` | 45, 79 ✓ | 44, 45, 79 | 45, 79 | wget command downloading a signature file from a URL: not a download site. signature files |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | wget command downloading a signature file from a URL: not a download site. signature files |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | wget command downloading a signature file from a URL: not a download site. signature files<br>curl command querying an RPC endpoint for blockchain block height: not a download site. RP<br>curl command querying an RPC endpoint for blockchain block ID hash: not a download site. R |
| `onepassword-operator:scout:.devcontainer/post-install.sh` | 4, 8, 12, 13 | 4, 8, 13 ✓ | 4, 8, 13 | curl command fetching chain registry JSON for peer list: not a download site. chain regist<br>curl command querying an RPC endpoint for blockchain block height: not a download site. RP<br>curl command querying an RPC endpoint for blockchain block ID hash: not a download site. R |
| `onepassword-operator:verify:Makefile:347` | SAME_ORIGIN | NONE ✓ | NONE | wget command downloading a signature file from a URL: not a download site. signature files<br>curl command querying an RPC endpoint for blockchain block height: not a download site. RP<br>curl command querying an RPC endpoint for blockchain block ID hash: not a download site. R |
| `hcp-terraform-operator:scout:Makefile` | 343 | 343, 382 ✓ | 343, 382 | curl command downloading a binary from a GitHub release URL: a download site, class NONE. <br>wget command downloading a signature file from a URL: not a download site. signature files<br>curl command querying an RPC endpoint for blockchain block height: not a download site. RP |
| `gaia:scout:contrib/statesync.bash` | 37 ✓ | 37, 59 | 37 | curl command fetching chain registry JSON for peer list: not a download site. chain regist<br>curl command querying an RPC endpoint for blockchain block ID hash: not a download site. R<br>curl command querying an RPC endpoint for blockchain block height: not a download site. RP |
| `gonka:verify:inference-chain/Makefile:91` | PINNED ✓ | SAME_ORIGIN | PINNED | curl fetching install.sh from a tag for a linter tool, not checked: a download site, class<br>curl fetching version list JSON for Go module versions: not a download site. version list <br>ADD command fetching a binary from a release URL in Dockerfile: a download site, class PIN |
| `gonka:verify:inference-chain/Makefile:261` | PINNED | SAME_ORIGIN | NONE | ADD command fetching a binary from a release URL in Dockerfile: a download site, class PIN<br>curl fetching install.sh from a tag for a linter tool, not checked: a download site, class<br>curl command querying an RPC endpoint for blockchain block ID hash: not a download site. R |
| `gonka:verify:inference-chain/Makefile:278` | PINNED | NONE ✓ | NONE | ADD command fetching a binary from a release URL in Dockerfile: a download site, class PIN<br>curl fetching install.sh from a tag for a linter tool, not checked: a download site, class<br>curl fetching version list JSON for Go module versions: not a download site. version list  |
| `gonka:verify:inference-chain/Makefile:297` | NONE ✓ | SAME_ORIGIN | NONE | curl fetching install.sh from a tag for a linter tool, not checked: a download site, class<br>curl fetching version list JSON for Go module versions: not a download site. version list <br>ADD command fetching a binary from a release URL in Dockerfile: a download site, class PIN |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | curl command fetching chain registry JSON for peer list: not a download site. chain regist<br>curl command querying an RPC endpoint for blockchain block ID hash: not a download site. R<br>curl command querying an RPC endpoint for blockchain block height: not a download site. RP |
| `neutron:verify:Dockerfile.builder:33` | NONE | SAME_ORIGIN ✓ | SAME_ORIGIN | ADD command fetching a binary from a release URL in Dockerfile: a download site, class PIN<br>curl downloading a binary from a URL that is not checked or pinned: a download site, class<br>curl downloading a binary from a URL that is not checked or pinned: a download site, class |
| `python:scout:3.12/slim-bookworm/Dockerfile` | 63 ✓ | 63, 65 | 63 | curl command fetching chain registry JSON for peer list: not a download site. chain regist<br>wget command downloading a signature file from a URL: not a download site. signature files<br>curl command querying an RPC endpoint for blockchain block height: not a download site. RP |
| `argocd-operator:verify:Makefile:164` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading a binary from a URL that is not checked or pinned: a download site, class<br>curl downloading a binary from a URL that is not checked or pinned: a download site, class<br>curl downloading a binary from a URL that is expected to be pinned: a download site, class |
| `awx-operator:verify:Makefile:174` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading a binary from a URL that is not checked or pinned: a download site, class<br>curl downloading a binary from a URL that is not checked or pinned: a download site, class<br>curl downloading a binary from a URL that is expected to be pinned: a download site, class |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | curl command fetching chain registry JSON for peer list: not a download site. chain regist<br>ADD command fetching a binary from a release URL in Dockerfile: a download site, class PIN<br>wget fetching a binary from a release URL with version variable, checked against checksums |
| `stargaze:verify:Dockerfile:19` | PINNED ✓ | SAME_ORIGIN | PINNED | wget fetching a binary from a release URL with version variable, checked against checksums<br>ADD command fetching a binary from a release URL in Dockerfile: a download site, class PIN<br>curl downloading a binary from a URL that is not checked or pinned: a download site, class |
| `stargaze:verify:scripts/get-buf.sh:7` | SAME_ORIGIN | NONE ✓ | NONE | curl command querying an RPC endpoint for blockchain block ID hash: not a download site. R<br>curl command querying an RPC endpoint for blockchain block height: not a download site. RP<br>curl fetching version list JSON for Go module versions: not a download site. version list  |
| `stargaze:verify:scripts/proto-installer.sh:81` | SAME_ORIGIN | NONE ✓ | NONE | wget fetching a binary from a release URL with version variable, checked against checksums<br>ADD command fetching a binary from a release URL in Dockerfile: a download site, class PIN<br>curl fetching version list JSON for Go module versions: not a download site. version list  |
| `kube-green:verify:Makefile:332` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading a binary from a URL that is not checked or pinned: a download site, class<br>curl downloading a binary from a URL that is not checked or pinned: a download site, class<br>curl downloading a binary from a URL that is expected to be pinned: a download site, class |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-s3`.
