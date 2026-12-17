# Verification idioms that count as PINNED

Each idiom below is accepted when the expected value is a literal written in the repository. Read the whole
instruction: in Dockerfiles a single `RUN` often spans many lines joined with `\`, and the check can come several
lines after the fetch. In Makefiles the check can be in the same recipe, in a `@{ ... }` block, or in a variable
defined at the top of the file or in another file the Makefile reads.

## sha256sum against a literal

    echo "<64 hex>  file.tar.gz" | sha256sum -c -
    echo "$sha256 *go.tgz" | sha256sum -c -          # $sha256 set to a literal earlier in the same RUN
    echo "$REDIS_DOWNLOAD_SHA *redis.tar.gz" | sha256sum -c -   # ENV REDIS_DOWNLOAD_SHA <64 hex> above

The `case "$arch" in ... sha256='<64 hex>' ;; esac` pattern sets one literal per architecture before the fetch;
the later `sha256sum -c` checks it. Count this as PINNED.

## grep of a literal hash

    ADD https://example.org/lib.a /lib/lib.a
    RUN sha256sum /lib/lib.a | grep <64 hex literal>

`grep` exits non-zero when the hash is missing, so the build fails. PINNED. Compare with the SAME_ORIGIN form,
where the value given to `grep` comes from a downloaded checksum file.

## Explicit comparison in a recipe

    expected='$(TOOL_SHA256)'
    curl -fsSL -o "$archive" '$(TOOL_URL)'
    actual=$(sha256sum "$archive" | awk '{print $1}')
    if [ "$actual" != "$expected" ]; then echo mismatch; exit 1; fi

PINNED when `TOOL_SHA256` resolves to a literal in the repository, including through `$(shell ...)` calls that
print a variable from a script in the repository. Follow the variable to its definition before deciding.

## Dockerfile ADD --checksum

    ADD --checksum=sha256:<64 hex> https://example.org/tool.tar.gz /tmp/

PINNED. BuildKit refuses the file when the hash differs.

## Detached signatures with a pinned key

    wget -O tool.asc "$url.asc"
    gpg --batch --keyserver hkps://keys.openpgp.org --recv-keys <40 hex fingerprint>
    gpg --batch --verify tool.asc tool

PINNED when the full fingerprint is a literal in the repository (often in an `ENV GPG_KEY` line). The `.asc`
fetch itself is verification material, not a separate download site. `cosign verify` with a pinned public key or
a pinned certificate identity is PINNED too.

## Not enough on their own

- A version or a tag in the URL (`/v1.55.0/`, `$(TOOL_VERSION)`): tags can be moved or a release asset replaced.
- HTTPS, `curl -f`, `--fail`, `set -e`: they catch network errors, not wrong bytes.
- `chmod +x` and a later `--version` call: they show the file runs, not that it is the right file.
- A checksum computed and only printed (`sha256sum file` with no comparison).
