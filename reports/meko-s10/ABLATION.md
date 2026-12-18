# What the team's lessons changed: run `meko-s10`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (116 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 116 |
| Answer changed | 19 |
| Lessons made it right (wrong without them) | 14 |
| Lessons made it wrong (right without them) | 5 |
| Changed, wrong both ways | 0 |
| Right with lessons / without | 98 / 89 |
| Prompt tokens the lessons cost, in total | 24,191 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `awx-operator:verify:Makefile:142` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a binary from a URL using curl, with no checksum, in a Makefile: a d<br>a line that downloads a binary from a URL using curl, with no checksum, in a Makefile: a d |
| `awx-operator:verify:Makefile:174` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a binary from a URL using curl, with no checksum, in a Makefile: a d<br>a line that downloads a binary from a URL using curl, with no checksum, in a Makefile: a d |
| `juno:verify:Dockerfile:36` | NONE | SAME_ORIGIN ✓ | SAME_ORIGIN | a line that downloads a binary from a URL using curl, with no checksum, in a Makefile: a d<br>a line that downloads a binary from a URL using curl, with no checksum, in a Makefile: a d |
| `osmosis:scout:scripts/archivenode.bash` | 34 ✓ | 24, 34 | 34 | a line that fetches JSON data from a GitHub repository URL using curl and jq, in a bash sc<br>a line that downloads a binary from a URL using wget, from a release page, with a version <br>a line that downloads a binary from a URL using curl, with no checksum, in a Makefile: a d |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | a line that fetches JSON data from a GitHub repository URL using curl and jq, in a bash sc<br>a curl command downloading an install script from a GitHub URL without checksum: a downloa<br>a line that downloads a binary from a URL using curl, with no checksum, in a Makefile: a d |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a curl command downloading an install script from a GitHub URL without checksum: a downloa<br>a line that downloads a binary from a URL using curl, with no checksum, in a Makefile: a d<br>a line that fetches JSON data from a GitHub repository URL using curl and jq, in a bash sc |
| `python:scout:3.12/slim-bookworm/Dockerfile` | 63 ✓ | 63, 65 | 63 | a line that downloads a signature file from a URL using wget, in a Dockerfile: not a downl<br>a line that fetches JSON data from a GitHub repository URL using curl and jq, in a bash sc<br>a line that downloads a binary from a URL using curl, with no checksum, in a Makefile: a d |
| `postgres:scout:16/bookworm/Dockerfile` | 48 ✓ | 48, 49 | 48 | a line that downloads a signature file from a URL using wget, in a Dockerfile: not a downl<br>a line that fetches JSON data from a GitHub repository URL using curl and jq, in a bash sc |
| `kube-green:verify:Makefile:332` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a signature file from a URL using wget, in a Dockerfile: not a downl<br>a line that uses curl to fetch the body of a local HTTP GET request: not a download site. <br>a line that uses wget to fetch the body of a local HTTP GET request: not a download site.  |
| `redis:scout:7.2/debian/Dockerfile` | 45, 79 ✓ | 44, 45, 79 | 45, 79 | a line that downloads a signature file from a URL using wget, in a Dockerfile: not a downl<br>a line that fetches JSON data from a GitHub repository URL using curl and jq, in a bash sc<br>a line that uses wget to fetch the body of a local HTTP GET request: not a download site.  |
| `argocd-operator:verify:Makefile:164` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a signature file from a URL using wget, in a Dockerfile: not a downl<br>curl to download JSON metadata file from a URL in a script: not a download site. downloads<br>a line that uses curl to fetch the body of a local HTTP GET request: not a download site.  |
| `argocd-operator:verify:Makefile:344` | SAME_ORIGIN | NONE ✓ | NONE | curl to fetch JSON metadata from a URL in a script: not a download site. fetches version l<br>a line that downloads a signature file from a URL using wget, in a Dockerfile: not a downl<br>curl to download JSON metadata file from a URL in a script: not a download site. downloads |
| `gaia:scout:contrib/statesync.bash` | 37 ✓ | 37, 59 | 37 | a line that fetches JSON data from a GitHub repository URL using curl and jq, in a bash sc<br>curl to fetch JSON metadata from a URL in a script: not a download site. fetches version l<br>curl to download JSON metadata file from a URL in a script: not a download site. downloads |
| `gaia:verify:contrib/devtools/Makefile:99` | NONE ✓ | SAME_ORIGIN | NONE | curl to download opm binary from a release URL in a Makefile: a download site, class NONE.<br>a line that downloads a signature file from a URL using wget, in a Dockerfile: not a downl<br>curl to download JSON metadata file from a URL in a script: not a download site. downloads |
| `gonka:verify:inference-chain/Makefile:91` | SAME_ORIGIN | PINNED ✓ | PINNED | curl to fetch JSON metadata from a URL in a script: not a download site. fetches version l<br>a line that uses curl to fetch the body of a local HTTP GET request: not a download site. <br>curl to download opm binary from a release URL in a Makefile: a download site, class NONE. |
| `gonka:verify:inference-chain/Makefile:297` | NONE ✓ | SAME_ORIGIN | NONE | curl to fetch JSON metadata from a URL in a script: not a download site. fetches version l<br>a line that uses curl to fetch the body of a local HTTP GET request: not a download site. <br>curl to download opm binary from a release URL in a Makefile: a download site, class NONE. |
| `gonka:verify:decentralized-api/Makefile:153` | SAME_ORIGIN | PINNED ✓ | PINNED | curl to fetch JSON metadata from a URL in a script: not a download site. fetches version l<br>a line that fetches JSON data from a GitHub repository URL using curl and jq, in a bash sc<br>a line that uses curl to fetch the body of a local HTTP GET request: not a download site.  |
| `stargaze:verify:Dockerfile:19` | PINNED ✓ | SAME_ORIGIN | PINNED | Dockerfile uses ADD to fetch a specific version of a library from a release URL: a downloa<br>curl downloads a binary from a release URL with a fixed hash for verification: a download <br>curl downloads a binary from a release URL with a fixed hash for verification: a download  |
| `stargaze:verify:scripts/proto-installer.sh:102` | SAME_ORIGIN | NONE ✓ | NONE | a line that uses curl to fetch the body of a local HTTP GET request: not a download site. <br>curl to fetch JSON metadata from a URL in a script: not a download site. fetches version l<br>curl to download JSON metadata file from a URL in a script: not a download site. downloads |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-s10`.
