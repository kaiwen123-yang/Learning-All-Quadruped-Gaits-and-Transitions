"""Gait timing templates and phase-bias matrix utilities."""

from __future__ import annotations

from dataclasses import dataclass
import json
import math
from pathlib import Path
from typing import Mapping

import numpy as np

from .paths import workspace_subdir


LEGS: tuple[str, str, str, str] = ("FR", "FL", "HR", "HL")
FIGURE3_VISUAL_LAYOUT: tuple[tuple[str, str], tuple[str, str]] = (("FR", "FL"), ("HR", "HL"))
FIGURE3_RAW_TIMINGS: dict[str, tuple[tuple[float, float], tuple[float, float]]] = {
    "walk": ((0.50, 0.00), (0.25, 0.75)),
    "amble": ((0.50, 0.00), (0.30, 0.80)),
    "trot": ((0.50, 0.00), (0.00, 0.50)),
    "pace": ((0.50, 0.00), (0.50, 0.00)),
    "bound": ((0.00, 0.00), (0.50, 0.50)),
    "pronk": ((0.00, 0.00), (0.00, 0.00)),
    "canter": ((0.70, 0.00), (0.00, 0.30)),
    "transverse_gallop": ((0.50, 0.60), (0.00, 0.10)),
    "rotary_gallop": ((0.60, 0.50), (0.00, 0.10)),
}


@dataclass(frozen=True)
class GaitTiming:
    """Educational phase template for a quadruped gait.

    `phase_offsets` are normalized phases in [0, 1). They are used to construct
    the phase-bias matrix, where equilibrium satisfies theta_j - theta_i = phi_ij.
    """

    name: str
    phase_offsets: Mapping[str, float]
    duty_factor: float
    source: str = "AllGaits Fig. 3 contact timing; local PDF missing from WORKSPACE_ROOT/papers in P1.1 audit"

    def contact_windows(self) -> dict[str, tuple[float, float]]:
        windows: dict[str, tuple[float, float]] = {}
        for leg in LEGS:
            start = self.phase_offsets[leg] % 1.0
            end = (start + self.duty_factor) % 1.0
            windows[leg] = (start, end)
        return windows


GAIT_TIMINGS: dict[str, GaitTiming] = {
    "walk": GaitTiming("Walk", {"FR": 0.50, "FL": 0.00, "HR": 0.25, "HL": 0.75}, 0.65),
    "amble": GaitTiming("Amble", {"FR": 0.50, "FL": 0.00, "HR": 0.30, "HL": 0.80}, 0.62),
    "trot": GaitTiming("Trot", {"FR": 0.50, "FL": 0.00, "HR": 0.00, "HL": 0.50}, 0.50),
    "pace": GaitTiming("Pace", {"FR": 0.50, "FL": 0.00, "HR": 0.50, "HL": 0.00}, 0.50),
    "bound": GaitTiming("Bound", {"FR": 0.00, "FL": 0.00, "HR": 0.50, "HL": 0.50}, 0.48),
    "pronk": GaitTiming("Pronk", {"FR": 0.00, "FL": 0.00, "HR": 0.00, "HL": 0.00}, 0.40),
    "canter": GaitTiming("Canter", {"FR": 0.70, "FL": 0.00, "HR": 0.00, "HL": 0.30}, 0.45),
    "transverse_gallop": GaitTiming(
        "Transverse Gallop", {"FR": 0.50, "FL": 0.60, "HR": 0.00, "HL": 0.10}, 0.35
    ),
    "rotary_gallop": GaitTiming(
        "Rotary Gallop", {"FR": 0.60, "FL": 0.50, "HR": 0.00, "HL": 0.10}, 0.35
    ),
}


def gait_names() -> list[str]:
    return list(GAIT_TIMINGS.keys())


def phase_offsets(gait_name: str) -> np.ndarray:
    timing = GAIT_TIMINGS[gait_name]
    return np.array([timing.phase_offsets[leg] % 1.0 for leg in LEGS], dtype=float)


def figure3_phase_vector(gait_name: str) -> np.ndarray:
    """Return Fig. 3 visual 2x2 timing mapped to [FR, FL, HR, HL]."""

    raw = FIGURE3_RAW_TIMINGS[gait_name]
    mapping = {
        FIGURE3_VISUAL_LAYOUT[0][0]: raw[0][0],
        FIGURE3_VISUAL_LAYOUT[0][1]: raw[0][1],
        FIGURE3_VISUAL_LAYOUT[1][0]: raw[1][0],
        FIGURE3_VISUAL_LAYOUT[1][1]: raw[1][1],
    }
    return np.array([mapping[leg] for leg in LEGS], dtype=float)


def phase_bias_matrix(gait_name: str) -> np.ndarray:
    phases = phase_offsets(gait_name)
    phi = 2.0 * math.pi * (phases[None, :] - phases[:, None])
    return phi


def contact_timing_payload() -> dict[str, object]:
    return {
        "leg_order": list(LEGS),
        "figure3_visual_layout": [list(row) for row in FIGURE3_VISUAL_LAYOUT],
        "phase_bias_formula": "phi_ij = 2*pi*(phase_j - phase_i), with phases ordered as [FR, FL, HR, HL]",
        "note": "Phase timings are the P1.1 Fig. 3 contact timing audit values; local PDF should be placed under WORKSPACE_ROOT/papers for direct future verification.",
        "gaits": {
            key: {
                "name": timing.name,
                "figure3_raw_2x2": FIGURE3_RAW_TIMINGS[key],
                "duty_factor": timing.duty_factor,
                "phase_offsets": {leg: timing.phase_offsets[leg] for leg in LEGS},
                "contact_windows": timing.contact_windows(),
                "phase_bias_matrix": phase_bias_matrix(key).round(8).tolist(),
                "source": timing.source,
            }
            for key, timing in GAIT_TIMINGS.items()
        },
    }


def export_phase_matrices(path: Path | None = None) -> Path:
    output = path or (workspace_subdir("results") / "gait_phase_matrices.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(contact_timing_payload(), indent=2), encoding="utf-8")
    return output
