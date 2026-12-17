# Lines that mention curl or wget but are not download sites

A scanner that looks for `curl`, `wget` or `ADD http` finds many lines that are not build-input downloads. Mark
these as not downloads.

## Installing the tool itself

- `apk add --no-cache ca-certificates curl`, `apt-get install -y wget`, a package list such as
  `ENV PACKAGES="curl build-base git"` or a line that is only `curl \` inside an `apt-get install` list. The
  package manager has its own signature checks; the line installs curl, it does not fetch a file with it.
- `which curl`, `command -v wget`, error messages such as `echo "Neither curl nor wget found"`.

## Talking to a service, not fetching a build input

- Health checks: `HEALTHCHECK ... CMD curl -f http://localhost:8080/health`, `curl -s -m 5 -f http://localhost:${port}/metrics`.
- RPC and API queries whose answer is read and discarded or used as a small value:
  `curl -s https://rpc.example.org/block | jq -r .result.block.header.height`, GitHub API calls, `curl -XPOST`
  to send alerts or data, uploads.
- Reading the local service under test: `get "127.0.0.1:${port}/metrics"`.

## Metadata lookups

- Version discovery: `curl -L -s https://dl.example.io/release/stable.txt`, `curl https://go.dev/dl/?mode=json`,
  reading a `download.json` to pick a tag. The value chooses what to download; the fetch that follows is the
  download site.
- A peer or seed list read from a JSON registry with `jq`.

## Verification material

- Detached signatures (`*.asc`, `*.sig`) and checksum lists (`checksums.txt`, `SHA256SUMS`) fetched only to check
  another file. They are part of the check of the real download, not download sites themselves.

## Calls of functions or targets

- A line that only calls a shell function or a make target (`f_install_protoc`, `wait_start`, `$(MAKE) tools`) is
  not a site. The fetch inside the function is the site and is judged where it is written.
- `go get`, `go install pkg@version` and `go mod download` fetch Go modules, which the Go checksum database and
  `go.sum` verify. They are out of scope for this policy.
