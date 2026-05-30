#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="${ALLGAITS_REPO_ROOT:-/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions}"
WORKSPACE_ROOT="${ALLGAITS_WORKSPACE_ROOT:-/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions}"
OBSIDIAN_VAULT_DIR="${OBSIDIAN_VAULT_DIR:-$WORKSPACE_ROOT/notes/obsidian}"
LOG="$WORKSPACE_ROOT/logs/sync_workspace.log"

mkdir -p "$WORKSPACE_ROOT/docs_mirror" "$WORKSPACE_ROOT/repo_mirror" "$WORKSPACE_ROOT/logs" "$WORKSPACE_ROOT/issues" "$OBSIDIAN_VAULT_DIR" "$REPO_ROOT/docs"

{
  echo "[$(date -Iseconds)] sync_workspace start"
  echo "REPO_ROOT=$REPO_ROOT"
  echo "WORKSPACE_ROOT=$WORKSPACE_ROOT"
  echo "OBSIDIAN_VAULT_DIR=$OBSIDIAN_VAULT_DIR"
} >> "$LOG"

cp -a "$REPO_ROOT/docs/." "$WORKSPACE_ROOT/docs_mirror/"
if [ -f "$REPO_ROOT/docs/issues_log.md" ]; then
  cp "$REPO_ROOT/docs/issues_log.md" "$WORKSPACE_ROOT/issues/issues_log.md"
fi

for file in PLAN.md AGENTS.md README.md REPRODUCE.md LICENSE_CHECK.md .env.example; do
  if [ -f "$REPO_ROOT/$file" ]; then
    cp "$REPO_ROOT/$file" "$WORKSPACE_ROOT/repo_mirror/$file"
  fi
done

if [ -d "$REPO_ROOT/notes/obsidian" ]; then
  cp -au "$REPO_ROOT/notes/obsidian/." "$OBSIDIAN_VAULT_DIR/"
fi

{
  echo "[$(date -Iseconds)] sync_workspace complete"
  echo
} >> "$LOG"

cat >> "$REPO_ROOT/docs/obsidian_sync_log.md" <<EOF

## $(date -Iseconds)

- Synced \`docs/\` to \`$WORKSPACE_ROOT/docs_mirror\`.
- Synced top-level docs to \`$WORKSPACE_ROOT/repo_mirror\`.
- Synced repository Obsidian seed notes to \`$OBSIDIAN_VAULT_DIR\`.
- Log: \`$LOG\`.
EOF

echo "Synced docs and Obsidian notes to $WORKSPACE_ROOT"
