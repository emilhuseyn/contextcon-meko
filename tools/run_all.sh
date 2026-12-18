#!/usr/bin/env bash
# Run every seed in both modes, one after the other (one GPU). Usage: tools/run_all.sh 1 2 3
# A run ID is never reused: an existing runs/<id> stops the script (delete it or use --resume by hand).
set -e
cd "$(dirname "$0")/.."
mkdir -p runs/logs
for seed in "$@"; do
  for mode in baseline meko; do
    if [ -e "runs/$mode-s$seed" ]; then
      echo "runs/$mode-s$seed exists: refusing to reuse a run ID" >&2
      exit 1
    fi
  done
done
for seed in "$@"; do
  for mode in baseline meko; do
    py -u -m pindesk run --mode "$mode" --seed "$seed" --run-id "$mode-s$seed" > "runs/logs/$mode-s$seed.log" 2>&1
  done
done
