"""Corpus helper: print a repo's build files and every line that fetches something, for hand labelling.

py tools/discover.py owner/repo [sha]
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pindesk import github, sites  # noqa: E402


def main() -> None:
    repo = sys.argv[1]
    sha = sys.argv[2] if len(sys.argv) > 2 else github.head_sha(repo)
    print(f"# {repo}@{sha}")
    files = github.build_files(repo, sha)
    print(f"# {len(files)} build files")
    for path in files:
        text = github.file(repo, sha, path)
        found = sites.candidates(path, text)
        if not found:
            continue
        print(f"\n## {path} ({len(text.splitlines())} lines)")
        for c in found:
            print(f"{c.line:5d} [{c.kind}] {c.text[:170]}")


if __name__ == "__main__":
    main()
