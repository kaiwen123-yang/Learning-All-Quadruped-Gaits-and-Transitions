#!/usr/bin/env python3
"""Run a 2-second CPG smoke test for all educational gait templates."""

from __future__ import annotations

from datetime import datetime
import json
import math
from pathlib import Path
import sys
import warnings

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import matplotlib

matplotlib.use("Agg")
warnings.filterwarnings("ignore", message="Unable to import Axes3D.*")
import matplotlib.pyplot as plt
import numpy as np

from allgaits.cpg import simulate
from allgaits.gaits import GAIT_TIMINGS, LEGS, export_phase_matrices, phase_bias_matrix
from allgaits.metrics import mean_abs_phase_velocity
from allgaits.paths import get_obsidian_vault_dir, workspace_subdir
from allgaits.pattern_formation import foot_trajectory


def _plot_smoke(key: str, sim: dict[str, np.ndarray], feet: np.ndarray) -> str:
    fig_dir = workspace_subdir("figures/cpg_smoke")
    path = fig_dir / f"{key}_smoke.png"
    t = sim["t"]
    r = sim["r"]
    theta = np.unwrap(sim["theta"], axis=0)
    fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=False)
    for idx, leg in enumerate(LEGS):
        axes[0].plot(t, theta[:, idx], label=leg)
        axes[1].plot(t, r[:, idx], label=leg)
        axes[2].plot(feet[:, idx, 0], feet[:, idx, 1], label=leg)
    axes[0].set_ylabel("theta (rad)")
    axes[1].set_ylabel("r")
    axes[2].set_xlabel("x foot")
    axes[2].set_ylabel("z foot")
    axes[0].set_title(f"{GAIT_TIMINGS[key].name} CPG smoke")
    for ax in axes:
        ax.grid(alpha=0.25)
        ax.legend(ncol=4, fontsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return str(path)


def main() -> None:
    log_path = workspace_subdir("logs") / "minimal_cpg_smoke.log"
    result_dir = workspace_subdir("results/minimal_cpg")
    export_phase_matrices()
    seconds = 2.0
    dt = 0.001
    summary: dict[str, dict[str, object]] = {}
    lines = [f"minimal_cpg_smoke started {datetime.now().isoformat(timespec='seconds')}"]
    for key in GAIT_TIMINGS:
        sim = simulate(
            phase_bias_matrix(key),
            seconds=seconds,
            dt=dt,
            mu=np.ones(4),
            omega=np.full(4, 2.0 * math.pi * 2.0),
            method="rk4",
        )
        feet = foot_trajectory(sim["r"], sim["theta"])
        npz_path = result_dir / f"{key}.npz"
        np.savez_compressed(npz_path, t=sim["t"], r=sim["r"], theta=sim["theta"], feet=feet)
        fig_path = _plot_smoke(key, sim, feet)
        finite = bool(np.isfinite(sim["r"]).all() and np.isfinite(sim["theta"]).all() and np.isfinite(feet).all())
        summary[key] = {
            "name": GAIT_TIMINGS[key].name,
            "finite": finite,
            "steps": int(sim["t"].shape[0]),
            "mean_abs_phase_velocity": mean_abs_phase_velocity(sim["theta"], dt),
            "npz": str(npz_path),
            "figure": fig_path,
        }
        lines.append(f"{key}: finite={finite} npz={npz_path} figure={fig_path}")
    summary_path = result_dir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    lines.append(f"summary={summary_path}")
    log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    note = get_obsidian_vault_dir() / "06_Results" / "Minimal_CPG_Smoke_Test.md"
    note.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now().isoformat(timespec="seconds")
    note_lines = [
        "---",
        "title: Minimal CPG Smoke Test",
        f"created: {now}",
        f"updated: {now}",
        "tags: [results, allgaits, cpg, smoke-test]",
        "source: scripts/smoke_cpg.py",
        "status: draft",
        "---",
        "",
        "# Minimal CPG Smoke Test",
        "",
        "This smoke test validates the educational math layer for [[CPG_Rhythm_Generation]], [[Gait_Coupling_Matrices]], and [[Pattern_Formation]].",
        "",
        f"- Summary JSON: `{summary_path}`",
        f"- Log: `{log_path}`",
        "",
        "## Generated Figures",
        "",
    ]
    for key, payload in summary.items():
        note_lines.append(f"- {payload['name']}: `{payload['figure']}`")
    note.write_text("\n".join(note_lines) + "\n", encoding="utf-8")
    print(f"Smoke test complete. Summary: {summary_path}")


if __name__ == "__main__":
    main()
