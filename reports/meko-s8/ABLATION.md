# What the team's lessons changed: run `meko-s8`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (118 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 118 |
| Answer changed | 21 |
| Lessons made it right (wrong without them) | 12 |
| Lessons made it wrong (right without them) | 8 |
| Changed, wrong both ways | 1 |
| Right with lessons / without | 94 / 90 |
| Prompt tokens the lessons cost, in total | 22,456 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `vault-config-operator:verify:Makefile:553` | SAME_ORIGIN | NONE ✓ | NONE | wget command downloading a detached signature from a GitHub release: not a download site.  |
| `gaia:verify:Dockerfile:18` | NONE | SAME_ORIGIN | PINNED | curl command downloading an opm binary from a release page: a download site, class NONE. t |
| `gaia:verify:contrib/devtools/Makefile:99` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an opm binary from a release page: a download site, class NONE. t<br>wget command downloading a detached signature from a GitHub release: not a download site.  |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | curl command fetching a JSON file from a chain registry URL: not a download site. the line<br>wget command downloading a detached signature from a GitHub release: not a download site. <br>curl command downloading an opm binary from a release page: a download site, class NONE. t |
| `osmosis:verify:Dockerfile:34` | PINNED | SAME_ORIGIN ✓ | SAME_ORIGIN | ADD command downloading a libwasmvm binary from a GitHub release page: a download site, cl<br>wget command downloading a detached signature from a GitHub release: not a download site. <br>curl command downloading an opm binary from a release page: a download site, class NONE. t |
| `osmosis:verify:Dockerfile.cosmovisor:35` | NONE | SAME_ORIGIN ✓ | SAME_ORIGIN | ADD command downloading a libwasmvm binary from a GitHub release page: a download site, cl<br>wget command downloading a detached signature from a GitHub release: not a download site. <br>curl command downloading an opm binary from a release page: a download site, class NONE. t |
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | curl command fetching a JSON file from a chain registry URL: not a download site. the line<br>wget command downloading a libwasmvm binary from a GitHub release page: a download site, c<br>curl command downloading an opm binary from a release page: a download site, class NONE. t |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | curl command fetching a JSON file from a chain registry URL: not a download site. the line<br>wget command downloading a libwasmvm binary from a GitHub release page: a download site, c<br>wget command downloading a detached signature from a GitHub release: not a download site.  |
| `python:scout:3.12/slim-bookworm/Dockerfile` | 63 ✓ | 63, 65 | 63 | curl command fetching a JSON file from a chain registry URL: not a download site. the line<br>wget command downloading a detached signature from a GitHub release: not a download site. <br>curl command downloading an opm binary from a release page: a download site, class NONE. t |
| `hcp-terraform-operator:scout:Makefile` | 343 | 343, 382 ✓ | 343, 382 | curl command downloading an opm binary from a release page: a download site, class NONE. t<br>curl command fetching a JSON file from a chain registry URL: not a download site. the line<br>wget command downloading a detached signature from a GitHub release: not a download site.  |
| `mysqld_exporter:scout:Makefile.common` | 402 | 402, 415 ✓ | 402, 415 | curl fetching an install script from a GitHub tag URL: a download site, class NONE. the sc<br>curl fetching a JSON version list from a URL: not a download site. it's metadata, not a do<br>curl command fetching a JSON file from a chain registry URL: not a download site. the line |
| `argocd-operator:verify:Makefile:164` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading an install script from a GitHub tag URL: a download site, class NONE. the<br>curl command fetching a JSON file from a chain registry URL: not a download site. the line<br>curl fetching a JSON version list from a URL: not a download site. it's metadata, not a do |
| `gonka:verify:inference-chain/Makefile:261` | NONE ✓ | SAME_ORIGIN | NONE | Dockerfile ADD command fetching a binary from a release URL: a download site, class PINNED<br>curl downloading an install script from a GitHub tag URL: a download site, class NONE. the<br>curl fetching a JSON version list from a URL: not a download site. it's metadata, not a do |
| `gonka:verify:inference-chain/Makefile:297` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading an install script from a GitHub tag URL: a download site, class NONE. the<br>curl fetching a JSON version list from a URL: not a download site. it's metadata, not a do<br>Dockerfile ADD command fetching a binary from a release URL: a download site, class PINNED |
| `node_exporter:scout:Makefile.common` | 402, 415 ✓ | 402 | 402, 415 | curl downloading an install script from a GitHub tag URL: a download site, class NONE. the<br>curl command fetching a JSON file from a chain registry URL: not a download site. the line<br>curl fetching a JSON version list from a URL: not a download site. it's metadata, not a do |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading an install script from a GitHub tag URL: a download site, class NONE. the<br>wget fetching a detached signature file from a URL: not a download site. it's verification<br>curl -s -f executing local HTTP GET helper commands: not a download site. these lines exec |
| `awx-operator:verify:Makefile:142` | NONE ✓ | SAME_ORIGIN | NONE | curl fetching a JSON version list from a URL: not a download site. it's metadata, not a do<br>curl -s -f executing local HTTP GET helper commands: not a download site. these lines exec<br>wget -O - executing local HTTP GET helper commands: not a download site. these lines execu |
| `awx-operator:verify:Makefile:158` | SAME_ORIGIN | NONE ✓ | NONE | curl -s -f executing local HTTP GET helper commands: not a download site. these lines exec<br>wget -O - executing local HTTP GET helper commands: not a download site. these lines execu<br>wget fetching a detached signature file from a URL: not a download site. it's verification |
| `awx-operator:verify:Makefile:174` | SAME_ORIGIN | NONE ✓ | NONE | curl -s -f executing local HTTP GET helper commands: not a download site. these lines exec<br>wget -O - executing local HTTP GET helper commands: not a download site. these lines execu<br>wget fetching a detached signature file from a URL: not a download site. it's verification |
| `awx-operator:verify:Makefile:206` | SAME_ORIGIN | NONE ✓ | NONE | curl fetching a JSON version list from a URL: not a download site. it's metadata, not a do<br>curl -s -f executing local HTTP GET helper commands: not a download site. these lines exec<br>wget fetching a detached signature file from a URL: not a download site. it's verification |
| `kube-green:verify:Makefile:332` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading a binary from a GitHub release with no checksum: a download site, class N<br>curl downloading a binary from a GitHub release with no checksum: a download site, class N<br>curl downloading a binary from a GitHub release with no checksum: a download site, class N |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-s8`.
