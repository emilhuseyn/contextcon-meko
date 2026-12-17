"""The corpus: real repos at pinned commits, the files in scope, and the hand-written labels."""
from __future__ import annotations

import csv
import json
from dataclasses import dataclass, field
from pathlib import Path

from . import github, sites

ROOT = Path(__file__).resolve().parent.parent
REPOS = ROOT / "corpus" / "repos.json"
LABELS = ROOT / "corpus" / "labels.csv"
VERIFY = ("PINNED", "SAME_ORIGIN", "NONE")


@dataclass
class Repo:
    id: str
    repo: str
    sha: str
    family: str
    files: list[str]
    texts: dict[str, str] = field(default_factory=dict)

    def load(self) -> "Repo":
        for p in self.files:
            self.texts[p] = github.file(self.repo, self.sha, p)
        return self

    def helpers(self) -> list[str]:
        names: list[str] = []
        for t in self.texts.values():
            names += [h for h in sites.helpers_in(t) if h not in names]
        return names

    def candidates(self) -> list[sites.Candidate]:
        hs = self.helpers()
        out: list[sites.Candidate] = []
        for p in self.files:
            out += sites.candidates(p, self.texts[p], hs)
        return out

    def url(self, path: str, line: int | None = None) -> str:
        u = f"https://github.com/{self.repo}/blob/{self.sha}/{path}"
        return u + (f"#L{line}" if line else "")


def repos() -> list[Repo]:
    return [Repo(**r) for r in json.loads(REPOS.read_text(encoding="utf-8"))]


def labels() -> dict[str, dict]:
    """key 'id|path|line' -> {download: bool, verify: PINNED|SAME_ORIGIN|NONE|'' , evidence, note}"""
    out: dict[str, dict] = {}
    if not LABELS.exists():
        return out
    with LABELS.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            out[f"{row['id']}|{row['path']}|{row['line']}"] = {
                "download": row["download"] == "y",
                "verify": row["verify"],
                "evidence": row["evidence"],
                "note": row["note"],
            }
    return out


def repo_verdict(id_: str, labs: dict[str, dict]) -> str:
    rows = [v for k, v in labs.items() if k.startswith(id_ + "|") and v["download"]]
    if not rows:
        return "NO_DOWNLOADS"
    return "PASS" if all(r["verify"] == "PINNED" for r in rows) else "FAIL"
