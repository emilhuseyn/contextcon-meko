# What the team's lessons changed: run `meko-s9`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (120 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 120 |
| Answer changed | 21 |
| Lessons made it right (wrong without them) | 14 |
| Lessons made it wrong (right without them) | 5 |
| Changed, wrong both ways | 2 |
| Right with lessons / without | 100 / 91 |
| Prompt tokens the lessons cost, in total | 23,050 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `hcp-terraform-operator:verify:Makefile:343` | SAME_ORIGIN | NONE ✓ | NONE | wget command downloading a signature file from a URL: not a download site. signature files |
| `hcp-terraform-operator:verify:Makefile:382` | SAME_ORIGIN | NONE ✓ | NONE | wget command downloading a signature file from a URL: not a download site. signature files |
| `blackbox_exporter:scout:Makefile.common` | 402 | 402, 415 ✓ | 402, 415 | wget command downloading a signature file from a URL: not a download site. signature files<br>curl command fetching JSON data from a chain registry URL: not a download site. fetches pe<br>curl command downloading an operator-sdk binary from a release URL: a download site, class |
| `stargaze:verify:Dockerfile:19` | NONE | SAME_ORIGIN | PINNED | curl command downloading an opm binary from a release URL: a download site, class NONE. th<br>curl command downloading an operator-sdk binary from a release URL: a download site, class |
| `gonka:verify:inference-chain/Makefile:261` | NONE ✓ | SAME_ORIGIN | NONE | Dockerfile ADD command downloading a binary from a release URL with a specific version: a <br>curl command downloading an opm binary from a release URL: a download site, class NONE. th<br>curl command downloading an operator-sdk binary from a release URL: a download site, class |
| `gonka:verify:inference-chain/Makefile:297` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an operator-sdk binary from a release URL: a download site, class<br>Dockerfile ADD command downloading a binary from a release URL with a specific version: a <br>curl command downloading an opm binary from a release URL: a download site, class NONE. th |
| `gonka:verify:decentralized-api/Makefile:153` | PINNED ✓ | SAME_ORIGIN | PINNED | Dockerfile ADD command downloading a binary from a release URL with a specific version: a <br>curl command downloading an operator-sdk binary from a release URL: a download site, class<br>curl command downloading an opm binary from a release URL: a download site, class NONE. th |
| `kube-green:verify:Makefile:332` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an operator-sdk binary from a release URL: a download site, class<br>curl command downloading an opm binary from a release URL: a download site, class NONE. th<br>curl command fetching JSON data from a chain registry URL: not a download site. fetches pe |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | curl command fetching JSON data from a chain registry URL: not a download site. fetches pe<br>Dockerfile ADD command downloading a binary from a release URL with a specific version: a <br>curl command downloading an opm binary from a release URL: a download site, class NONE. th |
| `argocd-operator:verify:Makefile:164` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an opm binary from a release URL: a download site, class NONE. th<br>curl command fetching JSON data from a chain registry URL: not a download site. fetches pe |
| `prometheus:scout:Makefile.common` | 402 | 402, 415 ✓ | 402, 415 | curl command fetching JSON data from a chain registry URL: not a download site. fetches pe<br>curl command downloading an opm binary from a release URL: a download site, class NONE. th |
| `gaia:scout:contrib/statesync.bash` | 37 ✓ | 37, 59 | 37 | curl command fetching JSON data from a chain registry URL: not a download site. fetches pe<br>curl command fetching version list JSON metadata: not a download site. it's not a binary b<br>curl command fetching install.sh from a tag URL: a download site, class NONE. the script i |
| `gaia:verify:Dockerfile:18` | NONE | SAME_ORIGIN | PINNED | curl command downloading an opm binary from a release URL: a download site, class NONE. th |
| `gaia:verify:contrib/devtools/Makefile:99` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an opm binary from a release URL: a download site, class NONE. th<br>curl command fetching install.sh from a tag URL: a download site, class NONE. the script i<br>curl command fetching version list JSON metadata: not a download site. it's not a binary b |
| `gaia:verify:contrib/devtools/Makefile:106` | NONE ✓ | SAME_ORIGIN | NONE | curl command fetching install.sh from a tag URL: a download site, class NONE. the script i<br>curl command downloading an opm binary from a release URL: a download site, class NONE. th<br>curl command fetching version list JSON metadata: not a download site. it's not a binary b |
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | curl command fetching JSON data from a chain registry URL: not a download site. fetches pe<br>curl command fetching install.sh from a tag URL: a download site, class NONE. the script i<br>wget command downloading a detached signature from a Python release URL: not a download si |
| `node_exporter:scout:Makefile.common` | 402, 415 ✓ | 402 | 402, 415 | curl command fetching install.sh from a tag URL: a download site, class NONE. the script i<br>curl command fetching version list JSON metadata: not a download site. it's not a binary b<br>curl command downloading an opm binary from a release URL: a download site, class NONE. th |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl command fetching install.sh from a tag URL: a download site, class NONE. the script i<br>curl command executing local HTTP GET helper from arguments: not a download site. the comm<br>wget command executing local HTTP GET helper from arguments: not a download site. the comm |
| `awx-operator:verify:Makefile:142` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading an opm binary from a release URL: a download site, class NONE. th<br>curl command fetching version list JSON metadata: not a download site. it's not a binary b<br>curl command executing local HTTP GET helper from arguments: not a download site. the comm |
| `vault-config-operator:verify:Makefile:553` | SAME_ORIGIN | NONE ✓ | NONE | curl command executing local HTTP GET helper from arguments: not a download site. the comm<br>wget command executing local HTTP GET helper from arguments: not a download site. the comm<br>curl command fetching version list JSON metadata: not a download site. it's not a binary b |
| `postgres:scout:16/bookworm/Dockerfile` | 48 ✓ | 48, 49 | 48 | Dockerfile uses ADD to fetch a binary from: a download site, class PINNED. The hash is che<br>wget command downloading a detached signature from a Python release URL: not a download si |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-s9`.
