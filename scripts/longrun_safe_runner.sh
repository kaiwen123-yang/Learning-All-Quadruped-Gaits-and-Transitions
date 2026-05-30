#!/usr/bin/env bash
set -euo pipefail

export ALLGAITS_REPO_ROOT="${ALLGAITS_REPO_ROOT:-/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions}"
export REPO_ROOT="${REPO_ROOT:-$ALLGAITS_REPO_ROOT}"
export ASCII_WORKSPACE_ROOT="${ASCII_WORKSPACE_ROOT:-/home/kaiwen/allgaits_workspace}"
export WORKSPACE_ROOT="${WORKSPACE_ROOT:-$ASCII_WORKSPACE_ROOT}"
export ALLGAITS_WORKSPACE_ROOT="${ALLGAITS_WORKSPACE_ROOT:-$ASCII_WORKSPACE_ROOT}"
export CANONICAL_WORKSPACE_ROOT="${CANONICAL_WORKSPACE_ROOT:-$(readlink -f "$ASCII_WORKSPACE_ROOT")}"
export OBSIDIAN_VAULT_DIR="${OBSIDIAN_VAULT_DIR:-$CANONICAL_WORKSPACE_ROOT/notes/obsidian}"
export ISAACLAB_ROOT="${ISAACLAB_ROOT:-$ASCII_WORKSPACE_ROOT/external/IsaacLab}"
export GO2_URDF_ROOT="${GO2_URDF_ROOT:-$ASCII_WORKSPACE_ROOT/external/assets/go2_urdf}"
export OMNI_KIT_ACCEPT_EULA="${OMNI_KIT_ACCEPT_EULA:-YES}"

ensure_dirs() {
  mkdir -p \
    "$CANONICAL_WORKSPACE_ROOT/logs" \
    "$CANONICAL_WORKSPACE_ROOT/reports" \
    "$CANONICAL_WORKSPACE_ROOT/issues" \
    "$CANONICAL_WORKSPACE_ROOT/tmp" \
    "$CANONICAL_WORKSPACE_ROOT/results" \
    "$CANONICAL_WORKSPACE_ROOT/runs" \
    "$CANONICAL_WORKSPACE_ROOT/checkpoints" \
    "$CANONICAL_WORKSPACE_ROOT/videos" \
    "$CANONICAL_WORKSPACE_ROOT/logs/training_smoke" \
    "$CANONICAL_WORKSPACE_ROOT/reports/training_smoke" \
    "$CANONICAL_WORKSPACE_ROOT/runs/training_smoke" \
    "$CANONICAL_WORKSPACE_ROOT/checkpoints/training_smoke"
}

checkpoint() {
  ensure_dirs
  local phase="$1"
  local safety="$2"
  local next_action="$3"
  {
    echo
    echo "- timestamp: $(date -Iseconds)"
    echo "- branch: $(git -C "$REPO_ROOT" branch --show-current 2>/dev/null || echo unknown)"
    echo "- current_phase: $phase"
    echo "- safety_state: $safety"
    echo "- next_planned_action: $next_action"
  } >> "$CANONICAL_WORKSPACE_ROOT/reports/longrun_progress_checkpoints.md"
  {
    printf "%s\t%s\t%s\t%s\n" "$(date -Iseconds)" "$phase" "$safety" "$next_action"
  } >> "$CANONICAL_WORKSPACE_ROOT/logs/longrun_progress_checkpoints.log"
}

activate_env() {
  # shellcheck source=/dev/null
  source "$HOME/miniconda3/etc/profile.d/conda.sh"
  conda activate allgaits-isaaclab-py311
}

env_audit() {
  ensure_dirs
  activate_env
  {
    echo "=== date ==="
    date
    echo "=== python ==="
    python --version
    which python
    python -m pip --version
    echo "=== pip list ==="
    python -m pip list
    echo "=== pip check ==="
    python -m pip check || true
    echo "=== free -h ==="
    free -h
    echo "=== nvidia-smi ==="
    nvidia-smi
    echo "=== git status ==="
    git -C "$REPO_ROOT" status
    echo "=== path topology ==="
    echo "repo_root=$REPO_ROOT"
    echo "ascii_workspace_root=$ASCII_WORKSPACE_ROOT"
    echo "canonical_workspace_root=$CANONICAL_WORKSPACE_ROOT"
    echo "ascii_workspace_is_symlink=$(test -L "$ASCII_WORKSPACE_ROOT" && echo true || echo false)"
    echo "ascii_workspace_resolved=$(readlink -f "$ASCII_WORKSPACE_ROOT")"
    echo "canonical_git_root=$(git -C "$CANONICAL_WORKSPACE_ROOT" rev-parse --show-toplevel 2>/dev/null || echo not_git_repo)"
  } 2>&1 | tee "$CANONICAL_WORKSPACE_ROOT/logs/longrun_env_audit.log"
  python -m pip list > "$CANONICAL_WORKSPACE_ROOT/logs/longrun_pip_list_initial.log"
  python -m pip check > "$CANONICAL_WORKSPACE_ROOT/logs/longrun_pip_check_initial.log" 2>&1 || true
  {
    echo "# Longrun Environment Audit"
    echo
    echo "Generated: $(date -Iseconds)"
    echo
    echo "- Conda env: allgaits-isaaclab-py311"
    echo "- EULA env set for command scope: ${OMNI_KIT_ACCEPT_EULA}"
    echo "- REPO_ROOT: \`$REPO_ROOT\`"
    echo "- ASCII_WORKSPACE_ROOT: \`$ASCII_WORKSPACE_ROOT\`"
    echo "- CANONICAL_WORKSPACE_ROOT: \`$CANONICAL_WORKSPACE_ROOT\`"
    echo "- Canonical workspace git root: \`$(git -C "$CANONICAL_WORKSPACE_ROOT" rev-parse --show-toplevel 2>/dev/null || echo not_git_repo)\`"
    echo
    echo "The canonical workspace stores generated reports, logs, assets, and notes. The versioned Git worktree is REPO_ROOT."
  } > "$CANONICAL_WORKSPACE_ROOT/reports/longrun_env_audit.md"
}

