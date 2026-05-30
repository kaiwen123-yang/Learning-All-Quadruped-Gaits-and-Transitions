#!/usr/bin/env bash
set -euo pipefail

WORKSPACE_ROOT="${ALLGAITS_WORKSPACE_ROOT:-/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions}"
LOG="$WORKSPACE_ROOT/logs/install_plan_dryrun.log"
mkdir -p "$WORKSPACE_ROOT/logs"

{
  echo "[$(date -Iseconds)] DRY RUN: plan Isaac Gym import test"
  echo "This script does not activate conda, install Isaac Gym, or import isaacgym."
  echo "Planned steps after approval:"
  echo "  1. conda activate allgaits-igym-py38"
  echo "  2. install Isaac Gym Python package from user-provided local SDK"
  echo "  3. python -c 'import isaacgym; print(\"isaacgym import ok\")'"
  echo "  4. record python, torch, CUDA, nvidia-smi, and import logs under WORKSPACE_ROOT/logs"
  echo
} | tee -a "$LOG"
