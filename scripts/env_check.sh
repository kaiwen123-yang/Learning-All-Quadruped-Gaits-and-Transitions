#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="${ALLGAITS_REPO_ROOT:-/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions}"
WORKSPACE_ROOT="${ALLGAITS_WORKSPACE_ROOT:-/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions}"
OBSIDIAN_VAULT_DIR="${OBSIDIAN_VAULT_DIR:-$WORKSPACE_ROOT/notes/obsidian}"

export ALLGAITS_REPO_ROOT="$REPO_ROOT"
export ALLGAITS_WORKSPACE_ROOT="$WORKSPACE_ROOT"
export OBSIDIAN_VAULT_DIR="$OBSIDIAN_VAULT_DIR"

mkdir -p "$REPO_ROOT/docs" "$WORKSPACE_ROOT/docs_mirror" "$OBSIDIAN_VAULT_DIR/03_Environment"

AUDIT="$REPO_ROOT/docs/environment_audit.md"
RAW="$WORKSPACE_ROOT/logs/environment_audit_raw.txt"
mkdir -p "$WORKSPACE_ROOT/logs"

run_cmd() {
  local cmd="$1"
  {
    echo
    echo "## $cmd"
    echo
    echo '```text'
    (cd "$REPO_ROOT" && bash -lc "$cmd") 2>&1 || true
    echo '```'
  } >> "$RAW"
}

: > "$RAW"
run_cmd "pwd"
run_cmd "whoami"
run_cmd "uname -a"
run_cmd "lsb_release -a"
run_cmd "echo \$WSL_DISTRO_NAME"
run_cmd "git --version"
run_cmd "git remote -v"
run_cmd "git status"
run_cmd "ssh -T git@github.com || true"
run_cmd "gh auth status || true"
run_cmd "nvidia-smi"
run_cmd "nvcc --version || true"
run_cmd "python3 --version"
run_cmd "which python3"
run_cmd "conda --version || micromamba --version || true"
run_cmd "conda info || true"
run_cmd "command -v bwrap || true"
run_cmd "df -h"
run_cmd "free -h"
run_cmd "printenv | grep -E \"CUDA|CONDA|ROS|WSL|PYTHON|ALLGAITS|OBSIDIAN\" || true"

github_ssh="needs review"
grep -qi "successfully authenticated" "$RAW" && github_ssh="normal"
cuda_visible="not visible"
grep -q "NVIDIA-SMI" "$RAW" && cuda_visible="visible"
conda_available="not available"
grep -q "conda " "$RAW" && conda_available="available"
python_version="$(python3 --version 2>&1 || true)"
mem_line="$(free -h | awk '/^Mem:/ {print $2 " total, " $7 " available"}')"

cat > "$AUDIT" <<EOF
# Environment Audit

Generated: $(date -Iseconds)

REPO_ROOT: \`$REPO_ROOT\`

WORKSPACE_ROOT: \`$WORKSPACE_ROOT\`

OBSIDIAN_VAULT_DIR: \`$OBSIDIAN_VAULT_DIR\`

## Judgement

- GitHub SSH: $github_ssh. See raw command output below.
- CUDA visibility: $cuda_visible through \`nvidia-smi\`.
- Conda availability: $conda_available.
- Current Python: \`$python_version\`.
- Isaac Gym Python fit: Isaac Gym Preview 4 commonly expects a Python 3.8 style environment; this current interpreter is only an audit baseline and should not be treated as the strict reproduction environment.
- Educational minimal reproduction fit: suitable if \`numpy\`, \`matplotlib\`, and \`pytest\` import successfully.
- Strict Isaac Gym reproduction fit: not yet validated. It needs a separate Python 3.8 conda environment, Isaac Gym Preview 4 import/headless tests, and small env-count smoke tests before training.
- Largest current risk: RTX 5080 Laptop GPU plus Ubuntu 22.04/WSL2 and about $mem_line WSL memory may be incompatible or insufficient for legacy Isaac Gym and large 4096-env runs.

## Prohibited Actions During This Stage

- Isaac Gym was not installed.
- Isaac Lab was not installed.
- No \`sudo apt install\` was run.
- System CUDA and shell profile files were not modified.
- No formal training was started.

## Raw Command Output

EOF
cat "$RAW" >> "$AUDIT"

cp "$AUDIT" "$WORKSPACE_ROOT/docs_mirror/environment_audit.md"

cat > "$OBSIDIAN_VAULT_DIR/03_Environment/WSL_Ubuntu22_CUDA_RTX5080.md" <<EOF
---
title: WSL Ubuntu 22 CUDA RTX5080
created: $(date -Iseconds)
updated: $(date -Iseconds)
tags: [environment, allgaits, wsl, cuda]
source: environment_audit
status: draft
---

# WSL Ubuntu 22 CUDA RTX5080

This note mirrors the current environment audit for [[AllGaits_2411_04787v1]].

## Summary

- GitHub SSH: $github_ssh.
- CUDA visibility: $cuda_visible.
- Conda availability: $conda_available.
- Current Python: \`$python_version\`.
- Memory note: \`$mem_line\`.
- Strict path risk: [[IsaacGym_Legacy_Risk]] and [[IsaacLab_Port_Risk]].

## Link Map

- [[Strict_vs_Port_Strategy]]
- [[CPG_Rhythm_Generation]]
- [[PPO_Training_Setup]]

Full raw output is stored in \`docs/environment_audit.md\` and \`$WORKSPACE_ROOT/docs_mirror/environment_audit.md\`.
EOF

echo "Environment audit written to $AUDIT"