dependency_audit_before_hid() {
  ensure_dirs
  activate_env
  {
    echo "=== pip show ==="
    python -m pip show hidapi hid prettytable flatdict gymnasium packaging psutil setuptools wheel pip || true
    echo "=== import probes ==="
    python - <<'PY'
mods = ["hid", "prettytable", "flatdict", "gymnasium", "packaging", "psutil"]
for name in mods:
    try:
        module = __import__(name)
        print(f"OK {name} version={getattr(module, '__version__', 'unknown')}")
    except Exception as exc:
        print(f"MISSING_OR_FAIL {name}: {type(exc).__name__}: {exc}")
PY
    echo "=== pip check ==="
    python -m pip check || true
  } 2>&1 | tee "$CANONICAL_WORKSPACE_ROOT/logs/longrun_dependency_audit_before_hid.log"
  {
    echo "# Dependency Audit Before HIDAPI"
    echo
    echo "Generated: $(date -Iseconds)"
    echo
    echo "- Purpose: verify current dependency state before installing metadata-confirmed \`hidapi==0.14.0.post2\`."
    echo "- packaging and psutil are not modified by this audit."
    echo "- Full log: \`$CANONICAL_WORKSPACE_ROOT/logs/longrun_dependency_audit_before_hid.log\`"
  } > "$CANONICAL_WORKSPACE_ROOT/reports/longrun_dependency_audit_before_hid.md"
}

install_hidapi() {
  ensure_dirs
  activate_env
  python -m pip install "hidapi==0.14.0.post2" 2>&1 | tee "$CANONICAL_WORKSPACE_ROOT/logs/longrun_hidapi_install.log"
  {
    echo "=== pip show hidapi ==="
    python -m pip show hidapi || true
    echo "=== hid import ==="
    python - <<'PY'
try:
    module = __import__("hid")
    print(f"OK hid version={getattr(module, '__version__', 'unknown')}")
except Exception as exc:
    print(f"MISSING_OR_FAIL hid: {type(exc).__name__}: {exc}")
    raise
PY
    echo "=== pip check ==="
    python -m pip check || true
  } 2>&1 | tee "$CANONICAL_WORKSPACE_ROOT/logs/longrun_pip_check_after_hidapi.log"
}

install_isaaclab_core_no_deps() {
  ensure_dirs
  activate_env
  {
    echo "=== before pip show isaaclab ==="
    python -m pip show isaaclab || true
    echo "=== install local isaaclab core no deps ==="
    python -m pip install --no-deps --editable "$ISAACLAB_ROOT/source/isaaclab"
    echo "=== after pip show isaaclab ==="
    python -m pip show isaaclab || true
    echo "=== import isaaclab ==="
    python - <<'PY'
import isaaclab
print(f"OK isaaclab version={getattr(isaaclab, '__version__', 'unknown')}")
print(f"file={getattr(isaaclab, '__file__', None)}")
PY
    echo "=== pip check ==="
    python -m pip check || true
  } 2>&1 | tee "$CANONICAL_WORKSPACE_ROOT/logs/dependency_autogate_iter_1_install_isaaclab.log"
}

run_import_torch() {
  ensure_dirs
  activate_env
  cd "$ISAACLAB_ROOT"
  python "$REPO_ROOT/scripts/test_isaaclab_import.py" 2>&1 | tee "$CANONICAL_WORKSPACE_ROOT/logs/longrun_isaaclab_import.log"
  if [ -f "$CANONICAL_WORKSPACE_ROOT/reports/isaaclab_import_test_eula_accepted.json" ]; then
    cp "$CANONICAL_WORKSPACE_ROOT/reports/isaaclab_import_test_eula_accepted.json" "$CANONICAL_WORKSPACE_ROOT/reports/longrun_isaaclab_import.json"
  fi
  python "$REPO_ROOT/scripts/test_isaaclab_torch_cuda_smoke.py" 2>&1 | tee "$CANONICAL_WORKSPACE_ROOT/logs/longrun_isaaclab_torch_smoke.log"
  if [ -f "$CANONICAL_WORKSPACE_ROOT/reports/isaaclab_torch_cuda_smoke_eula_retry.json" ]; then
    cp "$CANONICAL_WORKSPACE_ROOT/reports/isaaclab_torch_cuda_smoke_eula_retry.json" "$CANONICAL_WORKSPACE_ROOT/reports/longrun_isaaclab_torch_smoke.json"
  fi
}

