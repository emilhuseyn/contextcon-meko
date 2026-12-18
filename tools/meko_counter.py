"""Read Meko's own token-savings counters for the Meko runs and write docs/meko-counter.json.

Meko's datapack metrics (`/datapacks/:id/metrics`) count, for every search, the tokens it sent against the tokens
the whole knowledge base would have been. score.py sets them next to the measured saving.
Usage: py tools/meko_counter.py meko-s1 meko-s2 ...      (Meko running; default: every meko-s<N> run in runs/)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pindesk.meko import Meko  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main(runs: list[str]) -> None:
    runs = runs or sorted((p.name for p in (ROOT / "runs").iterdir() if re.fullmatch(r"meko-s\d+", p.name)),
                          key=lambda n: int(n.split("-s")[1]))
    m = Meko()
    dps = {d["datapack_name"]: d["datapack_id"] for d in m.rest("GET", "/datapacks")}
    per = {}
    for r in runs:
        x = m.rest("GET", f"/datapacks/{dps['pindesk-' + r]}/metrics")
        per[r] = {k: x[k] for k in ("tokens_if_raw_total", "tokens_saved_total", "tokens_sent_total",
                                    "savings_requests", "kb_chunk_count", "kb_bytes")}
        per[r]["kb_tokens"] = x["context_size"]["knowledge"]["tokens"]
    tot = lambda k: sum(v[k] for v in per.values())  # noqa: E731
    first = per[runs[0]]
    out = {"runs": len(runs), "tokens_if_raw": tot("tokens_if_raw_total"), "tokens_saved": tot("tokens_saved_total"),
           "tokens_sent": tot("tokens_sent_total"), "requests": tot("savings_requests"),
           "saved_pct": tot("tokens_saved_total") / tot("tokens_if_raw_total") * 100,
           "example_run": runs[0], "kb_chunks": first["kb_chunk_count"], "kb_bytes": first["kb_bytes"],
           "kb_tokens": first["kb_tokens"], "kb_tokens_per_chunk": first["kb_tokens"] / first["kb_chunk_count"],
           "per_run": per}
    p = ROOT / "docs" / "meko-counter.json"
    p.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"wrote {p}: {out['tokens_saved']:,} tokens saved by Meko's count over {len(runs)} runs")


if __name__ == "__main__":
    main(sys.argv[1:])
