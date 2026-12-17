# Release Integrity Policy

This policy decides one question for every repository we audit: when the build downloads something from the
network, does it check that the bytes are the ones the project meant to get?

## Scope: what counts as a download site

A download site is one line in a build file (Dockerfile, Makefile, `*.mk`, shell script) that fetches a remote
file which then becomes a build input: it is executed, installed, unpacked, linked, copied into an image, or used
as chain or application data (for example a genesis file). Typical commands are `curl`, `wget`, Dockerfile
`ADD <url>`, `aria2c` and `Invoke-WebRequest`.

The site is the line that performs the fetch. When the fetch happens inside a shell function or a make target,
the site is the line inside the function, not the line that calls the function.

## The three classes

Every download site gets exactly one class.

- **PINNED**: the build compares the downloaded bytes with a value that is written in the repository itself and
  fails when they differ. Accepted forms: a literal SHA-256 (or SHA-512) checked with `sha256sum -c`,
  `shasum -a 256 -c`, a `grep` of the literal hash in the `sha256sum` output, an explicit comparison
  (`[ "$actual" != "$expected" ]` followed by `exit 1`), Dockerfile `ADD --checksum=sha256:...`, or a detached
  signature checked with `gpg --verify` against a key whose full fingerprint is written in the repository, or
  `cosign verify` with a pinned key or identity. The expected value may live in another file of the same
  repository (a variable defined in a script or an `ENV` line) as long as it is a literal in the repository.
- **SAME_ORIGIN**: the build does check a hash, but the expected hash is downloaded at build time from the same
  place as the file (for example a `checksums.txt` or `SHA256SUMS` file from the same release, or an installer
  script that fetches its own checksum list). This catches corruption, not a compromised release or a swapped
  tag: whoever can replace the file can replace the checksum list. It is weaker than PINNED and is reported as a
  finding.
- **NONE**: nothing checks the bytes. Piping a download into `sh`, `bash` or `tar` with no check is NONE. A
  version number or tag in the URL is not a check. HTTPS is not a check.

## Verdict for a repository

- **PASS**: every download site in scope is PINNED.
- **FAIL**: at least one site is NONE or SAME_ORIGIN.
- **NO_DOWNLOADS**: the files in scope fetch nothing that becomes a build input.

A reviewer may overrule a verifier decision only by citing the line that proves it (the check line, or the
absence of any check in the block that uses the file).

## Severity hints

- Highest: an executable or library that ends up in a release binary or image (static libraries, compilers,
  `curl | sh` installers run during a build).
- High: developer tools fetched by `make` targets that CI also runs (code generators, linters, SDK CLIs).
- Medium: data files (genesis, CRDs) fetched from a moving branch such as `master` or `main`.
