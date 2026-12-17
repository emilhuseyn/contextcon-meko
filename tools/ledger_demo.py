"""Two queries over the YugabyteDB ledger, printed as tables (used for the demo video)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pindesk import ledger  # noqa: E402

QUERIES = [
    ("Quality and tokens per mode, all measured runs", ["mode", "runs", "lines_right", "lines", "pct", "tokens"],
     """SELECT r.mode, count(DISTINCT r.run_id) AS runs,
          sum(s.correct::int) AS lines_right, count(*) AS lines,
          round(100.0 * sum(s.correct::int) / count(*), 1) AS pct,
          (SELECT sum(d.prompt_tokens + d.completion_tokens) FROM decisions d JOIN runs r2 USING (run_id)
            WHERE r2.mode = r.mode AND r2.run_id LIKE r2.mode || '-s%') AS tokens
        FROM sites s JOIN runs r USING (run_id) WHERE r.run_id ~ '-s[0-9]$' GROUP BY r.mode ORDER BY r.mode;"""),
    ("Unsafe downloads found in run meko-s1, each joined to its Meko trace turn",
     ["repo_id", "site", "class", "meko_turn", "tokens"],
     """SELECT s.repo_id, s.path || ':' || s.line AS site, s.final_class AS class,
          left(d.message_id, 12) AS meko_turn, d.prompt_tokens AS tokens
        FROM sites s JOIN decisions d ON d.run_id = s.run_id
          AND d.decision_id = s.repo_id || ':verify:' || s.path || ':' || s.line
        WHERE s.run_id = 'meko-s1' AND s.final_class <> 'PINNED' AND s.correct
        ORDER BY s.repo_id, s.line LIMIT 10;"""),
]


def table(head: list[str], rows: list[list[str]]) -> str:
    w = [max(len(h), *(len(r[i]) for r in rows)) for i, h in enumerate(head)]
    line = lambda r: " | ".join(c.ljust(w[i]) for i, c in enumerate(r))  # noqa: E731
    return "\n".join([line(head), "-+-".join("-" * x for x in w)] + [line(r) for r in rows])


for title, head, q in QUERIES:
    print(f"yugabyte=# -- {title}")
    rows = ledger.sql(q)
    print(table(head, rows))
    print(f"({len(rows)} rows)\n")
