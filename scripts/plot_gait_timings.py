#!/usr/bin/env python3
"""Plot educational gait timing templates to WORKSPACE_ROOT."""

from __future__ import annotations

from datetime import datetime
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

from allgaits.gaits import GAIT_TIMINGS, LEGS, export_phase_matrices
from allgaits.paths import get_obsidian_vault_dir, workspace_subdir


def _plot_one(key: str) -> str:
    timing = GAIT_TIMINGS[key]
    fig_dir = workspace_subdir("figures/gait_timings")
    path = fig_dir / f"{key}.png"
    fig, ax = plt.subplots(figsize=(9, 2.8))
    for row, leg in enumerate(LEGS):
        start, end = timing.contact_windows()[leg]
        y = len(LEGS) - row - 1
        if start <= end:
            ax.broken_barh([(start, end - start)], (y - 0.35, 0.7), facecolors="#2f6f9f")
        else:
            ax.broken_barh([(start, 1.0 - start), (0.0, end)], (y - 0.35, 0.7), facecolors="#2f6f9f")
        ax.text(-0.04, y, leg, ha="right", va="center")
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(-0.8, len(LEGS) - 0.2)
    ax.set_xlabel("Normalized gait phase")
    ax.set_title(f"{timing.name} contact timing")
    ax.set_yticks([])
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return str(path)


def main() -> None:
    export_path = export_phase_matrices()
    generated = [_plot_one(key) for key in GAIT_TIMINGS]
    note = get_obsidian_vault_dir() / "06_Results" / "Gait_Timing_Figures.md"
    note.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now().isoformat(timespec="seconds")
    lines = [
        "---",
        "title: Gait Timing Figures",
        f"created: {now}",
        f"updated: {now}",
        "tags: [results, allgaits, gait-timing]",
        "source: scripts/plot_gait_timings.py",
        "status: draft",
        "---",
        "",
        "# Gait Timing Figures",
        "",
        "These are educational timing templates for [[Gait_Coupling_Matrices]] and [[CPG_Rhythm_Generation]].",
        "Strict reproduction still requires paper figure/table verification against [[AllGaits_2411_04787v1]].",
        "",
        f"Phase matrix JSON: `{export_path}`.",
        "",
    ]
    for path in generated:
        lines.append(f"- `{path}`")
    note.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(generated)} gait timing figures to {workspace_subdir('figures/gait_timings')}")


if __name__ == "__main__":
    main()
