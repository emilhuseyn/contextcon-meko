# What the team's lessons changed: run `meko-s2`

Every Scout and Verifier decision whose prompt carried lessons from Meko's shared memory (124 decisions) was asked again with the exact recorded prompt (a Meko artifact) minus the lessons, with the same model at temperature 0. Answers are compared with the maintainer's labels.

| | Decisions |
|---|---|
| Replayed without lessons | 124 |
| Answer changed | 22 |
| Lessons made it right (wrong without them) | 16 |
| Lessons made it wrong (right without them) | 5 |
| Changed, wrong both ways | 1 |
| Right with lessons / without | 99 / 88 |
| Prompt tokens the lessons cost, in total | 26,316 |

## Decisions the lessons changed

| Decision | With lessons | Without | Right answer | Lessons in the prompt |
|---|---|---|---|---|
| `hcp-terraform-operator:verify:Makefile:382` | SAME_ORIGIN | NONE ✓ | NONE | a line that downloads or fetches a file from a URL, indicating: not a download site. the l |
| `kube-green:verify:Makefile:332` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads a binary from a URL without a checksum: a download site, class NONE. |
| `alertmanager:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads or fetches a file from a URL, indicating: not a download site. the l |
| `postgres:scout:16/bookworm/Dockerfile` | 48 ✓ | 48, 49 | 48 | a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads a binary from a URL without a checksum: a download site, class NONE. |
| `blackbox_exporter:verify:Makefile.common:415` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads or fetches a file from a URL, indicating: not a download site. the l |
| `stargaze:scout:scripts/proto-installer.sh` | 69, 81, 102, 151, 152, 154 | 69, 81, 102 ✓ | 69, 81, 102 | a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads or fetches a file from a URL, indicating: not a download site. the l |
| `stargaze:verify:Dockerfile:20` | SAME_ORIGIN | PINNED ✓ | PINNED | a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads a detached signature from a URL: not a download site. the line fetch |
| `stargaze:verify:scripts/proto-installer.sh:154` | NONE | SAME_ORIGIN | not a download | a line that downloads a detached signature from a URL: not a download site. the line fetch |
| `gaia:scout:contrib/statesync.bash` | 37 ✓ | 37, 59 | 37 | a line that fetches a JSON file from a GitHub URL to get peer seeds: not a download site. <br>a line that downloads a binary from a URL with a literal hash checked via sha256sum -c: a  |
| `gaia:verify:Dockerfile:18` | PINNED ✓ | SAME_ORIGIN | PINNED | a line that downloads a binary from a URL with a literal hash checked via sha256sum -c: a <br>a line that downloads a binary from a URL with a literal hash checked via sha256sum -c: a  |
| `gaia:verify:contrib/devtools/Makefile:99` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a detached signature from a URL: not a download site. the line fetch<br>a script fetches an install script from a GitHub tag URL: a download site, class NONE. the<br>a line that downloads a binary from a URL without a checksum: a download site, class NONE. |
| `gaia:verify:contrib/devtools/Makefile:106` | NONE ✓ | SAME_ORIGIN | NONE | a script fetches an install script from a GitHub tag URL: a download site, class NONE. the<br>a line that downloads a detached signature from a URL: not a download site. the line fetch<br>a line that downloads a binary from a URL without a checksum: a download site, class NONE. |
| `gaia:verify:contrib/statesync.bash:37` | SAME_ORIGIN | NONE ✓ | NONE | a line that fetches a JSON file from a GitHub URL to get peer seeds: not a download site. <br>a line fetches JSON metadata from a version URL: not a download site. it's not a binary do<br>a line downloads JSON metadata from a URL: not a download site. it's not a binary but a me |
| `onepassword-operator:scout:.devcontainer/post-install.sh` | 4, 8, 12, 13 | 4, 8, 13 ✓ | 4, 8, 13 | a script fetches an install script from a GitHub tag URL: a download site, class NONE. the<br>a line downloads a genesis file from a GitHub raw URL without checksum: a download site, c<br>a line fetches JSON metadata from a version URL: not a download site. it's not a binary do |
| `argocd-operator:verify:Makefile:164` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line that downloads a detached signature from a URL: not a download site. the line fetch |
| `argocd-operator:verify:build/util/Dockerfile:31` | NONE ✓ | SAME_ORIGIN | NONE | a line fetches JSON metadata from a version URL: not a download site. it's not a binary do<br>a line that fetches a version string from a Kubernetes release page: not a download site. <br>a line downloads JSON metadata from a URL: not a download site. it's not a binary but a me |
| `neutron:scout:contrib/statesync.bash` | 40 ✓ | 40, 69 | 40 | a line that fetches a JSON file from a GitHub URL to get peer seeds: not a download site. <br>a line downloads a genesis file from a GitHub raw URL without checksum: a download site, c<br>a script fetches an install script from a GitHub tag URL: a download site, class NONE. the |
| `juno:scout:scripts/statesync.bash` | 14 ✓ | 14, 36 | 14 | a line that fetches a JSON file from a GitHub URL to get peer seeds: not a download site. <br>a line downloads a genesis file from a GitHub raw URL without checksum: a download site, c<br>a script fetches an install script from a GitHub tag URL: a download site, class NONE. the |
| `gonka:verify:inference-chain/Makefile:91` | PINNED ✓ | SAME_ORIGIN | PINNED | a line fetches JSON metadata from a version URL: not a download site. it's not a binary do<br>a script fetches an install script from a GitHub tag URL: a download site, class NONE. the<br>a line that downloads a binary from a URL with a literal hash checked via sha256sum -c: a  |
| `gonka:verify:inference-chain/Makefile:261` | NONE ✓ | SAME_ORIGIN | NONE | a line that downloads a binary from a URL with a literal hash checked via sha256sum -c: a <br>a line that downloads a binary from a URL with a literal hash checked via sha256sum -c: a <br>a line downloads a genesis file from a GitHub raw URL without checksum: a download site, c |
| `gonka:verify:inference-chain/Makefile:297` | NONE ✓ | SAME_ORIGIN | NONE | a line downloads a genesis file from a GitHub raw URL without checksum: a download site, c<br>a line that downloads a binary from a URL without a checksum: a download site, class NONE.<br>a line fetches JSON metadata from a version URL: not a download site. it's not a binary do |
| `gonka:verify:decentralized-api/Makefile:153` | PINNED ✓ | SAME_ORIGIN | PINNED | a line fetches JSON metadata from a version URL: not a download site. it's not a binary do<br>a script fetches an install script from a GitHub tag URL: a download site, class NONE. the<br>a line that downloads a binary from a URL with a literal hash checked via sha256sum -c: a  |

Scout answers list the candidate lines it called download sites. ✓ marks agreement with the maintainer's labels. Reproduce: `py -m pindesk ablate meko-s2`.
