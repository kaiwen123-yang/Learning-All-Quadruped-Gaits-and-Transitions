#!/usr/bin/env bash
set -euo pipefail

WORKSPACE_ROOT="${ALLGAITS_WORKSPACE_ROOT:-/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions}"
LOG="$WORKSPACE_ROOT/logs/install_plan_dryrun.log"
mkdir -p "$WORKSPACE_ROOT/logs"

{
  echo "[$(date -Iseconds)] DRY RUN: plan conda environment creation"
  echo "This script does not run conda create."
  echo "Planned environment name: allgaits-igym-py38"
  echo "Planned command after approval:"
  echo "  conda create -n allgaits-igym-py38 python=3.8"
  echo "Isolation rule: do not modify ROS2 Humble or system Python."
  echo "Rollback command after approval if needed:"
  echo "  conda env remove -n allgaits-igym-py38"
  echo
} | tee -a "$LOG"
