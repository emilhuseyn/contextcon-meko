# What the team's lessons changed: run `meko-s4`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (112 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 112 |
| Answer changed | 15 |
| Lessons made it right (wrong without them) | 12 |
| Lessons made it wrong (right without them) | 2 |
| Changed, wrong both ways | 1 |
| Right with lessons / without | 93 / 83 |
| Prompt tokens the lessons cost, in total | 25,690 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `awx-operator:verify:Makefile:142` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading a buf plugin binary with no checksum from a release page: a dow<br>a curl command downloading another buf plugin binary with no checksum from a release page:<br>a curl command fetching a JSON file with peer seed information from a chain registry: not  |
| `awx-operator:verify:Makefile:174` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading a buf plugin binary with no checksum from a release page: a dow<br>a curl command downloading another buf plugin binary with no checksum from a release page:<br>a curl command fetching a JSON file with peer seed information from a chain registry: not  |
| `awx-operator:verify:Makefile:206` | SAME_ORIGIN | NONE ✓ | NONE | a curl command fetching a JSON file with peer seed information from a chain registry: not <br>a curl command downloading a buf plugin binary with no checksum from a release page: a dow<br>a curl command downloading another buf plugin binary with no checksum from a release page: |
| `vault-config-operator:verify:Makefile:553` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading opm binary from release page with no checksum: a download site, class NON<br>a curl command downloading a buf plugin binary with no checksum from a release page: a dow<br>a curl command downloading another buf plugin binary with no checksum from a release page: |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | a curl command fetching a JSON file with peer seed information from a chain registry: not <br>Dockerfile ADD command fetching a specific version binary from a release page with no chec<br>curl downloading opm binary from release page with no checksum: a download site, class NON |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | wget command downloading a detached signature from a release page: not a download site. th<br>a curl command downloading another buf plugin binary with no checksum from a release page:<br>a curl command downloading a buf plugin binary with no checksum from a release page: a dow |
| `postgres:scout:16/bookworm/Dockerfile` | 48 ✓ | 48, 49 | 48 | Dockerfile ADD command fetching a specific version binary from a release page with no chec<br>a curl command downloading a buf plugin binary with no checksum from a release page: a dow |
| `gonka:verify:inference-chain/Makefile:261` | PINNED | SAME_ORIGIN | NONE | Dockerfile ADD command fetching a specific version binary from a release page with no chec<br>curl downloading opm binary from release page with no checksum: a download site, class NON<br>a curl command downloading another buf plugin binary with no checksum from a release page: |
| `gonka:verify:inference-chain/Makefile:297` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading a buf plugin binary with no checksum from a release page: a dow<br>a curl command downloading another buf plugin binary with no checksum from a release page:<br>curl fetching JSON metadata from a URL: not a download site. the line fetches version meta |
| `gonka:verify:decentralized-api/Makefile:153` | PINNED ✓ | SAME_ORIGIN | PINNED | curl fetching JSON metadata from a URL: not a download site. the line fetches version meta<br>curl fetching JSON metadata for release info: not a download site. the line retrieves rele<br>Dockerfile ADD command fetching a specific version binary from a release page with no chec |
| `argocd-operator:verify:Makefile:164` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading opm binary from release page with no checksum: a download site, class NON<br>curl downloading a specific x86_64 binary from a URL without checksum: a download site, cl<br>curl downloading an install script from a GitHub repo, piped to sh: a download site, class |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading an install script from a GitHub repo, piped to sh: a download site, class<br>curl fetching JSON metadata for release info: not a download site. the line retrieves rele<br>curl downloading a specific x86_64 binary from a URL without checksum: a download site, cl |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | a curl command fetching a JSON file with peer seed information from a chain registry: not <br>a curl command downloading a buf plugin binary with no checksum from a release page: a dow<br>a curl command downloading another buf plugin binary with no checksum from a release page: |
| `kube-green:scout:Makefile` | 332 | 332, 348 ✓ | 332, 348 | curl fetching JSON metadata from a URL: not a download site. the line fetches version meta<br>curl downloading a specific x86_64 binary from a URL without checksum: a download site, cl<br>curl downloading an install script from a GitHub repo, piped to sh: a download site, class |
| `kube-green:verify:Makefile:332` | NONE ✓ | SAME_ORIGIN | NONE | curl downloading a specific x86_64 binary from a URL without checksum: a download site, cl<br>curl downloading an install script from a GitHub repo, piped to sh: a download site, class<br>a curl command downloading a buf plugin binary with no checksum from a release page: a dow |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-s4`.
