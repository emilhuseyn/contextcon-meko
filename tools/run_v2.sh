#!/usr/bin/env bash
# The post-hoc Meko v2 runs (docs/METHODOLOGY.md), then the lesson ablation of each. Usage: tools/run_v2.sh 1 2 3
# Waits for mains power before each run: on battery the laptop GPU throttles and latency is not comparable.
set -e
cd "$(dirname "$0")/.."
mkdir -p runs/logs
for seed in "$@"; do
  [ -e "runs/meko-v2-s$seed" ] && { echo "runs/meko-v2-s$seed exists: refusing to reuse a run ID" >&2; exit 1; }
done
on_ac() { [ "$(powershell -NoProfile -Command '(Get-CimInstance Win32_Battery).BatteryStatus' | tr -d '\r')" != "1" ]; }
for seed in "$@"; do
  until on_ac; do sleep 60; done
  echo "$(date '+%F %T') start meko-v2-s$seed (power ok)"
  py -u -m pindesk run --mode meko-v2 --seed "$seed" --run-id "meko-v2-s$seed" < /dev/null > "runs/logs/meko-v2-s$seed.log" 2>&1
  on_ac && echo "$(date '+%F %T') end meko-v2-s$seed (power ok)" || echo "$(date '+%F %T') end meko-v2-s$seed (ON BATTERY)"
done
for seed in "$@"; do
  until on_ac; do sleep 60; done
  py -u -m pindesk ablate "meko-v2-s$seed" < /dev/null > "runs/logs/ablate-meko-v2-s$seed.log" 2>&1
  echo "$(date '+%F %T') ablated meko-v2-s$seed"
done
echo done
