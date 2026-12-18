# Audit report: run `meko-s1`

Built on 2026-12-18 18:07 from Meko trace data (datapack `pindesk-meko-s1`: 76 conversations, 185 turns, 523 traced Meko calls) and the YugabyteDB ledger (`decisions`, `sites`, `repos`, `lessons`). Model `qwen/qwen3-4b`, repository order seed 1.

## Trace completeness

155 decisions in the ledger; 155 have a Meko turn with reasoning, plan, metadata, prompt artifact and call trace; 0 missing.

| Agent | Decisions | Model tokens | Median Meko trace calls per decision |
|---|---|---|---|
| curator | 9 | 4,836 | 4 |
| reviewer | 21 | 32,955 | 3 |
| scout | 46 | 77,004 | 3 |
| verifier | 79 | 125,459 | 3 |

## Verdicts

| # | Repository | Commit | Verdict | Download sites | NONE | SAME_ORIGIN | PINNED | Maintainer's verdict | Corrections |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [hashicorp/hcp-terraform-operator](https://github.com/hashicorp/hcp-terraform-operator/tree/b9015517a6230b1c2bc73fcfea942f3762ccf4bd) | `b901551` | **FAIL** | 2 | 1 | 1 | 0 | FAIL | 1 |
| 2 | [osmosis-labs/osmosis](https://github.com/osmosis-labs/osmosis/tree/56a701a596bc81d14a34bf387e57fe057eb9995a) | `56a701a` | **FAIL** | 4 | 2 | 2 | 0 | FAIL | 1 |
| 3 | [redhat-cop/vault-config-operator](https://github.com/redhat-cop/vault-config-operator/tree/3f9b8d367a78cd4d3e6d5c1bb4b46e6b56df80ed) | `3f9b8d3` | **FAIL** | 5 | 5 | 0 | 0 | FAIL | 0 |
| 4 | [ansible/awx-operator](https://github.com/ansible/awx-operator/tree/539d872d581e7ad5013dfb97073d545d72485d40) | `539d872` | **FAIL** | 4 | 4 | 0 | 0 | FAIL | 0 |
| 5 | [CosmosContracts/juno](https://github.com/CosmosContracts/juno/tree/3cda255940596d5e419fcaee81fb0a4071c75273) | `3cda255` | **FAIL** | 2 | 1 | 1 | 0 | FAIL | 0 |
| 6 | [neutron-org/neutron](https://github.com/neutron-org/neutron/tree/9195772be6266b309739e09bfd28780c411b5e96) | `9195772` | **FAIL** | 2 | 1 | 1 | 0 | FAIL | 0 |
| 7 | [prometheus/prometheus](https://github.com/prometheus/prometheus/tree/f7088f164c024ac947f507fdd0e8a76dc49681da) | `f7088f1` | **FAIL** | 5 | 5 | 0 | 0 | FAIL | 2 |
| 8 | [docker-library/postgres](https://github.com/docker-library/postgres/tree/5f4fd2610c1a678ef1bc7ec2962e39f32d895387) | `5f4fd26` | **PASS** | 1 | 0 | 0 | 1 | PASS | 0 |
| 9 | [gonka-ai/gonka](https://github.com/gonka-ai/gonka/tree/aa3c763ab814aa1af9694de76df6fe7dabd3ef50) | `aa3c763` | **FAIL** | 8 | 4 | 1 | 3 | FAIL | 1 |
| 10 | [prometheus/mysqld_exporter](https://github.com/prometheus/mysqld_exporter/tree/998c104e21b5c3bf537f6306d955a5cdd3c292d2) | `998c104` | **FAIL** | 2 | 1 | 1 | 0 | FAIL | 1 |
| 11 | [docker-library/redis](https://github.com/docker-library/redis/tree/6a0352007d6aee0155b1c026203a873268707611) | `6a03520` | **PASS** | 2 | 0 | 0 | 2 | PASS | 0 |
| 12 | [docker-library/python](https://github.com/docker-library/python/tree/89e9db243d3a124a6948af087471e49f91535589) | `89e9db2` | **PASS** | 1 | 0 | 0 | 1 | PASS | 0 |
| 13 | [cosmos/gaia](https://github.com/cosmos/gaia/tree/f3c2627e9e0d12e620ec2de23db211a5fe926f44) | `f3c2627` | **FAIL** | 7 | 5 | 1 | 1 | FAIL | 1 |
| 14 | [kube-green/kube-green](https://github.com/kube-green/kube-green/tree/1045c7062173af5b204863ccd533567aa0492584) | `1045c70` | **FAIL** | 5 | 5 | 0 | 0 | FAIL | 0 |
| 15 | [prometheus/blackbox_exporter](https://github.com/prometheus/blackbox_exporter/tree/8d2968359b47059fd1778b2fcf2dd7486bd2d949) | `8d29683` | **FAIL** | 2 | 2 | 0 | 0 | FAIL | 0 |
| 16 | [argoproj-labs/argocd-operator](https://github.com/argoproj-labs/argocd-operator/tree/41eb8405a317624695bcd15c7df37836619e6ac8) | `41eb840` | **FAIL** | 6 | 5 | 1 | 0 | FAIL | 1 |
| 17 | [1Password/onepassword-operator](https://github.com/1Password/onepassword-operator/tree/cba4e96182a73733d795f1e163d85996eca1caac) | `cba4e96` | **FAIL** | 5 | 5 | 0 | 0 | FAIL | 0 |
| 18 | [prometheus/alertmanager](https://github.com/prometheus/alertmanager/tree/a7725e6b846fbc4be201091264c3e3114ce8c98c) | `a7725e6` | **FAIL** | 2 | 2 | 0 | 0 | FAIL | 0 |
| 19 | [docker-library/golang](https://github.com/docker-library/golang/tree/d083a218e881288d9f17afc99c6a48b445212c92) | `d083a21` | **PASS** | 2 | 0 | 0 | 2 | PASS | 1 |
| 20 | [public-awesome/stargaze](https://github.com/public-awesome/stargaze/tree/2825fe0639083adfdcee468dcb34ecf3289ece93) | `2825fe0` | **FAIL** | 9 | 7 | 0 | 2 | FAIL | 3 |
| 21 | [prometheus/node_exporter](https://github.com/prometheus/node_exporter/tree/0b4b4ee317fed34119e466527d079127c030b82c) | `0b4b4ee` | **FAIL** | 3 | 3 | 0 | 0 | FAIL | 0 |

## Findings that need a fix

Every download site the team classed NONE or SAME_ORIGIN, with the Verifier's reason, the Reviewer's fix, the context Meko supplied and the trace of the decision.

### prometheus/alertmanager `Makefile.common:402`: NONE

- Line: [`curl -s -L $(PROMU_URL) | tar -xvzf - -C $(PROMU_TMP)`](https://github.com/prometheus/alertmanager/blob/a7725e6b846fbc4be201091264c3e3114ce8c98c/Makefile.common#L402)
- Verifier: No hash check; binary is downloaded and extracted without verification. Evidence `Makefile.common:402`.
- Fix (Reviewer): Download the file first, check its hash, then extract it:

  ```sh
  curl -fsSL -o /tmp/tool.tar.gz "$(PROMU_URL)";
  echo "$(TOOL_SHA256)  /tmp/tool.tar.gz" | sha256sum -c -;
  tar -xzf /tmp/tool.tar.gz -C "$(PROMU_TMP)";
  ```

- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `19f86ff2b8653abd276666888f7d9313` in conversation `d882883164e2a5eec16665a8172d07fe`; calls: context_search 539 ms (11 handbook); context_search 25 ms (3 memories); artifact_put 0 ms; prompt artifact `e7987631b598ca5f`
- Explain: `py -m pindesk explain meko-s1 alertmanager:verify:Makefile.common:402`

### prometheus/alertmanager `Makefile.common:415`: NONE

- Line: [`curl -sfL https://raw.githubusercontent.com/golangci/golangci-lint/$(GOLANGCI_LINT_VERSION)/install.sh \`](https://github.com/prometheus/alertmanager/blob/a7725e6b846fbc4be201091264c3e3114ce8c98c/Makefile.common#L415)
- Verifier: The line downloads an install script without verifying its integrity. Evidence `Makefile.common:415`.
- Fix (Reviewer): Pin the installer by commit and hash, or install the binary directly with a pinned hash:

  ```sh
  curl -sSLo $(INSTALL_SH) https://raw.githubusercontent.com/golangci/golangci-lint/$(GOLANGCI_LINT_VERSION)/install.sh;
  echo "$(INSTALL_SHA256)  $(INSTALL_SH)" | sha256sum -c -;
  chmod +x $(INSTALL_SH);
  ```

- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `397e22a9a6b025592a4091c8f7845580` in conversation `d882883164e2a5eec16665a8172d07fe`; calls: context_search 500 ms (9 handbook); context_search 46 ms (3 memories); artifact_put 0 ms; prompt artifact `9b8590732b8a2a7e`
- Explain: `py -m pindesk explain meko-s1 alertmanager:verify:Makefile.common:415`

### argoproj-labs/argocd-operator `Makefile:125`: NONE

- Line: [`@curl -sSLo config/crd/bases/argocd-image-updater.argoproj.io_imageupdaters.yaml https://raw.githubusercontent.com/argoproj-labs/argocd-image-updater/`](https://github.com/argoproj-labs/argocd-operator/blob/41eb8405a317624695bcd15c7df37836619e6ac8/Makefile#L125)
- Verifier: The line downloads a YAML file without checking its contents against a hash or signature.
- Fix (Reviewer): Replace the YAML file download with a pinned hash. For example, add `ARG CONFIG_SHA256_x86_64=<64 hex>` and check with `sha256sum -c`.
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Dockerfile ADD --checksum, 02-pinned-idioms > Detached signatures with a pinned key; 3 team lessons
- Trace: turn `2822d317f2f0f36dfe6d80462bc84e5f` in conversation `49451f94376f55529a4abe5464a55b92`; calls: context_search 618 ms (7 handbook); context_search 52 ms (3 memories); artifact_put 0 ms; prompt artifact `abde9037b57a0ba5`
- Explain: `py -m pindesk explain meko-s1 argocd-operator:verify:Makefile:125`

### argoproj-labs/argocd-operator `Makefile:164`: SAME_ORIGIN

- Line: [`curl -sSLo $(OPERATOR_SDK) https://github.com/operator-framework/operator-sdk/releases/download/$(OPERATOR_SDK_VERSION)/operator-sdk_$${OS}_$${ARCH} ;`](https://github.com/argoproj-labs/argocd-operator/blob/41eb8405a317624695bcd15c7df37836619e6ac8/Makefile#L164)
- Verifier: The hash is fetched from the same host (github.com) in the same release. Evidence `Makefile:164`.
- Fix (Reviewer): Replace the operator-sdk download with a pinned hash. For example, add `ARG OPERATOR_SDK_SHA256_x86_64=<64 hex>` and check with `sha256sum -c`.
- Maintainer: disagrees, label NONE
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `55dc8a0c71b3c331add0a7a685e5e49d` in conversation `49451f94376f55529a4abe5464a55b92`; calls: context_search 671 ms (9 handbook); context_search 61 ms (3 memories); artifact_put 0 ms; prompt artifact `70f83c4198c5453b`
- Explain: `py -m pindesk explain meko-s1 argocd-operator:verify:Makefile:164`

### argoproj-labs/argocd-operator `Makefile:344`: NONE

- Line: [`curl -sSLo $(OPM) https://github.com/operator-framework/operator-registry/releases/download/v1.73.0/$${OS}-$${ARCH}-opm ;\`](https://github.com/argoproj-labs/argocd-operator/blob/41eb8405a317624695bcd15c7df37836619e6ac8/Makefile#L344)
- Verifier: The opm binary is fetched without integrity checks.
- Fix (Reviewer): Replace the opm binary download with a pinned hash. For example, add `ARG OPM_SHA256_x86_64=<64 hex>` and check with `sha256sum -c`.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > Detached signatures with a pinned key; 3 team lessons
- Trace: turn `b463f7ea223bad447088da6d242bf743` in conversation `49451f94376f55529a4abe5464a55b92`; calls: context_search 697 ms (4 handbook); context_search 41 ms (3 memories); artifact_put 0 ms; prompt artifact `d5a8cc2ad7e9f235`
- Explain: `py -m pindesk explain meko-s1 argocd-operator:verify:Makefile:344`

### argoproj-labs/argocd-operator `build/util/Dockerfile:31`: NONE

- Line: [`curl "https://awscli.amazonaws.com/awscli-exe-linux-${AWS_ARCH}.zip" -o "awscliv2.zip" && \`](https://github.com/argoproj-labs/argocd-operator/blob/41eb8405a317624695bcd15c7df37836619e6ac8/build/util/Dockerfile#L31)
- Verifier: The binary is downloaded without verification, no hash or signature check. Evidence `build/util/Dockerfile:31`.
- Fix (Reviewer): Replace the awscliv2.zip download with a pinned hash. For example, add `ARG AWSCLI_SHA256_x86_64=<64 hex>` and check with `sha256sum -c`.
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash, 02-pinned-idioms > Dockerfile ADD --checksum; 3 team lessons
- Trace: turn `bc1c6b85636f36cccb9b4378427129a5` in conversation `49451f94376f55529a4abe5464a55b92`; calls: context_search 675 ms (12 handbook); context_search 86 ms (3 memories); artifact_put 0 ms; prompt artifact `38c36a2f24f28a2b`
- Explain: `py -m pindesk explain meko-s1 argocd-operator:verify:build/util/Dockerfile:31`

### argoproj-labs/argocd-operator `build/util/Dockerfile:37`: NONE

- Line: [`RUN curl -sL https://aka.ms/InstallAzureCLIDeb | bash && \`](https://github.com/argoproj-labs/argocd-operator/blob/41eb8405a317624695bcd15c7df37836619e6ac8/build/util/Dockerfile#L37)
- Verifier: The line downloads an install script without verifying its integrity. Evidence `build/util/Dockerfile:37`.
- Fix (Reviewer): Replace the install script with a pinned hash. For example, add `ARG AZURE_CLI_SHA256_x86_64=<64 hex>` and check with `sha256sum -c`.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `838dd20f6f8148e9ce07659c86746d94` in conversation `49451f94376f55529a4abe5464a55b92`; calls: context_search 528 ms (10 handbook); context_search 28 ms (3 memories); artifact_put 1 ms; prompt artifact `7645ee2317bccb30`
- Explain: `py -m pindesk explain meko-s1 argocd-operator:verify:build/util/Dockerfile:37`

### argoproj-labs/argocd-operator `build/util/Dockerfile:41`: NONE

- Line: [`RUN curl -sL https://sdk.cloud.google.com > /tmp/install.sh && \`](https://github.com/argoproj-labs/argocd-operator/blob/41eb8405a317624695bcd15c7df37836619e6ac8/build/util/Dockerfile#L41)
- Verifier: The line downloads an install script without verifying its integrity. Evidence `build/util/Dockerfile:41`.
- Fix (Reviewer): Replace the install script with a pinned hash. For example, add `ARG GCP_SDK_SHA25ity_x86_64=<64 hex>` and check with `sha256sum -c`.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `7455457dded3b18b313317bc50a77218` in conversation `49451f94376f55529a4abe5464a55b92`; calls: context_search 533 ms (11 handbook); context_search 37 ms (3 memories); artifact_put 0 ms; prompt artifact `51a02db993bd541c`
- Explain: `py -m pindesk explain meko-s1 argocd-operator:verify:build/util/Dockerfile:41`

### ansible/awx-operator `Makefile:142`: NONE

- Line: [`curl -sSLo - https://github.com/kubernetes-sigs/kustomize/releases/download/kustomize/v5.6.0/kustomize_v5.6.0_$(OS)_$(ARCH).tar.gz | \`](https://github.com/ansible/awx-operator/blob/539d872d581e7ad5013dfb97073d545d72485d40/Makefile#L142)
- Verifier: No checksum or verification of the downloaded binary.
- Fix (Reviewer): Add SHA256 checksum for the kustomize binary downloaded from https://github.com/kubernetes-sigs/kustomize/releases/download/kustomize/v5.6.0/kustomize_v5.6.0_$(OS)_$(ARCH).tar.gz. Check the hash after download and fail on mismatch.
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Dockerfile ADD --checksum; 2 team lessons
- Trace: turn `4b0d931735fe07af9e45cababd6e4ae8` in conversation `b0e19d19cc9f9f99bab802a3ae91ba28`; calls: context_search 797 ms (8 handbook); context_search 32 ms (2 memories); artifact_put 1 ms; prompt artifact `a8b809b4c8e800f8`
- Explain: `py -m pindesk explain meko-s1 awx-operator:verify:Makefile:142`

### ansible/awx-operator `Makefile:158`: NONE

- Line: [`curl -sSLo $(ANSIBLE_OPERATOR) https://github.com/operator-framework/ansible-operator-plugins/releases/download/$(OPERATOR_SDK_VERSION)/ansible-operat`](https://github.com/ansible/awx-operator/blob/539d872d581e7ad5013dfb97073d545d72485d40/Makefile#L158)
- Verifier: No checksum verification performed, binary downloaded directly from URL. Evidence `Makefile:158`.
- Fix (Reviewer): Add SHA256 checksum for the ansible-operator binary downloaded from https://github.com/operator-framework/ansible-operator-plugins/releases/download/$(OPERATOR_SDK_VERSION)/ansible-operator_$(OS)_$(ARCH). Check the hash after download and fail on mismatch.
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash, 02-pinned-idioms > Dockerfile ADD --checksum; 2 team lessons
- Trace: turn `c934dd069b26377891ed91b622134807` in conversation `b0e19d19cc9f9f99bab802a3ae91ba28`; calls: context_search 709 ms (10 handbook); context_search 37 ms (2 memories); artifact_put 0 ms; prompt artifact `82a7dd64de501c27`
- Explain: `py -m pindesk explain meko-s1 awx-operator:verify:Makefile:158`

### ansible/awx-operator `Makefile:174`: NONE

- Line: [`curl -sSLo $(OPERATOR_SDK) https://github.com/operator-framework/operator-sdk/releases/download/$(OPERATOR_SDK_VERSION)/operator-sdk_$(OS)_$(ARCH) ;\`](https://github.com/ansible/awx-operator/blob/539d872d581e7ad5013dfb97073d545d72485d40/Makefile#L174)
- Verifier: No checksum or verification of downloaded binary. Evidence `Makefile:174`.
- Fix (Reviewer): Add SHA256 checksum for the operator-sdk binary downloaded from https://github.com/operator-framework/operator-sdk/releases/download/$(OPERATOR_SDK_VERSION)/operator-sdk_$(OS)_$(ARCH). Check the hash after download and fail on mismatch.
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 2 team lessons
- Trace: turn `fb0d0f2f4c7cd96b842a0a89752d5630` in conversation `b0e19d19cc9f9f99bab802a3ae91ba28`; calls: context_search 616 ms (9 handbook); context_search 45 ms (2 memories); artifact_put 1 ms; prompt artifact `5f099d91fcb3e35a`
- Explain: `py -m pindesk explain meko-s1 awx-operator:verify:Makefile:174`

### ansible/awx-operator `Makefile:206`: NONE

- Line: [`curl -sSLo $(OPM) https://github.com/operator-framework/operator-registry/releases/download/v1.55.0/$(OS)-$(ARCH)-opm ;\`](https://github.com/ansible/awx-operator/blob/539d872d581e7ad5013dfb97073d545d72485d40/Makefile#L206)
- Verifier: No checksum or verification of downloaded binary. Evidence `Makefile:206`.
- Fix (Reviewer): Add SHA256 checksum for the opm binary downloaded from https://github.com/operator-framework/operator-registry/releases/download/v1.55.0/$(OS)-$(ARCH)-opm. Check the hash after download and fail on mismatch.
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 2 team lessons
- Trace: turn `74c9ce77f4c98185519c520fe6fe4ad1` in conversation `b0e19d19cc9f9f99bab802a3ae91ba28`; calls: context_search 965 ms (10 handbook); context_search 64 ms (2 memories); artifact_put 0 ms; prompt artifact `789ee3f7af15d6ee`
- Explain: `py -m pindesk explain meko-s1 awx-operator:verify:Makefile:206`

### prometheus/blackbox_exporter `Makefile.common:402`: NONE

- Line: [`curl -s -L $(PROMU_URL) | tar -xvzf - -C $(PROMU_TMP)`](https://github.com/prometheus/blackbox_exporter/blob/8d2968359b47059fd1778b2fcf2dd7486bd2d949/Makefile.common#L402)
- Verifier: No hash or signature check; binary is downloaded and extracted without verification. Evidence `Makefile.common:402`.
- Fix (Reviewer): Download the file first, check its hash, then extract it:

  ```sh
  curl -fsSL -o /tmp/tool.tar.gz "$(PROMU_URL)";
  echo "$(TOOL_SHA256)  /tmp/tool.tar.gz" | sha256sum -c -;
  tar -xzf /tmp/tool.tar.gz -C "$(PROMU_TMP)";
  ```

- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `6ad40e1c2ca72bda6dec5d03748a6407` in conversation `8802410109c857db1a931399428becc9`; calls: context_search 478 ms (11 handbook); context_search 46 ms (3 memories); artifact_put 0 ms; prompt artifact `56ae35907b92105b`
- Explain: `py -m pindesk explain meko-s1 blackbox_exporter:verify:Makefile.common:402`

### prometheus/blackbox_exporter `Makefile.common:415`: NONE

- Line: [`curl -sfL https://raw.githubusercontent.com/golangci/golangci-lint/$(GOLANGCI_LINT_VERSION)/install.sh \`](https://github.com/prometheus/blackbox_exporter/blob/8d2968359b47059fd1778b2fcf2dd7486bd2d949/Makefile.common#L415)
- Verifier: The line downloads an install script without verifying its integrity. Evidence `Makefile.common:415`.
- Fix (Reviewer): Pin the installer by commit and hash, or install the binary directly with a pinned hash:

  ```sh
  curl -sSLo $(INSTALL_SH) https://raw.githubusercontent.com/golangci/golangci-lint/$(GOLANGCI_LINT_VERSION)/install.sh;
  echo "$(INSTALL_SHA256)  $(INSTALL_SH)" | sha256sum -c -;
  chmod +x $(INSTALL_SH);
  ```

- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `9bc77f66763970f5b49397dd2bd286bf` in conversation `8802410109c857db1a931399428becc9`; calls: context_search 600 ms (9 handbook); context_search 37 ms (3 memories); artifact_put 0 ms; prompt artifact `1784bdb471385b2b`
- Explain: `py -m pindesk explain meko-s1 blackbox_exporter:verify:Makefile.common:415`

### cosmos/gaia `contrib/devtools/Makefile:80`: NONE

- Line: [`curl -sSOL "https://github.com/protocolbuffers/protobuf/releases/download/v${PROTOC_VERSION}/${PROTOC_ZIP}"; \`](https://github.com/cosmos/gaia/blob/f3c2627e9e0d12e620ec2de23db211a5fe926f44/contrib/devtools/Makefile#L80)
- Verifier: No hash or signature check is performed on the downloaded binary.
- Fix (Reviewer): Replace the downloaded SHA256SUMS with literal hashes per architecture in the repository, for example an ARG PROTOC_SHA256_x86_64=<64 hex> and check with sha256sum -c
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash, 02-pinned-idioms > Dockerfile ADD --checksum; 3 team lessons
- Trace: turn `9c72e5d63bbcdcf6db2d29f29ac4e913` in conversation `cf311322aac2233480b20a4c062954ff`; calls: context_search 545 ms (10 handbook); context_search 54 ms (3 memories); artifact_put 1 ms; prompt artifact `4359609479b7676e`
- Explain: `py -m pindesk explain meko-s1 gaia:verify:contrib/devtools/Makefile:80`

### cosmos/gaia `contrib/devtools/Makefile:92`: NONE

- Line: [`curl -sSOL "https://github.com/bufbuild/buf/releases/download/v${BUF_VERSION}/buf-${UNAME_S}-${UNAME_M}"; \`](https://github.com/cosmos/gaia/blob/f3c2627e9e0d12e620ec2de23db211a5fe926f44/contrib/devtools/Makefile#L92)
- Verifier: No hash or signature check is performed on the downloaded binary.
- Fix (Reviewer): Replace the downloaded binary with literal hashes per architecture in the repository, for example an ARG BUF_SHA256_x86_64=<64 hex> and check with sha256sum -c
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Dockerfile ADD --checksum; 3 team lessons
- Trace: turn `54649a6d3c5f35223b12087e42571890` in conversation `cf311322aac2233480b20a4c062954ff`; calls: context_search 619 ms (10 handbook); context_search 60 ms (3 memories); artifact_put 0 ms; prompt artifact `9e2c146c5674e2ac`
- Explain: `py -m pindesk explain meko-s1 gaia:verify:contrib/devtools/Makefile:92`

### cosmos/gaia `contrib/devtools/Makefile:99`: NONE

- Line: [`curl -sSOL "https://github.com/bufbuild/buf/releases/download/v${BUF_VERSION}/protoc-gen-buf-check-breaking-${UNAME_S}-${UNAME_M}"; \`](https://github.com/cosmos/gaia/blob/f3c2627e9e0d12e620ec2de23db211a5fe926f44/contrib/devtools/Makefile#L99)
- Verifier: No hash or checksum is checked against the downloaded binary. Evidence `contrib/devtools/Makefile:99`.
- Fix (Reviewer): Replace the downloaded binary with literal hashes per architecture in the repository, for example an ARG BUF_CHECK_BREAKING_SHA256_x86_64=<64 hex> and check with sha256sum -c
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Dockerfile ADD --checksum; 3 team lessons
- Trace: turn `2158d717105e081a6ad8dc9468807ad5` in conversation `cf311322aac2233480b20a4c062954ff`; calls: context_search 604 ms (8 handbook); context_search 39 ms (3 memories); artifact_put 0 ms; prompt artifact `f0530d64224132ae`
- Explain: `py -m pindesk explain meko-s1 gaia:verify:contrib/devtools/Makefile:99`

### cosmos/gaia `contrib/devtools/Makefile:106`: NONE

- Line: [`curl -sSOL "https://github.com/bufbuild/buf/releases/download/v${BUF_VERSION}/protoc-gen-buf-check-lint-${UNAME_S}-${UNAME_M}"; \`](https://github.com/cosmos/gaia/blob/f3c2627e9e0d12e620ec2de23db211a5fe926f44/contrib/devtools/Makefile#L106)
- Verifier: No checksum or verification of downloaded binary. Evidence `contrib/devtools/Makefile:106`.
- Fix (Reviewer): Replace the downloaded binary with literal hashes per architecture in the repository, for example an ARG BUF_CHECK_LINT_SHA256_x86_64=<64 hex> and check with sha256sum -c
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > Dockerfile ADD --checksum; 3 team lessons
- Trace: turn `72e70b3443cd200662ecb2abd20a70bd` in conversation `cf311322aac2233480b20a4c062954ff`; calls: context_search 548 ms (10 handbook); context_search 35 ms (3 memories); artifact_put 0 ms; prompt artifact `a0a07134dc43bf0d`
- Explain: `py -m pindesk explain meko-s1 gaia:verify:contrib/devtools/Makefile:106`

### cosmos/gaia `contrib/get_node.sh:8`: NONE

- Line: [`wget http://nodejs.org/dist/${VERSION}/${NODE_FULL}.tar.gz -O ~/.local/node/${NODE_FULL}.tar.gz`](https://github.com/cosmos/gaia/blob/f3c2627e9e0d12e620ec2de23db211a5fe926f44/contrib/get_node.sh#L8)
- Verifier: No checksum or verification of the downloaded binary.
- Fix (Reviewer): Replace the downloaded binary with literal hashes per architecture in the repository, for example an ARG NODE_SHA256_x86_64=<64 hex> and check with sha256sum -c
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `cb60ffb3d0c7d43b06eb27c96ea5db4a` in conversation `cf311322aac2233480b20a4c062954ff`; calls: context_search 611 ms (10 handbook); context_search 30 ms (3 memories); artifact_put 0 ms; prompt artifact `64c6264bf07e26e1`
- Explain: `py -m pindesk explain meko-s1 gaia:verify:contrib/get_node.sh:8`

### cosmos/gaia `contrib/statesync.bash:37`: SAME_ORIGIN

- Line: [`wget https://github.com/cosmos/mainnet/raw/master/genesis/genesis.cosmoshub-4.json.gz`](https://github.com/cosmos/gaia/blob/f3c2627e9e0d12e620ec2de23db211a5fe926f44/contrib/statesync.bash#L37)
- Verifier: The hash is fetched from the same server, not a pinned value in the repo. Evidence `contrib/statesync.bash:37`.
- Fix (Reviewer): Replace the downloaded binary with literal hashes per architecture in the repository, for example an ARG GENESIS_SHA256_x86_64=<64 hex> and check with sha256sum -c
- Maintainer: disagrees, label NONE
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `0f1dbfb3cc26629ad563677d76c0798f` in conversation `cf311322aac2233480b20a4c062954ff`; calls: context_search 599 ms (12 handbook); context_search 37 ms (3 memories); artifact_put 1 ms; prompt artifact `00845c31fa1f2d9c`
- Explain: `py -m pindesk explain meko-s1 gaia:verify:contrib/statesync.bash:37`

### gonka-ai/gonka `decentralized-api/Makefile:153`: SAME_ORIGIN

- Line: [`curl -fsSL -o "$$archive" '$(WASMVM_STATIC_LINUX_X64_URL)'; \`](https://github.com/gonka-ai/gonka/blob/aa3c763ab814aa1af9694de76df6fe7dabd3ef50/decentralized-api/Makefile#L153)
- Verifier: Checksum expected from same origin, not pinned in repo. Evidence `decentralized-api/Makefile:153`.
- Fix (Reviewer): Replace the downloaded checksums.txt with literal hashes per architecture in the repository. Example: ARG LIB_SHA256_x86_64=<64 hex> and check with sha256sum -c.
- Maintainer: disagrees, label PINNED
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > Detached signatures with a pinned key, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `d4619114be127d4e81e329e2a3d84765` in conversation `a9636fa6c1b3563fd2ec4c767db8761f`; calls: context_search 630 ms (5 handbook); context_search 71 ms (3 memories); artifact_put 1 ms; prompt artifact `381f0411a4c53804`
- Explain: `py -m pindesk explain meko-s1 gonka:verify:decentralized-api/Makefile:153`

### gonka-ai/gonka `inference-chain/Makefile:53`: NONE

- Line: [`@curl -L -o /tmp/wasmvm-static/libwasmvm.a $(WASMVM_STATIC_DARWIN_URL)`](https://github.com/gonka-ai/gonka/blob/aa3c763ab814aa1af9694de76df6fe7dabd3ef50/inference-chain/Makefile#L53)
- Verifier: No checksum or verification of downloaded binary. Evidence `inference-chain/Makefile:53`.
- Fix (Reviewer): Download the binary first, then verify it with a SHA256 hash from the repository. Example: curl -fsSL -o /tmp/wasmvm-static/libwasmvm.a $(WASMVM_STATIC_DARWIN_URL); echo "$(WASMVM_STATIC_DARWIN_SHA256)  /tmp/wasmvm-static/libwasmvm.a" | sha256sum -c -
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `f2b0df0d7d85c9480ab7817e64c12d63` in conversation `a9636fa6c1b3563fd2ec4c767db8761f`; calls: context_search 590 ms (11 handbook); context_search 53 ms (3 memories); artifact_put 1 ms; prompt artifact `cd65505467b4bedb`
- Explain: `py -m pindesk explain meko-s1 gonka:verify:inference-chain/Makefile:53`

### gonka-ai/gonka `inference-chain/Makefile:261`: NONE

- Line: [`curl -L -o /lib/wasmvm-static/libwasmvm_muslc.x86_64.a $(WASMVM_STATIC_LINUX_X64_URL) && \`](https://github.com/gonka-ai/gonka/blob/aa3c763ab814aa1af9694de76df6fe7dabd3ef50/inference-chain/Makefile#L261)
- Verifier: No checksum or verification of the downloaded binary is performed.
- Fix (Reviewer): Download the binary first, then verify it with a SHA256 hash from the repository. Example: curl -L -o /lib/wasmvm-static/libwasmvm_muslc.x86_64.a $(WASMVM_STATIC_LINUX_X64_URL); echo "$(WASMVM_STATIC_LINUX_X64_SHA256)  /lib/wasmvm-static/libwasmvm_muslc.x86_64.a" | sha256sum -c -
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `5ccd84b0c09160235cb9921fb7adb87b` in conversation `a9636fa6c1b3563fd2ec4c767db8761f`; calls: context_search 516 ms (11 handbook); context_search 48 ms (3 memories); artifact_put 1 ms; prompt artifact `6c131b22cc25174c`
- Explain: `py -m pindesk explain meko-s1 gonka:verify:inference-chain/Makefile:261`

### gonka-ai/gonka `inference-chain/Makefile:278`: NONE

- Line: [`curl -L -o /lib/wasmvm-static/libwasmvm_muslc.aarch64.a $(WASMVM_STATIC_LINUX_ARM64_URL) && \`](https://github.com/gonka-ai/gonka/blob/aa3c763ab814aa1af9694de76df6fe7dabd3ef50/inference-chain/Makefile#L278)
- Verifier: No checksum or verification of the downloaded binary is performed.
- Fix (Reviewer): Download the binary first, then verify it with a SHA256 hash from the repository. Example: curl -L -o /lib/wasmvm-static/libwasmvm_muslc.aarch64.a $(WASMVM_STATIC_LINUX_ARM64_URL); echo "$(WASMVM_STATIC_LINUX_ARM64_SHA256)  /lib/wasmvm-static/libwasmvm_muslc.aarch64.a" | sha256sum -c -
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `52c5ea07c951e2ffc172885f92a75570` in conversation `a9636fa6c1b3563fd2ec4c767db8761f`; calls: context_search 609 ms (11 handbook); context_search 65 ms (3 memories); artifact_put 0 ms; prompt artifact `8d5a60a774d6bf77`
- Explain: `py -m pindesk explain meko-s1 gonka:verify:inference-chain/Makefile:278`

### gonka-ai/gonka `inference-chain/Makefile:297`: NONE

- Line: [`curl -L -o /tmp/wasmvm-static-$(OS)-$(ARCH)/libwasmvm.a $(WASMVM_STATIC_DARWIN_URL); \`](https://github.com/gonka-ai/gonka/blob/aa3c763ab814aa1af9694de76df6fe7dabd3ef50/inference-chain/Makefile#L297)
- Verifier: No hash or signature check is performed on the downloaded binary.
- Fix (Reviewer): Download the binary first, then verify it with a SHA256 hash from the repository. Example: curl -L -o /tmp/wasmvm-static-$(OS)-$(ARCH)/libwasmvm.a $(WASMVM_STATIC_DARWIN_URL); echo "$(WASMVM_STATIC_DARWIN_SHA256)  /tmp/wasmvm-static-$(OS)-$(ARCH)/libwasmvm.a" | sha256sum -c -
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes; 3 team lessons
- Trace: turn `51c8a4cfcc872c33f751b6994c74d516` in conversation `a9636fa6c1b3563fd2ec4c767db8761f`; calls: context_search 706 ms (8 handbook); context_search 47 ms (3 memories); artifact_put 0 ms; prompt artifact `55fad47c8479bab7`
- Explain: `py -m pindesk explain meko-s1 gonka:verify:inference-chain/Makefile:297`

### hashicorp/hcp-terraform-operator `Makefile:343`: SAME_ORIGIN

- Line: [`curl -sSLo $(OPERATOR_SDK) https://github.com/operator-framework/operator-sdk/releases/download/$(OPERATOR_SDK_VERSION)/operator-sdk_$${OS}_$${ARCH} ;`](https://github.com/hashicorp/hcp-terraform-operator/blob/b9015517a6230b1c2bc73fcfea942f3762ccf4bd/Makefile#L343)
- Verifier: The checksum is fetched from the same host (github.com) in the same release. Evidence `Makefile:343`.
- Fix (Reviewer): Replace the downloaded `checksums.txt` with literal hashes per architecture in the repository, for example an `ARG LIB_SHA256_x86_64=<64 hex>` and `ARG LIB_SHA256_aarch64=<64 hex>`, and check with `sha256sum -c`. Update the literals in the same change that bumps the version.
- Maintainer: disagrees, label NONE
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 0 team lessons
- Trace: turn `a44bd104023c7a624080ca751cf3f86a` in conversation `b24c900e84ec49fe4881253bd4284507`; calls: context_search 662 ms (9 handbook); context_search 62 ms; artifact_put 1 ms; prompt artifact `1096a0f71f5c95c5`
- Explain: `py -m pindesk explain meko-s1 hcp-terraform-operator:verify:Makefile:343`

### hashicorp/hcp-terraform-operator `Makefile:382`: NONE

- Line: [`curl -sSLo $(OPM) https://github.com/operator-framework/operator-registry/releases/download/v1.23.0/$${OS}-$${ARCH}-opm ;\`](https://github.com/hashicorp/hcp-terraform-operator/blob/b9015517a6230b1c2bc73fcfea942f3762ccf4bd/Makefile#L382)
- Verifier: The opm binary is downloaded without verification, no hash or signature check is performed.
- Fix (Reviewer): Add the expected hash next to the version, check it right after the download, and fail on mismatch: TOOL_SHA256_linux_amd64 ?= <64 hex from the release you reviewed> ; curl -sSLo $(TOOL) https://github.com/operator-framework/operator-registry/releases/download/v1.23.0/$${OS}-$${ARCH}-opm ; echo "$(TOOL_SHA256_$${OS}_$${ARCH})  $(TOOL)" | sha256sum -c - ; chmod +x $(TOOL) ;
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 0 team lessons
- Trace: turn `84fee7622af4bf49470c95ef5e71cef1` in conversation `b24c900e84ec49fe4881253bd4284507`; calls: context_search 744 ms (9 handbook); context_search 42 ms; artifact_put 0 ms; prompt artifact `57635271bc64a12f`
- Explain: `py -m pindesk explain meko-s1 hcp-terraform-operator:verify:Makefile:382`

### CosmosContracts/juno `Dockerfile:36`: SAME_ORIGIN

- Line: [`wget https://github.com/CosmWasm/wasmvm/releases/download/$WASMVM_VERSION/libwasmvm_muslc.$(uname -m).a \`](https://github.com/CosmosContracts/juno/blob/3cda255940596d5e419fcaee81fb0a4071c75273/Dockerfile#L36)
- Verifier: Checksum is fetched from same origin, but not pinned in repo. Evidence `Dockerfile:36`.
- Fix (Reviewer): Replace the downloaded `checksums.txt` with literal hashes per architecture in the repository, for example an `ARG LIB_SHA256_x86_64=<64 hex>` and `ARG LIB_SHA256_aarch64=<64 hex>`, and check with `sha256sum -c`. Update the literals in the same change that bumps the version.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > Detached signatures with a pinned key; 2 team lessons
- Trace: turn `bb23e1164f5aeac1f139dc28f96da56b` in conversation `9664e80543c36cdc0a1b26d237fd4198`; calls: context_search 712 ms (4 handbook); context_search 78 ms (2 memories); artifact_put 1 ms; prompt artifact `d76c4ed918021ada`
- Explain: `py -m pindesk explain meko-s1 juno:verify:Dockerfile:36`

### CosmosContracts/juno `scripts/statesync.bash:14`: NONE

- Line: [`wget https://download.dimi.sh/juno-phoenix2-genesis.tar.gz`](https://github.com/CosmosContracts/juno/blob/3cda255940596d5e419fcaee81fb0a4071c75273/scripts/statesync.bash#L14)
- Verifier: The download site fetches a binary without checking its integrity.
- Fix (Reviewer): Add the expected hash next to the version, check it right after the download, and fail on mismatch: TOOL_SHA256_<os>_<arch>?= <64 hex from the release you reviewed>, then verify with sha256sum -c.
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Detached signatures with a pinned key; 2 team lessons
- Trace: turn `2906fd17962c60441ee3c99ea893ee86` in conversation `9664e80543c36cdc0a1b26d237fd4198`; calls: context_search 515 ms (11 handbook); context_search 40 ms (2 memories); artifact_put 1 ms; prompt artifact `993e8f27fa207ea3`
- Explain: `py -m pindesk explain meko-s1 juno:verify:scripts/statesync.bash:14`

### kube-green/kube-green `.devcontainer/post-install.sh:4`: NONE

- Line: [`curl -Lo ./kind https://kind.sigs.k8s.io/dl/latest/kind-linux-amd64`](https://github.com/kube-green/kube-green/blob/1045c7062173af5b204863ccd533567aa0492584/.devcontainer/post-install.sh#L4)
- Verifier: No checksum or verification of the downloaded binary is performed.
- Fix (Reviewer): Add SHA256 checksum for kind and verify after download. Example: echo "<SHA256>  ./kind" | sha256sum -c -
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `165b6d2680de86fd68870d80c77cf272` in conversation `751c3d58e99c3f547c59b92e67a1afa1`; calls: context_search 545 ms (11 handbook); context_search 48 ms (3 memories); artifact_put 1 ms; prompt artifact `1f7c0cd6761a7ef5`
- Explain: `py -m pindesk explain meko-s1 kube-green:verify:.devcontainer/post-install.sh:4`

### kube-green/kube-green `.devcontainer/post-install.sh:8`: NONE

- Line: [`curl -L -o kubebuilder https://go.kubebuilder.io/dl/latest/linux/amd64`](https://github.com/kube-green/kube-green/blob/1045c7062173af5b204863ccd533567aa0492584/.devcontainer/post-install.sh#L8)
- Verifier: No checksum or verification of the downloaded binary. Evidence `.devcontainer/post-install.sh:8`.
- Fix (Reviewer): Pin kubebuilder version and add SHA256 check. Example: curl -L -o kubebuilder https://go.kubebuilder.io/dl/latest/linux/amd64 ; echo "<SHA256>  kubebuilder" | sha256sum -c -
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `5c7b5b3af258335344fb7de5de7c66d7` in conversation `751c3d58e99c3f547c59b92e67a1afa1`; calls: context_search 543 ms (11 handbook); context_search 22 ms (3 memories); artifact_put 1 ms; prompt artifact `588572e527a956b7`
- Explain: `py -m pindesk explain meko-s1 kube-green:verify:.devcontainer/post-install.sh:8`

### kube-green/kube-green `.devcontainer/post-install.sh:13`: NONE

- Line: [`curl -LO "https://dl.k8s.io/release/$KUBECTL_VERSION/bin/linux/amd64/kubectl"`](https://github.com/kube-green/kube-green/blob/1045c7062173af5b204863ccd533567aa0492584/.devcontainer/post-install.sh#L13)
- Verifier: No check performed on downloaded kubectl binary. Evidence `.devcontainer/post-install.sh:13`.
- Fix (Reviewer): Pin KUBECTL_VERSION and add SHA256 check. Example: curl -LO "https://dl.k8s.io/release/$KUBECTL_VERSION/bin/linux/amd64/kubectl" ; echo "<SHA256>  kubectl" | sha256sum -c -
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `851ab4752aacf30ec5c4b8506fba8c5f` in conversation `751c3d58e99c3f547c59b92e67a1afa1`; calls: context_search 591 ms (11 handbook); context_search 63 ms (3 memories); artifact_put 0 ms; prompt artifact `be272cd0f1633dd0`
- Explain: `py -m pindesk explain meko-s1 kube-green:verify:.devcontainer/post-install.sh:13`

### kube-green/kube-green `Makefile:332`: NONE

- Line: [`curl -sSLo $(OPERATOR_SDK) https://github.com/operator-framework/operator-sdk/releases/download/$(OPERATOR_SDK_VERSION)/operator-sdk_$${OS}_$${ARCH} ;`](https://github.com/kube-green/kube-green/blob/1045c7062173af5b204863ccd533567aa0492584/Makefile#L332)
- Verifier: No checksum or verification of the downloaded binary is performed.
- Fix (Reviewer): Add SHA256 checksum for operator-sdk and verify after download. Example: echo "<SHA256>  $(OPERATOR_SDK)" | sha256sum -c -
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `264fd2a319063daedb9c0a3a2708eef9` in conversation `751c3d58e99c3f547c59b92e67a1afa1`; calls: context_search 551 ms (9 handbook); context_search 60 ms (3 memories); artifact_put 0 ms; prompt artifact `488fc53dbc8b3a77`
- Explain: `py -m pindesk explain meko-s1 kube-green:verify:Makefile:332`

### kube-green/kube-green `Makefile:348`: NONE

- Line: [`curl -sSLo $(OPM) https://github.com/operator-framework/operator-registry/releases/download/v1.55.0/$${OS}-$${ARCH}-opm ;\`](https://github.com/kube-green/kube-green/blob/1045c7062173af5b204863ccd533567aa0492584/Makefile#L348)
- Verifier: No checksum or verification of downloaded binary. Evidence `Makefile:348`.
- Fix (Reviewer): Pin OPM version and add SHA256 check. Example: curl -sSLo $(OPM) https://github.com/operator-framework/operator-registry/releases/download/v1.55.0/$${OS}-$${ARCH}-opm ; echo "<SHA256>  $(OPM)" | sha256sum -c -
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `40037a39e065d8bd91a886ee36a98f71` in conversation `751c3d58e99c3f547c59b92e67a1afa1`; calls: context_search 631 ms (9 handbook); context_search 39 ms (3 memories); artifact_put 1 ms; prompt artifact `6bd3b3d68cfee329`
- Explain: `py -m pindesk explain meko-s1 kube-green:verify:Makefile:348`

### prometheus/mysqld_exporter `Makefile.common:402`: NONE

- Line: [`curl -s -L $(PROMU_URL) | tar -xvzf - -C $(PROMU_TMP)`](https://github.com/prometheus/mysqld_exporter/blob/998c104e21b5c3bf537f6306d955a5cdd3c292d2/Makefile.common#L402)
- Verifier: No hash or signature check; binary is downloaded without verification. Evidence `Makefile.common:402`.
- Fix (Reviewer): Download the binary to a file first, check its hash, then unpack it:

  ```sh
  curl -fsSL -o /tmp/tool.tar.gz "$(PROMU_URL)"\necho "$(TOOL_SHA256)  /tmp/tool.tar.gz" | sha256sum -c -\ntar -xzf /tmp/tool.tar.gz -C "$(PROMU_TMP)"
  ```

- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `59e155a6e771002898dc2459aeb0411e` in conversation `0063b3ffc9e44581b99284711a47aa85`; calls: context_search 568 ms (11 handbook); context_search 22 ms (3 memories); artifact_put 2 ms; prompt artifact `eea4c9051b905d3c`
- Explain: `py -m pindesk explain meko-s1 mysqld_exporter:verify:Makefile.common:402`

### prometheus/mysqld_exporter `Makefile.common:415`: SAME_ORIGIN

- Line: [`curl -sfL https://raw.githubusercontent.com/golangci/golangci-lint/$(GOLANGCI_LINT_VERSION)/install.sh \`](https://github.com/prometheus/mysqld_exporter/blob/998c104e21b5c3bf537f6306d955a5cdd3c292d2/Makefile.common#L415)
- Verifier: The hash is fetched from the same origin, making it a SAME_ORIGIN check. Evidence `Makefile.common:415`.
- Fix (Reviewer): Replace the downloaded checksums with literal hashes per architecture in the repository and check with sha256sum -c.
- Maintainer: disagrees, label NONE
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `1c8c147dc8374ad6e4a78be5decb4327` in conversation `0063b3ffc9e44581b99284711a47aa85`; calls: context_search 710 ms (9 handbook); context_search 47 ms (3 memories); artifact_put 0 ms; prompt artifact `e59ffa002fc7865e`
- Explain: `py -m pindesk explain meko-s1 mysqld_exporter:verify:Makefile.common:415`

### neutron-org/neutron `Dockerfile.builder:33`: SAME_ORIGIN

- Line: [`wget https://github.com/CosmWasm/wasmvm/releases/download/$WASMVM_VERSION/libwasmvm_muslc.$(uname -m).a \`](https://github.com/neutron-org/neutron/blob/9195772be6266b309739e09bfd28780c411b5e96/Dockerfile.builder#L33)
- Verifier: Checksum is fetched from same origin, not verified against pinned key. Evidence `Dockerfile.builder:33`.
- Fix (Reviewer): Replace the downloaded `checksums.txt` with literal hashes per architecture in the repository, for example an `ARG LIB_SHA256_x86_64=<64 hex>` and `ARG LIB_SHA256_aarch64=<64 hex>`, and check with `sha256sum -c`. Update the literals in the same change that bumps the version.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > Detached signatures with a pinned key; 2 team lessons
- Trace: turn `15ac58f29b5c73b7396f5a2745c8a5dd` in conversation `c5dc116c117a523561ede106c7cc2b63`; calls: context_search 859 ms (3 handbook); context_search 50 ms (2 memories); artifact_put 1 ms; prompt artifact `1fbae083aa270965`
- Explain: `py -m pindesk explain meko-s1 neutron:verify:Dockerfile.builder:33`

### neutron-org/neutron `contrib/statesync.bash:40`: NONE

- Line: [`wget -O ~/.neutrond/config/genesis.json https://raw.githubusercontent.com/neutron-org/mainnet-assets/main/neutron-1-genesis.json`](https://github.com/neutron-org/neutron/blob/9195772be6266b309739e09bfd28780c411b5e96/contrib/statesync.bash#L40)
- Verifier: No checksum or verification is performed on the downloaded binary.
- Fix (Reviewer): Add a checksum verification step for the downloaded binary. For example, use `wget` to download the binary and a corresponding checksum file, then verify using `sha256sum -c` with the provided checksum.
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes; 2 team lessons
- Trace: turn `a2c76135fcf05386a1b3c6e2ba786f70` in conversation `c5dc116c117a523561ede106c7cc2b63`; calls: context_search 596 ms (10 handbook); context_search 37 ms (2 memories); artifact_put 1 ms; prompt artifact `6197df79625b9b7b`
- Explain: `py -m pindesk explain meko-s1 neutron:verify:contrib/statesync.bash:40`

### prometheus/node_exporter `Makefile:149`: NONE

- Line: [`curl -fsS -L $(PROMTOOL_URL) | tar -xvzf - -C $(FIRST_GOPATH)/bin --strip 1 "prometheus-$(PROMTOOL_VERSION).$(GO_BUILD_PLATFORM)/promtool"`](https://github.com/prometheus/node_exporter/blob/0b4b4ee317fed34119e466527d079127c030b82c/Makefile#L149)
- Verifier: No hash check; binary downloaded without expected hash verification. Evidence `Makefile:149`.
- Fix (Reviewer): Download the binary first, check its hash, then unpack it:

  ```sh
  curl -fsSL -o /tmp/promtool.tar.gz "$(PROMTOOL_URL)" && echo "$(PROMTOOL_SHA256)  /tmp/promtool.tar.gz" | sha256sum -c - && tar -xzf /tmp/promtool.tar.gz -C "$(FIRST_GOPATH)/bin" --strip 1
  ```

- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `880c105cbb99b68f400fb3964a3849bc` in conversation `d6b689235fe53e17368d74554e295a07`; calls: context_search 560 ms (11 handbook); context_search 60 ms (3 memories); artifact_put 0 ms; prompt artifact `77efd1f4b16c7720`
- Explain: `py -m pindesk explain meko-s1 node_exporter:verify:Makefile:149`

### prometheus/node_exporter `Makefile.common:402`: NONE

- Line: [`curl -s -L $(PROMU_URL) | tar -xvzf - -C $(PROMU_TMP)`](https://github.com/prometheus/node_exporter/blob/0b4b4ee317fed34119e466527d079127c030b82c/Makefile.common#L402)
- Verifier: No hash or signature check; binary is downloaded and extracted without verification. Evidence `Makefile.common:402`.
- Fix (Reviewer): Download the binary first, check its hash, then unpack it:

  ```sh
  curl -fsSL -o /tmp/promu.tar.gz "$(PROMU_URL)" && echo "$(PROMU_SHA256)  /tmp/promu.tar.gz" | sha256sum -c - && tar -xzf /tmp/promu.tar.gz -C "$(PROMU_TMP)"
  ```

- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `529ccc0653b20b699bcad14b3d6ff4c5` in conversation `d6b689235fe53e17368d74554e295a07`; calls: context_search 556 ms (11 handbook); context_search 42 ms (3 memories); artifact_put 1 ms; prompt artifact `355cfc8d35f9220c`
- Explain: `py -m pindesk explain meko-s1 node_exporter:verify:Makefile.common:402`

### prometheus/node_exporter `Makefile.common:415`: NONE

- Line: [`curl -sfL https://raw.githubusercontent.com/golangci/golangci-lint/$(GOLANGCI_LINT_VERSION)/install.sh \`](https://github.com/prometheus/node_exporter/blob/0b4b4ee317fed34119e466527d079127c030b82c/Makefile.common#L415)
- Verifier: The line downloads an installer script but does not check the downloaded bytes.
- Fix (Reviewer): Pin the installer script by commit and hash, or install the binary directly with a pinned hash:

  ```sh
  curl -fsSL -o /tmp/install.sh "https://raw.githubusercontent.com/golangci/golangci-lint/$(GOLANGCI_LINT_VERSION)/install.sh" && echo "$(INSTALL_SHA256)  /tmp/install.sh" | sha256sum -c - && sh /tmp/install.sh
  ```

- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `c35b03bd65342bf2d04be94271dc9e8e` in conversation `d6b689235fe53e17368d74554e295a07`; calls: context_search 539 ms (9 handbook); context_search 90 ms (3 memories); artifact_put 0 ms; prompt artifact `eddb619698b39ac0`
- Explain: `py -m pindesk explain meko-s1 node_exporter:verify:Makefile.common:415`

### 1Password/onepassword-operator `.devcontainer/post-install.sh:4`: NONE

- Line: [`curl -Lo ./kind https://kind.sigs.k8s.io/dl/latest/kind-linux-amd64`](https://github.com/1Password/onepassword-operator/blob/cba4e96182a73733d795f1e163d85996eca1caac/.devcontainer/post-install.sh#L4)
- Verifier: No hash or signature check is performed on the downloaded binary.
- Fix (Reviewer): Add SHA256 hash check for kind binary. Use the official hash from the release page and update the .devcontainer/post-install.sh script to include a checksum verification step.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `8cd43d9e7de61fffecbd575ac9d46d89` in conversation `54fd4706ab07ec35e24fc12f5687bc93`; calls: context_search 611 ms (11 handbook); context_search 29 ms (3 memories); artifact_put 1 ms; prompt artifact `644714bde5a88d82`
- Explain: `py -m pindesk explain meko-s1 onepassword-operator:verify:.devcontainer/post-install.sh:4`

### 1Password/onepassword-operator `.devcontainer/post-install.sh:8`: NONE

- Line: [`curl -L -o kubebuilder https://go.kubebuilder.io/dl/latest/linux/amd64`](https://github.com/1Password/onepassword-operator/blob/cba4e96182a73733d795f1e163d85996eca1caac/.devcontainer/post-install.sh#L8)
- Verifier: No hash or signature check is performed on the downloaded kubebuilder binary. Evidence `.devcontainer/post-install.sh:8`.
- Fix (Reviewer): Pin kubebuilder version and add SHA256 hash check. Use the official hash from the release page and update the .devcontainer/post-install.sh script to include a checksum verification step.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `68b59ded304e2b73df51002d486da8ee` in conversation `54fd4706ab07ec35e24fc12f5687bc93`; calls: context_search 565 ms (11 handbook); context_search 33 ms (3 memories); artifact_put 1 ms; prompt artifact `647a1248e5306bf4`
- Explain: `py -m pindesk explain meko-s1 onepassword-operator:verify:.devcontainer/post-install.sh:8`

### 1Password/onepassword-operator `.devcontainer/post-install.sh:13`: NONE

- Line: [`curl -LO "https://dl.k8s.io/release/$KUBECTL_VERSION/bin/linux/amd64/kubectl"`](https://github.com/1Password/onepassword-operator/blob/cba4e96182a73733d795f1e163d85996eca1caac/.devcontainer/post-install.sh#L13)
- Verifier: No hash or signature check is performed on the downloaded kubectl binary. Evidence `.devcontainer/post-install.sh:13`.
- Fix (Reviewer): Pin kubectl version and add SHA256 hash check. Use the official hash from the release page and update the .devcontainer/post-install.sh script to include a checksum verification step.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `ea92ad1fdfeb97b8e0b964c4b6de8f9d` in conversation `54fd4706ab07ec35e24fc12f5687bc93`; calls: context_search 584 ms (10 handbook); context_search 52 ms (3 memories); artifact_put 0 ms; prompt artifact `b1fa8879ab00bc54`
- Explain: `py -m pindesk explain meko-s1 onepassword-operator:verify:.devcontainer/post-install.sh:13`

### 1Password/onepassword-operator `Makefile:315`: NONE

- Line: [`curl -sSLo $(OPERATOR_SDK) https://github.com/operator-framework/operator-sdk/releases/download/$(OPERATOR_SDK_VERSION)/operator-sdk_$${OS}_$${ARCH} ;`](https://github.com/1Password/onepassword-operator/blob/cba4e96182a73733d795f1e163d85996eca1caac/Makefile#L315)
- Verifier: No hash or signature check, just downloads binary from URL. Evidence `Makefile:315`.
- Fix (Reviewer): Add SHA256 hash check for operator-sdk binary. Use the official hash from the release page and update the Makefile to include a checksum verification step.
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `ec5ff9847b4ce199a8d024a6f7f41338` in conversation `54fd4706ab07ec35e24fc12f5687bc93`; calls: context_search 631 ms (9 handbook); context_search 59 ms (3 memories); artifact_put 1 ms; prompt artifact `d2000d2faae013d4`
- Explain: `py -m pindesk explain meko-s1 onepassword-operator:verify:Makefile:315`

### 1Password/onepassword-operator `Makefile:347`: NONE

- Line: [`curl -sSLo $(OPM) https://github.com/operator-framework/operator-registry/releases/download/v1.55.0/$${OS}-$${ARCH}-opm ;\`](https://github.com/1Password/onepassword-operator/blob/cba4e96182a73733d795f1e163d85996eca1caac/Makefile#L347)
- Verifier: No hash or signature check, just downloads binary from URL. Evidence `Makefile:347`.
- Fix (Reviewer): Pin OPM version and add SHA256 hash check. Use the official hash from the release page and update the Makefile to include a checksum verification step.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `9e9697e97748dfc4359d5e75b91ad9d3` in conversation `54fd4706ab07ec35e24fc12f5687bc93`; calls: context_search 626 ms (9 handbook); context_search 59 ms (3 memories); artifact_put 1 ms; prompt artifact `f3ff738b285505ae`
- Explain: `py -m pindesk explain meko-s1 onepassword-operator:verify:Makefile:347`

### osmosis-labs/osmosis `Dockerfile:34`: SAME_ORIGIN

- Line: [`wget https://github.com/CosmWasm/wasmvm/releases/download/$WASMVM_VERSION/libwasmvm_muslc.$ARCH.a \`](https://github.com/osmosis-labs/osmosis/blob/56a701a596bc81d14a34bf387e57fe057eb9995a/Dockerfile#L34)
- Verifier: Checksum is fetched from same origin, but not pinned to repo. Evidence `Dockerfile:34`.
- Fix (Reviewer): Replace the downloaded `checksums.txt` with literal hashes per architecture in the repository, for example an `ARG LIB_SHA256_x86_64=<64 hex>` and `ARG LIB_SHA256_aarch64=<64 hex>`, and check with `sha256sum -c`. Update the literals in the same change that bumps the version.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > Detached signatures with a pinned key; 1 team lessons
- Trace: turn `ea7c29e04b00736c1b824d61b30f2377` in conversation `f97a8f9a750b5c2e2a15f5f2b65c93a2`; calls: context_search 706 ms (3 handbook); context_search 121 ms (1 memories); artifact_put 1 ms; prompt artifact `5caadf13bb9c398b`
- Explain: `py -m pindesk explain meko-s1 osmosis:verify:Dockerfile:34`

### osmosis-labs/osmosis `Dockerfile.cosmovisor:35`: SAME_ORIGIN

- Line: [`wget https://github.com/CosmWasm/wasmvm/releases/download/$WASMVM_VERSION/libwasmvm_muslc.$ARCH.a \`](https://github.com/osmosis-labs/osmosis/blob/56a701a596bc81d14a34bf387e57fe057eb9995a/Dockerfile.cosmovisor#L35)
- Verifier: The checksum is fetched from the same origin, making it a SAME_ORIGIN check. Evidence `Dockerfile.cosmovisor:35`.
- Fix (Reviewer): Replace the downloaded `checksums.txt` with literal hashes per architecture in the repository, for example an `ARG LIB_SHA256_x86_64=<64 hex>` and `ARG LIB_SHA256_aarch64=<64 hex>`, and check with `sha256sum -c`. Update the literals in the same change that bumps the version.
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Detached signatures with a pinned key; 1 team lessons
- Trace: turn `e69ac4d200e87363974bb631732a491d` in conversation `f97a8f9a750b5c2e2a15f5f2b65c93a2`; calls: context_search 685 ms (4 handbook); context_search 92 ms (1 memories); artifact_put 0 ms; prompt artifact `aa32e87c0a01e4a7`
- Explain: `py -m pindesk explain meko-s1 osmosis:verify:Dockerfile.cosmovisor:35`

### osmosis-labs/osmosis `scripts/archivenode.bash:24`: NONE

- Line: [`export OSMOSISD_P2P_SEEDS=$(curl -s https://raw.githubusercontent.com/cosmos/chain-registry/master/osmosis/chain.json | jq -r '[foreach .peers.seeds[]`](https://github.com/osmosis-labs/osmosis/blob/56a701a596bc81d14a34bf387e57fe057eb9995a/scripts/archivenode.bash#L24)
- Verifier: No checksum or signature verification performed on the downloaded binary.
- Fix (Reviewer): Fetch from a tag or commit instead of `master`/`main`, and compare with a hash kept in the repository. For chain genesis files, publish the expected hash next to the script and check it before moving the file into place.
- Maintainer: disagrees, label 
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Detached signatures with a pinned key; 1 team lessons
- Trace: turn `70bb829f6d93ba695a1dcb221b1b04b2` in conversation `f97a8f9a750b5c2e2a15f5f2b65c93a2`; calls: context_search 675 ms (5 handbook); context_search 94 ms (1 memories); artifact_put 1 ms; prompt artifact `ec456011bd6f0885`
- Explain: `py -m pindesk explain meko-s1 osmosis:verify:scripts/archivenode.bash:24`

### osmosis-labs/osmosis `scripts/archivenode.bash:34`: NONE

- Line: [`wget -O ~/.osmosisd/config/genesis.json https://github.com/osmosis-labs/networks/raw/main/osmosis-1/genesis.json`](https://github.com/osmosis-labs/osmosis/blob/56a701a596bc81d14a34bf387e57fe057eb9995a/scripts/archivenode.bash#L34)
- Verifier: No checksum or verification of the downloaded genesis.json file. Evidence `scripts/archivenode.bash:34`.
- Fix (Reviewer): Fetch from a tag or commit instead of `master`/`main`, and compare with a hash kept in the repository. For chain genesis files, publish the expected hash next to the script and check it before moving the file into place.
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 1 team lessons
- Trace: turn `75bcd93a60bcf2c9acab5372897f048f` in conversation `f97a8f9a750b5c2e2a15f5f2b65c93a2`; calls: context_search 827 ms (10 handbook); context_search 101 ms (1 memories); artifact_put 1 ms; prompt artifact `b06ecf4cfe55f228`
- Explain: `py -m pindesk explain meko-s1 osmosis:verify:scripts/archivenode.bash:34`

### prometheus/prometheus `Makefile:145`: NONE

- Line: [`curl -s -o $(PROTOC_TMP) -L $(PROTOC_URL)`](https://github.com/prometheus/prometheus/blob/f7088f164c024ac947f507fdd0e8a76dc49681da/Makefile#L145)
- Verifier: No checksum or verification of downloaded binary. Evidence `Makefile:145`.
- Fix (Reviewer): curl -fsSL -o /tmp/protoc.tar.gz "$(PROTOC_URL)" && echo "$(PROTOC_SHA256)  /tmp/protoc.tar.gz" | sha256sum -c - && tar -xzf /tmp/protoc.tar.gz -C "$(PROTOC_TMP)"
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 2 team lessons
- Trace: turn `28543ce5f80eeb547d6150ce636db502` in conversation `55b5304eff45804eb9c5e8cec8fef8bd`; calls: context_search 556 ms (11 handbook); context_search 17 ms (2 memories); artifact_put 1 ms; prompt artifact `6f9e666c89b2bced`
- Explain: `py -m pindesk explain meko-s1 prometheus:verify:Makefile:145`

### prometheus/prometheus `Makefile.common:402`: NONE

- Line: [`curl -s -L $(PROMU_URL) | tar -xvzf - -C $(PROMU_TMP)`](https://github.com/prometheus/prometheus/blob/f7088f164c024ac947f507fdd0e8a76dc49681da/Makefile.common#L402)
- Verifier: No checksum or verification of downloaded bytes. Evidence `Makefile.common:402`.
- Fix (Reviewer): curl -fsSL -o /tmp/promu.tar.gz "$(PROMU_URL)" && echo "$(PROMU_SHA256)  /tmp/promu.tar.gz" | sha256sum -c - && tar -xzf /tmp/promity.tar.gz -C "$(PROMU_TMP)"
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 2 team lessons
- Trace: turn `41e198891032e56376418f20abed56f6` in conversation `55b5304eff45804eb9c5e8cec8fef8bd`; calls: context_search 1083 ms (11 handbook); context_search 48 ms (2 memories); artifact_put 1 ms; prompt artifact `fb5fa29710c39f95`
- Explain: `py -m pindesk explain meko-s1 prometheus:verify:Makefile.common:402`

### prometheus/prometheus `Makefile.common:415`: NONE

- Line: [`curl -sfL https://raw.githubusercontent.com/golangci/golangci-lint/$(GOLANGCI_LINT_VERSION)/install.sh \`](https://github.com/prometheus/prometheus/blob/f7088f164c024ac947f507fdd0e8a76dc49681da/Makefile.common#L415)
- Verifier: No hash or signature check, just downloads install.sh without verification. Evidence `Makefile.common:415`.
- Fix (Reviewer): curl -fsSL https://raw.githubusercontent.com/golangci/golangci-lint/$(GOLANGCI_LINT_VERSION)/install.sh | sh
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 2 team lessons
- Trace: turn `364700812c60ac1cb48e9e49a89f8c12` in conversation `55b5304eff45804eb9c5e8cec8fef8bd`; calls: context_search 551 ms (9 handbook); context_search 29 ms (2 memories); artifact_put 1 ms; prompt artifact `5d932346d774c299`
- Explain: `py -m pindesk explain meko-s1 prometheus:verify:Makefile.common:415`

### prometheus/prometheus `scripts/check-go-mod-version.sh:11`: NONE

- Line: [`curl -s -f "${version_url}" \`](https://github.com/prometheus/prometheus/blob/f7088f164c024ac947f507fdd0e8a76dc49681da/scripts/check-go-mod-version.sh#L11)
- Verifier: No checksum or verification of downloaded bytes. Evidence `scripts/check-go-mod-version.sh:11`.
- Fix (Reviewer): curl -fsSL -o /tmp/version.txt "${version_url}" && echo "$(VERSION_SHA256)  /tmp/version.txt" | sha256sum -c -
- Maintainer: disagrees, label 
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Detached signatures with a pinned key; 2 team lessons
- Trace: turn `b633fb8f83151a74dba8ca3c7beca9d4` in conversation `55b5304eff45804eb9c5e8cec8fef8bd`; calls: context_search 545 ms (12 handbook); context_search 25 ms (2 memories); artifact_put 0 ms; prompt artifact `dfb03db4282a4999`
- Explain: `py -m pindesk explain meko-s1 prometheus:verify:scripts/check-go-mod-version.sh:11`

### prometheus/prometheus `scripts/ui_release.sh:61`: NONE

- Line: [`json=$(curl -sSL "${DOWNLOAD_JSON_URL}" || true)`](https://github.com/prometheus/prometheus/blob/f7088f164c024ac947f507fdd0e8a76dc49681da/scripts/ui_release.sh#L61)
- Verifier: No checksum or signature check on downloaded bytes. Evidence `scripts/ui_release.sh:61`.
- Fix (Reviewer): json=$(curl -fsSL "${DOWNLOAD_JSON_URL}") && echo "$(DOWNLOAD_JSON_SHA256)  " && curl -fsSL "${DOWNLOAD_JSON_URL}" | sha256sum -c -
- Maintainer: disagrees, label 
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 2 team lessons
- Trace: turn `ebecafe0d072a6692df16955eac89760` in conversation `55b5304eff45804eb9c5e8cec8fef8bd`; calls: context_search 543 ms (13 handbook); context_search 35 ms (2 memories); artifact_put 0 ms; prompt artifact `2d6293f24cd60d6f`
- Explain: `py -m pindesk explain meko-s1 prometheus:verify:scripts/ui_release.sh:61`

### public-awesome/stargaze `scripts/get-buf.sh:7`: NONE

- Line: [`curl -sSL "$URL" -o "${BIN}/buf"`](https://github.com/public-awesome/stargaze/blob/2825fe0639083adfdcee468dcb34ecf3289ece93/scripts/get-buf.sh#L7)
- Verifier: No hash or signature check performed on the downloaded binary. Evidence `scripts/get-buf.sh:7`.
- Fix (Reviewer): Add SHA256 hash check for the buf binary. Example: curl -sSL "https://github.com/bufbuild/buf/releases/download/v${BUF_VERSION}/buf-${UNAME_S}-${UNAME_M}" -o "${BIN}/buf" ; echo "<SHA256_HASH>  ${BIN}/buf" | sha256sum -c -;
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Detached signatures with a pinned key; 3 team lessons
- Trace: turn `c641cf435f6e4e2d003d868cffd85331` in conversation `94eb80b735b6c3a18168a615ef31fab5`; calls: context_search 670 ms (11 handbook); context_search 61 ms (3 memories); artifact_put 1 ms; prompt artifact `9eaf0f35dee4d5b5`
- Explain: `py -m pindesk explain meko-s1 stargaze:verify:scripts/get-buf.sh:7`

### public-awesome/stargaze `scripts/proto-installer.sh:69`: NONE

- Line: [`curl -o "${PROTOC_ZIP}" -sSL "https://github.com/protocolbuffers/protobuf/releases/download/v${PROTOC_VERSION}/${PROTOC_ZIP}"`](https://github.com/public-awesome/stargaze/blob/2825fe0639083adfdcee468dcb34ecf3289ece93/scripts/proto-installer.sh#L69)
- Verifier: No hash or signature check is performed on the downloaded binary.
- Fix (Reviewer): Add SHA256 hash check for the protoc binary. Example: curl -o "${PROTOC_ZIP}" -sSL "https://github.com/protocolbuffers/protobuf/releases/download/v${PROTOC_VERSION}/${PROTOC_ZIP}" ; echo "<SHA256_HASH>  ${PROTOC_ZIP}" | sha256sum -c -;
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Detached signatures with a pinned key; 3 team lessons
- Trace: turn `305b00432bbb803482d06711fad88610` in conversation `94eb80b735b6c3a18168a615ef31fab5`; calls: context_search 578 ms (8 handbook); context_search 46 ms (3 memories); artifact_put 0 ms; prompt artifact `29aea1cf7e88f71b`
- Explain: `py -m pindesk explain meko-s1 stargaze:verify:scripts/proto-installer.sh:69`

### public-awesome/stargaze `scripts/proto-installer.sh:81`: NONE

- Line: [`curl -sSL "https://github.com/bufbuild/buf/releases/download/v${BUF_VERSION}/buf-${UNAME_S}-${UNAME_M}" -o "${DESTDIR}/${PREFIX}/bin/buf"`](https://github.com/public-awesome/stargaze/blob/2825fe0639083adfdcee468dcb34ecf3289ece93/scripts/proto-installer.sh#L81)
- Verifier: No hash check; binary downloaded without expected hash verification. Evidence `scripts/proto-installer.sh:81`.
- Fix (Reviewer): Add SHA256 hash check for the buf binary. Example: curl -sSL "https://github.com/bufbuild/buf/releases/download/v${BUF_VERSION}/buf-${UNAME_S}-${UNAME_M}" -o "${DESTDIR}/${PREFIX}/bin/buf" ; echo "<SHA256_HASH>  ${DESTDIR}/${PREFIX}/bin/buf" | sha256sum -c -;
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Dockerfile ADD --checksum; 3 team lessons
- Trace: turn `67ed491d8dec8ed135c3d861cc0590bc` in conversation `94eb80b735b6c3a18168a615ef31fab5`; calls: context_search 556 ms (6 handbook); context_search 79 ms (3 memories); artifact_put 0 ms; prompt artifact `33aab34509fe3161`
- Explain: `py -m pindesk explain meko-s1 stargaze:verify:scripts/proto-installer.sh:81`

### public-awesome/stargaze `scripts/proto-installer.sh:102`: NONE

- Line: [`curl -o "${DESTDIR}/${PREFIX}/bin/protoc-gen-grpc-gateway" -sSL "https://github.com/grpc-ecosystem/grpc-gateway/releases/download/v${PROTOC_GRPC_GATEW`](https://github.com/public-awesome/stargaze/blob/2825fe0639083adfdcee468dcb34ecf3289ece93/scripts/proto-installer.sh#L102)
- Verifier: No hash or signature check is performed on the downloaded binary.
- Fix (Reviewer): Add SHA256 hash check for the grpc-gateway binary. Example: curl -o "${DESTDIR}/${PREFIX}/bin/protoc-gen-grpc-gateway" -sSL "https://github.com/grpc-ecosystem/grpc-gateway/releases/download/v${PROTOC_GRPC_GATEWAY_VERSION}" ; echo "<SHA256_HASH>  ${DESTDIR}/${PREFIX}/bin/protoc-gen-grpc-gateway" | sha256sum -c -;
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > Detached signatures with a pinned key; 3 team lessons
- Trace: turn `364d9ee0dd70cc63339df056bccc6798` in conversation `94eb80b735b6c3a18168a615ef31fab5`; calls: context_search 670 ms (4 handbook); context_search 64 ms (3 memories); artifact_put 0 ms; prompt artifact `129518b360f6f462`
- Explain: `py -m pindesk explain meko-s1 stargaze:verify:scripts/proto-installer.sh:102`

### public-awesome/stargaze `scripts/proto-installer.sh:151`: NONE

- Line: [`f_install_protoc`](https://github.com/public-awesome/stargaze/blob/2825fe0639083adfdcee468dcb34ecf3289ece93/scripts/proto-installer.sh#L151)
- Verifier: No hash check performed on downloaded binary. Evidence `scripts/proto-installer.sh:151`.
- Fix (Reviewer): Add SHA256 hash check for the protoc binary. Example: f_install_protoc ; echo "<SHA256_HASH>  ${PROTOC_BINARY}" | sha256sum -c -;
- Maintainer: disagrees, label 
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Detached signatures with a pinned key; 3 team lessons
- Trace: turn `48a0b71af4732c9fa13969d4f30f5ae0` in conversation `94eb80b735b6c3a18168a615ef31fab5`; calls: context_search 488 ms (10 handbook); context_search 20 ms (3 memories); artifact_put 0 ms; prompt artifact `c1c84e7179ec61d7`
- Explain: `py -m pindesk explain meko-s1 stargaze:verify:scripts/proto-installer.sh:151`

### public-awesome/stargaze `scripts/proto-installer.sh:152`: NONE

- Line: [`f_install_buf`](https://github.com/public-awesome/stargaze/blob/2825fe0639083adfdcee468dcb34ecf3289ece93/scripts/proto-installer.sh#L152)
- Verifier: The download site downloads buf binary without checking its hash or signature.
- Fix (Reviewer): Add SHA256 hash check for the buf binary. Example: f_install_buf ; echo "<SHA256_HASH>  ${BUF_BINARY}" | sha256sum -c -;
- Maintainer: disagrees, label 
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 3 team lessons
- Trace: turn `2078ad693c8e30a7448b1c563c2a1c8c` in conversation `94eb80b735b6c3a18168a615ef31fab5`; calls: context_search 559 ms (10 handbook); context_search 14 ms (3 memories); artifact_put 1 ms; prompt artifact `1c4d90d5e3ea6832`
- Explain: `py -m pindesk explain meko-s1 stargaze:verify:scripts/proto-installer.sh:152`

### public-awesome/stargaze `scripts/proto-installer.sh:154`: NONE

- Line: [`f_install_protoc_gen_grpc_gateway`](https://github.com/public-awesome/stargaze/blob/2825fe0639083adfdcee468dcb34ecf3289ece93/scripts/proto-installer.sh#L154)
- Verifier: No hash or signature check performed on the downloaded binary. Evidence `scripts/proto-installer.sh:154`.
- Fix (Reviewer): Add SHA256 hash check for the grpc-gateway binary. Example: f_install_protoc_gen_grpc_gateway ; echo "<SHA256_HASH>  ${GRPC_GATEWAY_BINARY}" | sha256sum -c -;
- Maintainer: disagrees, label 
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 2 team lessons
- Trace: turn `4255ea58c73305c0c0eeb5d727595bb4` in conversation `94eb80b735b6c3a18168a615ef31fab5`; calls: context_search 508 ms (9 handbook); context_search 24 ms (2 memories); artifact_put 0 ms; prompt artifact `8eed664205bd1191`
- Explain: `py -m pindesk explain meko-s1 stargaze:verify:scripts/proto-installer.sh:154`

### redhat-cop/vault-config-operator `Makefile:519`: NONE

- Line: [`curl -sSLo $(OPERATOR_SDK)-$(OPERATOR_SDK_VERSION) https://github.com/operator-framework/operator-sdk/releases/download/$(OPERATOR_SDK_VERSION)/operat`](https://github.com/redhat-cop/vault-config-operator/blob/3f9b8d367a78cd4d3e6d5c1bb4b46e6b56df80ed/Makefile#L519)
- Verifier: No checksum or verification of downloaded binary. Evidence `Makefile:519`.
- Fix (Reviewer): Add SHA256 hash for operator-sdk and verify after download: TOOL_SHA256_linux_amd64 ?= <hash>; curl ... ; echo "$(TOOL_SHA256_linux_amd64)  $(TOOL)" | sha256sum -c -;
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Detached signatures with a pinned key; 2 team lessons
- Trace: turn `2749f15fdfcf7e94b5296bc36e4c2670` in conversation `e06d8f326293339339d18aa57ba9c027`; calls: context_search 602 ms (8 handbook); context_search 31 ms (2 memories); artifact_put 0 ms; prompt artifact `bdd8ad90b584ee27`
- Explain: `py -m pindesk explain meko-s1 vault-config-operator:verify:Makefile:519`

### redhat-cop/vault-config-operator `Makefile:553`: NONE

- Line: [`curl -sSLo $(OPM)-$(OPM_VERSION) https://github.com/operator-framework/operator-registry/releases/download/$(OPM_VERSION)/$${OS}-$${ARCH}-opm ;\`](https://github.com/redhat-cop/vault-config-operator/blob/3f9b8d367a78cd4d3e6d5c1bb4b46e6b56df80ed/Makefile#L553)
- Verifier: No checksum or verification of downloaded binary. Evidence `Makefile:553`.
- Fix (Reviewer): Add SHA256 hash for opm and verify after download: TOOL_SHA256_linux_amd64 ?= <hash>; curl ... ; echo "$(TOOL_SHA256_linux_amd64)  $(TOOL)" | sha256sum -c -;
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > grep of a literal hash; 2 team lessons
- Trace: turn `041552f5179ff74f018aee4a2cc4423c` in conversation `e06d8f326293339339d18aa57ba9c027`; calls: context_search 625 ms (10 handbook); context_search 33 ms (2 memories); artifact_put 1 ms; prompt artifact `fff0f0d92194659c`
- Explain: `py -m pindesk explain meko-s1 vault-config-operator:verify:Makefile:553`

### redhat-cop/vault-config-operator `Makefile:719`: NONE

- Line: [`curl --create-dirs -sSLo $(KUBECTL)-$(KUBECTL_VERSION) https://dl.k8s.io/release/$(KUBECTL_VERSION)/bin/$${OS}/$${ARCH}/kubectl ;\`](https://github.com/redhat-cop/vault-config-operator/blob/3f9b8d367a78cd4d3e6d5c1bb4b46e6b56df80ed/Makefile#L719)
- Verifier: No checksum or verification of downloaded binary. Evidence `Makefile:719`.
- Fix (Reviewer): Add SHA256 hash for kubectl and verify after download: TOOL_SHA256_linux_amd64 ?= <hash>; curl ... ; echo "$(TOOL_SHA256_linux_amd64)  $(TOOL)" | sha256sum -c -;
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes, 02-pinned-idioms > Detached signatures with a pinned key; 2 team lessons
- Trace: turn `4156b9a6444478272a541593c86aece1` in conversation `e06d8f326293339339d18aa57ba9c027`; calls: context_search 920 ms (8 handbook); context_search 37 ms (2 memories); artifact_put 0 ms; prompt artifact `f0c9c38bde5cdfc1`
- Explain: `py -m pindesk explain meko-s1 vault-config-operator:verify:Makefile:719`

### redhat-cop/vault-config-operator `Makefile:732`: NONE

- Line: [`curl --create-dirs -sSLo $(VAULT)-$(VAULT_VERSION).zip https://releases.hashicorp.com/vault/$(VAULT_VERSION)/vault_$(VAULT_VERSION)_$${OS}_$${ARCH}.zi`](https://github.com/redhat-cop/vault-config-operator/blob/3f9b8d367a78cd4d3e6d5c1bb4b46e6b56df80ed/Makefile#L732)
- Verifier: No hash or signature check is performed on the downloaded binary.
- Fix (Reviewer): Add SHA256 hash for vault zip and verify after download: TOOL_SHA256_zip ?= <hash>; curl ... ; echo "$(TOOL_SHA256_zip)  $(TOOL)" | sha256sum -c -;
- Maintainer: agrees
- Context from Meko: 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 01-policy > The three classes; 2 team lessons
- Trace: turn `5c0934e331ce90f9c109b530b2e13fff` in conversation `e06d8f326293339339d18aa57ba9c027`; calls: context_search 623 ms (7 handbook); context_search 33 ms (2 memories); artifact_put 0 ms; prompt artifact `0c5ce133cf1a281c`
- Explain: `py -m pindesk explain meko-s1 vault-config-operator:verify:Makefile:732`

### redhat-cop/vault-config-operator `Makefile:747`: NONE

- Line: [`curl --create-dirs -sSLo $(HELM).tar.gz https://get.helm.sh/helm-$(HELM_VERSION)-$${OS}-$${ARCH}.tar.gz ;\`](https://github.com/redhat-cop/vault-config-operator/blob/3f9b8d367a78cd4d3e6d5c1bb4b46e6b56df80ed/Makefile#L747)
- Verifier: No checksum or verification of downloaded binary. Evidence `Makefile:747`.
- Fix (Reviewer): Add SHA256 hash for helm tar.gz and verify after download: TOOL_SHA256_tar_gz ?= <hash>; curl ... ; echo "$(TOOL_SHA256_tar_gz)  $(TOOL)" | sha256sum -c -;
- Maintainer: agrees
- Context from Meko: 01-policy > The three classes, 03-weak-checks > SAME_ORIGIN: the expected hash is downloaded too, 02-pinned-idioms > grep of a literal hash; 2 team lessons
- Trace: turn `8ab1ab3003e3f471d4fa2bdae46a5a16` in conversation `e06d8f326293339339d18aa57ba9c027`; calls: context_search 660 ms (10 handbook); context_search 45 ms (2 memories); artifact_put 1 ms; prompt artifact `9ca4f200e3579244`
- Explain: `py -m pindesk explain meko-s1 vault-config-operator:verify:Makefile:747`

## What the team learned

Lessons the Curator wrote from the maintainer's corrections, and the later decisions whose Meko search returned them (as a shared memory, or after promotion as a collective-memory passage). A lesson is promoted when a second repository teaches it again or confirms it.

| After | Action | Lesson | Returned to later decisions |
|---|---|---|---|
| hcp-terraform-operator | added | a command to download a binary from a URL without checksum, in Makefile: a download site, class NONE. the line downloads a binary without a checksum, class NONE | 78 |
| osmosis | added | a line fetching a JSON file with peer seeds from a GitHub URL: not a download site. it retrieves peer seed data from a chain registry, not a binary download. Ex | 86 |
| prometheus | added | a script curling a JSON download config from a URL: not a download site. the line retrieves download metadata, not a binary download. Example: `json=$(curl -sSL | 55 |
| prometheus | added | a script curling a JSON version list from a URL: not a download site. the line fetches version metadata, not a binary download. Example: `curl -s -f "${version_ | 59 |
| gonka | added | a curl command downloading a binary from a URL with expected SHA256 hash: a download site, class PINNED. the line downloads a binary with an expected hash for v | 35 |
| mysqld_exporter | added | a curl command downloading an install script from a GitHub URL: a download site, class NONE. the line downloads an install script without verifying its integrit | 26 |
| gaia | added | a wget command downloading a genesis file from a GitHub raw URL: a download site, class NONE. the file comes from a branch without checksum, making it unsafe. E | 11 |
| kube-green | promoted | a command to download a binary from a URL without checksum, in Makefile: a download site, class NONE. the line downloads a binary without a checksum, class NONE | 0 |
| argocd-operator | added | curl downloading operator-sdk binary from GitHub release URL with no checksum: a download site, class NONE. the line downloads a binary from a GitHub release wi | 31 |
| alertmanager | promoted | a curl command downloading an install script from a GitHub URL: a download site, class NONE. the line downloads an install script without verifying its integrit | 1 |
| golang | added | wget downloading a signature file from a URL: not a download site. the line fetches a signature, not a binary download, for verification purposes. Example: `wge | 6 |
| stargaze | added | a script calling a function that fetches a binary from a URL: not a download site. the line calls a function, not directly downloads a binary from a download si | 0 |
| stargaze | added | a script calling a function that fetches a binary from a URL: not a download site. the line calls a function, not directly downloads a binary from a download si | 0 |
| stargaze | added | a script calling a function that fetches a binary from a URL: not a download site. the line calls a function, not directly downloads a binary from a download si | 0 |

## Context Gaps (from Meko)

Meko grades every search and lists the ones it answered poorly (`/datapacks/:id/questions`, the Context Gaps page of its web UI). This run made 313 searches; 133 questions are open: 129 weak (low best score) and 4 empty (nothing found). None were taught or dismissed: the pipeline does not answer gaps itself, a maintainer would teach them in Meko's UI.

By agent, over the 100 questions Meko lists first:

| Agent | Weak | Empty |
|---|---|---|
| verifier | 47 | 0 |
| scout | 28 | 0 |
| reviewer | 14 | 0 |
| curator | 14 | 0 |

The 5 asked most often:

| Agent | Asks | Best score | Search |
|---|---|---|---|
| verifier | 5 | 0.47 | Makefile.common: curl -s -L $(PROMU_URL) / tar -xvzf - -C $(PROMU_TMP) |
| verifier | 3 | 0.33 | Makefile.common: curl -sfL https://raw.githubusercontent.com/golangci/golangci-lint/$(GOLANGCI_LINT_VERSION)/i |
| verifier | 2 | 0.33 | .devcontainer/post-install.sh: curl -LO "https://dl.k8s.io/release/$KUBECTL_VERSION/bin/linux/amd64/kubectl" |
| scout | 2 | 0.35 | .devcontainer/post-install.sh: curl -Lo ./kind https://kind.sigs.k8s.io/dl/latest/kind-linux-amd64 / curl -L - |
| scout | 2 | 0.40 | test_image.sh: if  /usr/bin/curl -s -m 5 -f "http://localhost:${port}/metrics" > /dev/null; then / wait_start |

## Agreement with the maintainer

119 of 131 candidate lines decided as the maintainer's labels say (90.8%). Labels: `corpus/labels.csv`.
