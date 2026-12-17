#!/usr/bin/env bash
# Run every seed in both modes, one after the other (one GPU). Usage: tools/run_all.sh 1 2 3
cd "$(dirname "$0")/.."
for seed in "$@"; do
  for mode in baseline meko; do
    py -u -m pindesk run --mode "$mode" --seed "$seed" --run-id "$mode-s$seed" > "runs/logs/$mode-s$seed.log" 2>&1
  done
done
