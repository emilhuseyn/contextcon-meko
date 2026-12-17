"""Read-only GitHub access with an on-disk cache: a repo's tree and files at a pinned commit."""
from __future__ import annotations

import json
import os
import re
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache" / "github"
BUILD_FILE = re.compile(r"(^|/)(Dockerfile[^/]*|[^/]*\.Dockerfile|Makefile[^/]*|[^/]*\.mk|[^/]*\.sh|[^/]*\.bash|Earthfile|Justfile|justfile)$")
SKIP_DIR = re.compile(r"(^|/)(node_modules|vendor|third_party|testdata|\.git)/")
_token: str | None = None


def token() -> str:
    global _token
    if _token is None:
        _token = os.environ.get("GITHUB_TOKEN") or ""
        if not _token:
            try:
                _token = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=20).stdout.strip()
            except Exception:
                _token = ""
    return _token


def _get(url: str, accept: str = "application/vnd.github+json") -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "pindesk", "Accept": accept})
    if token() and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {token()}")
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))
    raise RuntimeError("unreachable")


def head_sha(repo: str, ref: str = "HEAD") -> str:
    return json.loads(_get(f"https://api.github.com/repos/{repo}/commits/{ref}"))["sha"]


def tree(repo: str, sha: str) -> list[str]:
    p = CACHE / repo / sha / ".tree.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    data = json.loads(_get(f"https://api.github.com/repos/{repo}/git/trees/{sha}?recursive=1"))
    paths = [t["path"] for t in data.get("tree", []) if t.get("type") == "blob"]
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(paths), encoding="utf-8")
    return paths


def build_files(repo: str, sha: str) -> list[str]:
    return sorted(p for p in tree(repo, sha) if BUILD_FILE.search(p) and not SKIP_DIR.search(p))


def file(repo: str, sha: str, path: str) -> str:
    p = CACHE / repo / sha / path
    if p.exists():
        return p.read_text(encoding="utf-8")
    text = _get(f"https://raw.githubusercontent.com/{repo}/{sha}/{path}", accept="*/*").decode("utf-8", "replace")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="")
    return text
