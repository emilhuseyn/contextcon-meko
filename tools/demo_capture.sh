#!/usr/bin/env bash
# Capture the terminal output shown in the demo video.
#   bash tools/demo_capture.sh resume            stop a run after 4 repositories, then resume it from Meko
#   bash tools/demo_capture.sh replay <decision> replay a recorded decision with and without the team's lessons
#   bash tools/demo_capture.sh ledger            two queries over the YugabyteDB ledger
cd "$(dirname "$0")/.."
export PYTHONIOENCODING=utf-8
mkdir -p runs/demo
case "$1" in
resume)
  RUN=meko-resume-demo
  REPOS=prometheus,node_exporter,alertmanager,juno,neutron,osmosis,blackbox_exporter,mysqld_exporter
  {
    echo "\$ py -m pindesk run --mode meko --seed 4 --run-id $RUN --repos <8 repositories> --stop-after 4"
    py -u -m pindesk run --mode meko --seed 4 --run-id $RUN --repos $REPOS --stop-after 4
    echo
    echo "\$ py -m pindesk run --mode meko --seed 4 --run-id $RUN --repos <8 repositories> --resume"
    py -u -m pindesk run --mode meko --seed 4 --run-id $RUN --repos $REPOS --resume
  } 2>&1 | tee runs/demo/resume.txt ;;
replay)
  DID=$2
  {
    echo "\$ py -m pindesk replay meko-s1 $DID"
    py -m pindesk replay meko-s1 "$DID"
    echo
    echo "\$ py -m pindesk replay meko-s1 $DID --without-memory"
    py -m pindesk replay meko-s1 "$DID" --without-memory
  } 2>&1 | tee runs/demo/replay.txt ;;
ledger)
  py tools/ledger_demo.py 2>&1 | tee runs/demo/ledger.txt ;;
*) echo "usage: $0 resume | replay <decision> | ledger"; exit 2 ;;
esac
