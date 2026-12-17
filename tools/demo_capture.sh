#!/usr/bin/env bash
# Capture the terminal output shown in the demo video: a stopped and resumed run, a replay, a ledger query.
cd "$(dirname "$0")/.."
export PYTHONIOENCODING=utf-8
RUN=meko-resume-demo
REPOS=prometheus,node_exporter,alertmanager,juno,neutron,osmosis,blackbox_exporter,mysqld_exporter
{
  echo "\$ py -m pindesk run --mode meko --seed 4 --run-id $RUN --repos <8 repositories> --stop-after 4"
  py -u -m pindesk run --mode meko --seed 4 --run-id $RUN --repos $REPOS --stop-after 4
  echo
  echo "\$ py -m pindesk run --mode meko --seed 4 --run-id $RUN --repos <8 repositories> --resume"
  py -u -m pindesk run --mode meko --seed 4 --run-id $RUN --repos $REPOS --resume
} 2>&1 | tee runs/demo/resume.txt
DID=${1:-prometheus:verify:Makefile.common:402}
{
  echo "\$ py -m pindesk replay meko-s1 $DID"
  py -m pindesk replay meko-s1 "$DID"
  echo
  echo "\$ py -m pindesk replay meko-s1 $DID --without-memory"
  py -m pindesk replay meko-s1 "$DID" --without-memory
} 2>&1 | tee runs/demo/replay.txt
