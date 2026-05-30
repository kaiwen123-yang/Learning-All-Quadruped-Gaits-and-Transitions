#!/usr/bin/env bash
set -euo pipefail

WORKSPACE_ROOT="${ALLGAITS_WORKSPACE_ROOT:-/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions}"
LOG="$WORKSPACE_ROOT/logs/install_plan_dryrun.log"
mkdir -p "$WORKSPACE_ROOT/logs"

{
  echo "[$(date -Iseconds)] DRY RUN: check install prerequisites"
  echo "No environment will be created. No package will be installed."
  echo "WORKSPACE_ROOT=$WORKSPACE_ROOT"
  echo "Expected paper PDF: $WORKSPACE_ROOT/papers/2411.04787v1.pdf"
  echo "Expected Isaac Gym package path: <user must provide>"
  echo "Recommended extraction target after approval: $WORKSPACE_ROOT/external/isaacgym"
  echo "python3: $(command -v python3 || true)"
  echo "conda: $(command -v conda || true)"
  echo "micromamba: $(command -v micromamba || true)"
  echo "nvidia-smi: $(command -v nvidia-smi || true)"
  echo "nvcc: $(command -v nvcc || true)"
  echo
} | tee -a "$LOG"
