# What the team's lessons changed: run `meko-s7`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (118 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 118 |
| Answer changed | 19 |
| Lessons made it right (wrong without them) | 13 |
| Lessons made it wrong (right without them) | 5 |
| Changed, wrong both ways | 1 |
| Right with lessons / without | 96 / 88 |
| Prompt tokens the lessons cost, in total | 22,438 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `postgres:scout:16/bookworm/Dockerfile` | 48 ✓ | 48, 49 | 48 | a line that downloads a binary without checksum from a release page: a download site, clas<br>a line that fetches a version string from a Kubernetes release page: not a download site.  |
| `awx-operator:verify:Makefile:142` | NONE ✓ | SAME_ORIGIN | NONE | a line that fetches a version string from a Kubernetes release page: not a download site. <br>a line that downloads a binary without checksum from a release page: a download site, clas |
| `awx-operator:verify:Makefile:174` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a binary without checksum from a release page: a download site, clas<br>a line that fetches a version string from a Kubernetes release page: not a download site.  |
| `gaia:verify:contrib/devtools/Makefile:99` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a binary without checksum from a release page: a download site, clas<br>a line that fetches a version string from a Kubernetes release page: not a download site.  |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | a line that fetches JSON data from a chain registry to get peer information: not a downloa<br>a line that fetches a version string from a Kubernetes release page: not a download site. <br>a line that downloads a binary without checksum from a release page: a download site, clas |
| `osmosis:verify:Dockerfile:34` | PINNED | SAME_ORIGIN ✓ | SAME_ORIGIN | a line that downloads a binary from a release page with a specific version and hashes it f<br>a line that downloads a binary without checksum from a release page: a download site, clas<br>a line that fetches a version string from a Kubernetes release page: not a download site.  |
| `stargaze:scout:scripts/proto-installer.sh` | 69, 81, 102, 151, 152, 154 | 69, 81, 102 ✓ | 69, 81, 102 | a line that downloads a binary without checksum from a release page: a download site, clas<br>a line that fetches a version string from a Kubernetes release page: not a download site. <br>a line that downloads a binary from a release page with version variables: a download site |
| `stargaze:verify:Dockerfile:19` | PINNED ✓ | SAME_ORIGIN | PINNED | a line that downloads a binary from a release page with a specific version and hashes it f<br>a line that downloads a binary from a release page with version variables: a download site<br>a line that downloads a detached signature from a URL: not a download site. the line fetch |
| `stargaze:verify:scripts/get-buf.sh:7` | SAME_ORIGIN | NONE ✓ | NONE | a line that downloads a binary without checksum from a release page: a download site, clas<br>a line that fetches a version string from a Kubernetes release page: not a download site. <br>a line that downloads a binary from a release page with version variables: a download site |
| `stargaze:verify:scripts/proto-installer.sh:154` | NONE | SAME_ORIGIN | not a download | a line that fetches JSON data from a chain registry to get peer information: not a downloa<br>a line that fetches a version string from a Kubernetes release page: not a download site. <br>a line that downloads a detached signature from a URL: not a download site. the line fetch |
| `argocd-operator:verify:Makefile:344` | SAME_ORIGIN | NONE ✓ | NONE | a line that downloads a detached signature from a URL: not a download site. the line fetch<br>a line that downloads a binary from a release page with version variables: a download site<br>a line that fetches JSON data from a chain registry to get peer information: not a downloa |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a detached signature from a URL: not a download site. the line fetch<br>a line that downloads a binary from a release page with no checksum: a download site, clas<br>a line that downloads a binary from a release page with no checksum: a download site, clas |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | a line that fetches JSON data from a chain registry to get peer information: not a downloa<br>a line that downloads a binary from a release page with a specific version and hashes it f<br>a line that fetches a version string from a Kubernetes release page: not a download site.  |
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | a line that fetches JSON data from a chain registry to get peer information: not a downloa<br>a line that downloads JSON metadata for release information: not a download site. the line<br>a line that fetches a version string from a Kubernetes release page: not a download site.  |
| `gonka:verify:inference-chain/Makefile:278` | SAME_ORIGIN | NONE ✓ | NONE | a line that downloads a binary from a release page with a specific version and hashes it f<br>a line that downloads a binary from a release page with version variables: a download site<br>a line that fetches JSON metadata from a URL, not a binary download: not a download site.  |
| `gonka:verify:decentralized-api/Makefile:153` | PINNED ✓ | SAME_ORIGIN | PINNED | a line that downloads a binary from a release page with no checksum: a download site, clas<br>a line that downloads a binary from a release page with a specific version and hashes it f<br>a line that downloads a binary from a release page with version variables: a download site |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads JSON metadata for release information: not a download site. the line<br>a line that downloads a Darwin libwasmvm binary from a URL with no checksum: a download si<br>a line that downloads a libwasmvm binary from a URL with no checksum: a download site, cla |
| `node_exporter:scout:Makefile.common` | 402, 415 ✓ | 402 | 402, 415 | a line that fetches JSON metadata from a URL, not a binary download: not a download site. <br>a line that fetches JSON data from a chain registry to get peer information: not a downloa<br>a line that downloads a Darwin libwasmvm binary from a URL with no checksum: a download si |
| `node_exporter:scout:end-to-end-test.sh` |  ✓ | 318, 321 |  | a line that downloads a binary from a release page with no checksum: a download site, clas<br>a line that downloads JSON metadata for release information: not a download site. the line<br>a line that fetches JSON metadata from a URL, not a binary download: not a download site.  |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-s7`.