empty_scene() {
  ensure_dirs
  activate_env
  cd "$ISAACLAB_ROOT"
  test -f "$ISAACLAB_ROOT/scripts/tutorials/00_sim/create_empty.py"
  set +e
  timeout 180s ./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless 2>&1 | tee "$CANONICAL_WORKSPACE_ROOT/logs/longrun_empty_scene_headless.log"
  local rc="${PIPESTATUS[0]}"
  set -e
  python - "$rc" "$CANONICAL_WORKSPACE_ROOT/logs/longrun_empty_scene_headless.log" "$CANONICAL_WORKSPACE_ROOT/reports/longrun_empty_scene_headless_result.json" "$CANONICAL_WORKSPACE_ROOT/reports/longrun_empty_scene_headless_report.md" <<'PY'
from __future__ import annotations

from datetime import datetime
import json
import re
import sys
from pathlib import Path

rc = int(sys.argv[1])
log_path = Path(sys.argv[2])
json_path = Path(sys.argv[3])
md_path = Path(sys.argv[4])
text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
lower = text.lower()
missing = None
match = re.search(r"(?:ModuleNotFoundError|ImportError): No module named ['\"]([^'\"]+)['\"]", text)
if match:
    missing = match.group(1)
clean_start = any(token in lower for token in ["simulationapp", "simulation app", "app started", "kit app"])
fatal = any(token in lower for token in ["traceback", "fatal", "segmentation fault", "killed", "error"])
if rc == 0:
    status = "passed"
    failure_type = None
elif rc == 124 and clean_start and not fatal:
    status = "manual_review"
    failure_type = "empty_scene_headless_timeout_after_startup_needs_manual_review"
elif missing:
    status = "failed"
    failure_type = "missing_dependency"
elif "packaging" in lower:
    status = "failed"
    failure_type = "packaging_runtime_conflict"
elif "psutil" in lower:
    status = "failed"
    failure_type = "psutil_runtime_conflict"
elif "killed" in lower or "out of memory" in lower or "oom" in lower:
    status = "failed"
    failure_type = "empty_scene_headless_oom_under_24g_policy"
else:
    status = "failed"
    failure_type = "empty_scene_headless_runtime_failed"
payload = {
    "generated": datetime.now().isoformat(timespec="seconds"),
    "command": "./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless",
    "timeout_seconds": 180,
    "returncode": rc,
    "status": status,
    "failure_type": failure_type,
    "missing_module": missing,
    "log_path": str(log_path),
    "success_criteria": "exit code 0, or clean start and clean close with no fatal errors",
}
json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
md_path.write_text(
    "\n".join(
        [
            "# Longrun Empty Scene Headless Report",
            "",
            f"Generated: {payload['generated']}",
            "",
            f"- Status: `{status}`",
            f"- Failure type: `{failure_type}`",
            f"- Missing module: `{missing}`",
            f"- Return code: `{rc}`",
            f"- Log: `{log_path}`",
            "",
        ]
    ),
    encoding="utf-8",
)
print(json.dumps(payload, indent=2, ensure_ascii=False))
sys.exit(0 if status == "passed" else rc if rc else 1)
PY
}

validate_core() {
  ensure_dirs
  cd "$REPO_ROOT"
  python3 -m pytest
  python3 scripts/verify_paper_source.py
  python3 scripts/audit_gait_matrices.py
  python3 scripts/plot_gait_timings.py
  python3 scripts/smoke_cpg.py
  python3 scripts/audit_go2_urdf_asset.py
  python3 scripts/check_go2_leg_order_mapping.py
}

case "${1:-}" in
  checkpoint)
    checkpoint "${2:-unknown_phase}" "${3:-unknown_safety}" "${4:-unknown_next_action}"
    ;;
  env_audit)
    env_audit
    ;;
  dependency_audit_before_hid)
    dependency_audit_before_hid
    ;;
  install_hidapi)
    install_hidapi
    ;;
  install_isaaclab_core_no_deps)
    install_isaaclab_core_no_deps
    ;;
  run_import_torch)
    run_import_torch
    ;;
  empty_scene)
    empty_scene
    ;;
  validate_core)
    validate_core
    ;;
  *)
    echo "usage: $0 {checkpoint|env_audit|dependency_audit_before_hid|install_hidapi|install_isaaclab_core_no_deps|run_import_torch|empty_scene|validate_core}" >&2
    exit 64
    ;;
esac
