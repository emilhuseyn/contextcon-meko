# Fix templates

Write one fix per finding. Name the file and line, and say what to pin and where to check it.

## Make target that downloads a tool (NONE)

Add the expected hash next to the version, check it right after the download, and fail on mismatch:

    TOOL_VERSION ?= v1.2.3
    TOOL_SHA256_linux_amd64 ?= <64 hex from the release you reviewed>

    curl -sSLo $(TOOL) https://github.com/org/tool/releases/download/$(TOOL_VERSION)/tool_$${OS}_$${ARCH} ;\
    echo "$(TOOL_SHA256_$${OS}_$${ARCH})  $(TOOL)" | sha256sum -c - ;\
    chmod +x $(TOOL) ;\

For Go tools, prefer `go install module/cmd/tool@vX.Y.Z`, which the Go checksum database verifies.

## Archive piped into tar or a script piped into sh (NONE)

Download to a file first, check it, then unpack or run it:

    curl -fsSL -o /tmp/tool.tar.gz "$(TOOL_URL)"
    echo "$(TOOL_SHA256)  /tmp/tool.tar.gz" | sha256sum -c -
    tar -xzf /tmp/tool.tar.gz -C "$(DEST)"

For `curl ... install.sh | sh`, pin the installer by commit and hash, or install the binary directly with a pinned
hash.

## Dockerfile ADD of a remote file (NONE)

    ADD --checksum=sha256:<64 hex> https://example.org/lib.a /lib/lib.a

or keep `ADD` and add `RUN echo "<64 hex>  /lib/lib.a" | sha256sum -c` right after it.

## Checksum list from the same release (SAME_ORIGIN)

Replace the downloaded `checksums.txt` with literal hashes per architecture in the repository, for example an
`ARG LIB_SHA256_x86_64=<64 hex>` and `ARG LIB_SHA256_aarch64=<64 hex>`, and check with `sha256sum -c`. Update the
literals in the same change that bumps the version.

## Data files from a moving branch (NONE)

Fetch from a tag or commit instead of `master`/`main`, and compare with a hash kept in the repository. For chain
genesis files, publish the expected hash next to the script and check it before moving the file into place.

## Developer setup scripts that fetch "latest" (NONE)

Replace `latest` and `stable.txt` lookups with explicit versions and pinned hashes; the official release pages of
kind, kubectl and similar tools publish per-file SHA-256 values to copy into the script.
