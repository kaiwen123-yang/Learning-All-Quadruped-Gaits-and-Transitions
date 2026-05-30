#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="${ALLGAITS_REPO_ROOT:-/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions}"
WORKSPACE_ROOT="${ALLGAITS_WORKSPACE_ROOT:-/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions}"
OBSIDIAN_VAULT_DIR="${OBSIDIAN_VAULT_DIR:-$WORKSPACE_ROOT/notes/obsidian}"

export ALLGAITS_REPO_ROOT="$REPO_ROOT"
export ALLGAITS_WORKSPACE_ROOT="$WORKSPACE_ROOT"
export OBSIDIAN_VAULT_DIR="$OBSIDIAN_VAULT_DIR"
export PYTHONPATH="$REPO_ROOT/src:${PYTHONPATH:-}"

python3 - <<'PY'
from allgaits.paths import ensure_workspace_tree
ensure_workspace_tree()
PY

mkdir -p "$WORKSPACE_ROOT/logs"
{
  echo "# WORKSPACE_ROOT tree"
  echo
  echo "Generated: $(date -Iseconds)"
  echo "WORKSPACE_ROOT=$WORKSPACE_ROOT"
  echo
  find "$WORKSPACE_ROOT" -maxdepth 2 -type d | sort
} > "$WORKSPACE_ROOT/logs/bootstrap_workspace_tree.txt"

echo "Workspace initialized at $WORKSPACE_ROOT"
echo "Obsidian vault: $OBSIDIAN_VAULT_DIR"
