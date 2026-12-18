"""py -m pindesk run|score|... : see README.md."""
from __future__ import annotations

import argparse
import sys


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="pindesk")
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="audit the corpus once in one mode")
    r.add_argument("--mode", choices=["baseline", "meko", "meko-v2"], required=True,
                   help="meko-v2: the post-hoc variant described in docs/METHODOLOGY.md")
    r.add_argument("--seed", type=int, default=1, help="repository order")
    r.add_argument("--run-id")
    r.add_argument("--repos", help="comma-separated repository ids (default: all)")
    r.add_argument("--stop-after", type=int, help="stop after N repositories, as if the run crashed")
    r.add_argument("--resume", action="store_true", help="continue --run-id from its last checkpoint")

    s = sub.add_parser("score", help="score runs against the hand labels and write the results table")
    s.add_argument("runs", nargs="*", help="run folders (default: every run under runs/)")
    s.add_argument("--out", default="docs/RESULTS.md")

    lg = sub.add_parser("ledger", help="load runs into the YugabyteDB audit ledger")
    lg.add_argument("runs", nargs="*", help="run folders (default: every run under runs/)")

    a = sub.add_parser("audit", help="audit report for one Meko run, built from Meko's trace data")
    a.add_argument("run_id")
    a.add_argument("--out", default=None)

    e = sub.add_parser("explain", help="plain-language page for one decision, built from its Meko trace")
    e.add_argument("run_id")
    e.add_argument("decision_id")
    e.add_argument("--out", default=None)

    p = sub.add_parser("replay", help="re-run one recorded decision from its Meko prompt artifact")
    p.add_argument("run_id")
    p.add_argument("decision_id")
    p.add_argument("--without-memory", action="store_true", help="drop the shared-memory lessons first")
    p.add_argument("--json", action="store_true", help="print the recorded and replayed outputs in full")

    ab = sub.add_parser("ablate", help="replay every decision that used team lessons without them, and compare")
    ab.add_argument("run_id")

    args = ap.parse_args(argv)
    if args.cmd == "run":
        from .pipeline import Run
        ids = args.repos.split(",") if args.repos else None
        run = Run(args.mode, args.seed, args.run_id, ids)
        run.go(stop_after=args.stop_after, resume=args.resume)
        print(f"run folder: runs/{run.run_id}")
    elif args.cmd == "score":
        from . import score
        score.main(args.runs, args.out)
    elif args.cmd == "ledger":
        from . import ledger
        ledger.main(args.runs)
    elif args.cmd == "audit":
        from . import audit
        audit.report(args.run_id, args.out)
    elif args.cmd == "explain":
        from . import audit
        audit.explain(args.run_id, args.decision_id, args.out)
    elif args.cmd == "replay":
        from . import audit
        audit.replay(args.run_id, args.decision_id, args.without_memory, args.json)
    elif args.cmd == "ablate":
        from . import audit
        audit.ablate(args.run_id)
    return 0


if __name__ == "__main__":
    sys.exit(main())
