# Weak checks: SAME_ORIGIN and NONE patterns

## SAME_ORIGIN: the expected hash is downloaded too

    wget https://github.com/org/lib/releases/download/$VERSION/lib.$(uname -m).a -O /lib/lib.a && \
    wget https://github.com/org/lib/releases/download/$VERSION/checksums.txt -O /tmp/checksums.txt && \
    sha256sum /lib/lib.a | grep $(cat /tmp/checksums.txt | grep lib.$(uname -m) | cut -d ' ' -f 1)

The file and its checksum list come from the same release. If the release asset is replaced, the attacker
replaces `checksums.txt` as well, and the check still passes. Class: SAME_ORIGIN. The evidence line is the
`sha256sum ... | grep $(cat checksums...)` line. The `checksums.txt` fetch is verification material, not a
download site of its own.

Other SAME_ORIGIN forms:

- `curl -sSfL https://example.org/install.sh | sh` where the installer downloads a binary and checks it against a
  checksum file from the same server. The installer script itself is fetched unchecked, so the site that fetches
  the script is NONE; the binary the script fetches is outside the repository's build files.
- `sha256sum -c SHA256SUMS` where `SHA256SUMS` was fetched in the same step from the same host and its signature
  is not verified against a pinned key.

## NONE: common shapes

- `curl -sSLo $(TOOL) https://github.com/org/tool/releases/download/$(TOOL_VERSION)/tool_$${OS}_$${ARCH} ; chmod +x $(TOOL)`
  (the usual "download tool locally if necessary" make target).
- `curl -s -L $(URL) | tar -xvzf - -C $(TMP)`: the archive goes straight into `tar`.
- `curl -sfL https://raw.githubusercontent.com/org/tool/$(VERSION)/install.sh | sh -s -- -b $(BIN) $(VERSION)`:
  a script from the network runs with no check.
- `curl -sL https://example.org/InstallSomething | bash` or saving an installer to `/tmp/install.sh` and running it.
- Dockerfile `ADD https://...` with no `--checksum` and no later check of the added file.
- `wget https://.../genesis.json` from a branch (`master`, `main`, `raw/master`) with no hash comparison.
- `curl -LO "https://dl.example.io/release/$VERSION/bin/linux/amd64/tool"` where `$VERSION` itself was read from a
  `stable.txt` or `latest` URL: two moving parts and no check.

## How to tell SAME_ORIGIN from PINNED quickly

Ask where the expected value comes from. A literal in the repository (in the same file, in an `ENV`/`ARG` line, in
a variable of a script the build reads) makes it PINNED. A value produced at build time from something just
downloaded makes it SAME_ORIGIN. No comparison at all makes it NONE.
