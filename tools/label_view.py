"""Print every candidate of one corpus repo with the block around it, for hand labelling.

py tools/label_view.py <id> [<id> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pindesk import corpus, sites  # noqa: E402


def main() -> None:
    want = set(sys.argv[1:])
    for r in corpus.repos():
        if want and r.id not in want:
            continue
        r.load()
        print(f"\n######## {r.id} {r.repo}@{r.sha[:12]} helpers={r.helpers()}")
        shown: set[tuple[str, int, int]] = set()
        groups: dict[tuple[str, int, int], list] = {}
        for c in r.candidates():
            first, last, text = sites.block(r.texts[c.path], c.line, pad=1, cap=30)
            groups.setdefault((c.path, first, last), [text]).append(c)
        for (path, first, last), (text, *cs) in groups.items():
            for c in cs:
                print(f"=== {r.id}|{c.path}|{c.line} [{c.kind}] {c.text[:110]}")
            if (path, first, last) not in shown:
                shown.add((path, first, last))
                print(text)
            print()


if __name__ == "__main__":
    main()
