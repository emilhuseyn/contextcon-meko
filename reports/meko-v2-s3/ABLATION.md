# What the team's lessons changed: run `meko-v2-s3`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (54 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 54 |
| Answer changed | 11 |
| Lessons made it right (wrong without them) | 10 |
| Lessons made it wrong (right without them) | 1 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 49 / 40 |
| Prompt tokens the lessons cost, in total | 5,573 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `redis:scout:7.2/debian/Dockerfile` | 45, 79 ✓ | 44, 45, 79 | 45, 79 | wget command downloading a signature file from a URL: not a download site. signature files |
| `alertmanager:scout:Makefile.common` | 402 | 402, 415 ✓ | 402, 415 | wget command downloading a signature file from a URL: not a download site. signature files |
| `mysqld_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | A curl command fetching an install script from a GitHub raw URL: a download site, class NO |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | A curl command fetching an install script from a GitHub raw URL: a download site, class NO |
| `vault-config-operator:verify:Makefile:519` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading a binary from a release page: a download site, class NONE. downlo |
| `vault-config-operator:verify:Makefile:553` | NONE ✓ | SAME_ORIGIN | NONE | curl command downloading a binary from a release page: a download site, class NONE. downlo |
| `gaia:scout:contrib/statesync.bash` | 37 ✓ | 37, 59 | 37 | A curl command fetching a JSON file from a chain registry: not a download site. It retriev<br>A curl command querying an RPC endpoint for blockchain block height: not a download site. <br>A curl command querying an RPC endpoint for blockchain block hash: not a download site. It |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | A curl command querying an RPC endpoint for blockchain block hash: not a download site. It<br>A curl command fetching a JSON file from a chain registry: not a download site. It retriev<br>A curl command querying an RPC endpoint for blockchain block height: not a download site.  |
| `python:scout:3.12/slim-bookworm/Dockerfile` | 63 ✓ | 63, 65 | 63 | wget command downloading a signature file from a URL: not a download site. signature files |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | A curl command fetching a JSON file from a chain registry: not a download site. It retriev |
| `stargaze:verify:scripts/get-buf.sh:7` | NONE ✓ | SAME_ORIGIN | NONE | using curl to fetch command-line arguments as a local HTTP GET body: not a download site. <br>A curl command querying an RPC endpoint for blockchain block hash: not a download site. It<br>curl downloading binary from release URL, no checksum: a download site, class NONE. downlo |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-v2-s3`.
