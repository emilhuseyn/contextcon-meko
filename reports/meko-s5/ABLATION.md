# What the team's lessons changed: run `meko-s5`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (120 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 120 |
| Answer changed | 18 |
| Lessons made it right (wrong without them) | 14 |
| Lessons made it wrong (right without them) | 4 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 100 / 90 |
| Prompt tokens the lessons cost, in total | 22,438 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `argocd-operator:verify:Makefile:164` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a local HTTP GET helper that fetches command-line arguments as a URL: not a download site. |
| `gaia:verify:Dockerfile:18` | PINNED ✓ | SAME_ORIGIN | PINNED | Dockerfile line fetching from a specific release URL with a file name: a download site, cl |
| `gaia:verify:contrib/devtools/Makefile:99` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum, in Makefile: a download site, <br>Dockerfile line fetching from a specific release URL with a file name: a download site, cl<br>a local HTTP GET helper that downloads content from a URL passed as an argument: not a dow |
| `gaia:verify:contrib/devtools/Makefile:106` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum, in Makefile: a download site, <br>Dockerfile line fetching from a specific release URL with a file name: a download site, cl |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | a script fetching JSON data from a chain registry URL for peer list: not a download site. <br>a command to download a binary from a URL without checksum, in Makefile: a download site, <br>Dockerfile line fetching from a specific release URL with a file name: a download site, cl |
| `kube-green:scout:Makefile` | 332 | 332, 348 ✓ | 332, 348 | a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a local HTTP GET helper that fetches command-line arguments as a URL: not a download site.<br>a wget command downloading a detached signature from a URL: not a download site. it downlo |
| `kube-green:verify:Makefile:332` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a local HTTP GET helper that fetches command-line arguments as a URL: not a download site.<br>a wget command downloading a detached signature from a URL: not a download site. it downlo |
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | a script fetching JSON data from a chain registry URL for peer list: not a download site. <br>a curl command downloading a binary from a release URL without checksum: a download site, <br>a command to download a binary from a URL without checksum, in Makefile: a download site,  |
| `juno:verify:Dockerfile:36` | NONE | SAME_ORIGIN ✓ | SAME_ORIGIN | a curl command downloading a binary from a release URL without checksum: a download site, <br>a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a local HTTP GET helper that fetches command-line arguments as a URL: not a download site. |
| `gonka:verify:inference-chain/Makefile:91` | SAME_ORIGIN | PINNED ✓ | PINNED | a command to download a binary from a URL without checksum, in Makefile: a download site, <br>wget downloading a binary from a release URL with checksums.txt: a download site, class SA<br>a curl command downloading a binary from a release URL without checksum: a download site,  |
| `gonka:verify:inference-chain/Makefile:278` | SAME_ORIGIN | NONE ✓ | NONE | wget downloading a binary from a release URL with checksums.txt: a download site, class SA<br>a curl command downloading a binary from a release URL without checksum: a download site, <br>a local HTTP GET helper that fetches command-line arguments as a URL: not a download site. |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | a script fetching JSON data from a chain registry URL for peer list: not a download site. <br>a curl command downloading a binary from a release URL without checksum: a download site, <br>curl fetching a binary from a release URL with a pinned hash via script: a download site,  |
| `python:scout:3.12/slim-bookworm/Dockerfile` | 63 ✓ | 63, 65 | 63 | a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a curl command downloading a binary from a release URL without checksum: a download site, <br>a local HTTP GET helper that fetches command-line arguments as a URL: not a download site. |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading a binary from a release URL without hash check: a download site, class NO<br>curl fetching a binary from a release URL with a pinned hash via script: a download site, <br>a local HTTP GET helper that fetches command-line arguments as a URL: not a download site. |
| `postgres:scout:16/bookworm/Dockerfile` | 48 ✓ | 48, 49 | 48 | a curl command downloading a binary from a release URL without checksum: a download site, <br>a command to download a binary from a URL without checksum, in Makefile: a download site,  |
| `awx-operator:verify:Makefile:142` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading a binary from a release URL without checksum: a download site, <br>curl fetching JSON metadata from a URL: not a download site. the line fetches version meta<br>a command to download a binary from a URL without checksum, in Makefile: a download site,  |
| `awx-operator:verify:Makefile:174` | NONE ✓ | SAME_ORIGIN | NONE | a command to download a binary from a URL without checksum, in Makefile: a download site, <br>a curl command downloading a binary from a release URL without checksum: a download site, <br>a local HTTP GET helper that fetches command-line arguments as a URL: not a download site. |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl fetching JSON metadata for release info: not a download site. the line retrieves rele<br>curl downloading a binary from a release URL without hash check: a download site, class NO<br>curl fetching a binary from a release URL with a pinned hash via script: a download site,  |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-s5`.
