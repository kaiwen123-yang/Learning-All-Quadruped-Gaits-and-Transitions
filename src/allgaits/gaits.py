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


@dataclass(frozen=True)
class GaitTiming:
    """Educational phase template for a quadruped gait.

    `phase_offsets` are normalized phases in [0, 1). They are used to construct
    the phase-bias matrix, where equilibrium satisfies theta_j - theta_i = phi_ij.
    """

    name: str
    phase_offsets: Mapping[str, float]
    duty_factor: float
    source: str = "AllGaits OpenReview PDF Fig. 4, page 3; contact timings require visual manual review"

    def contact_windows(self) -> dict[str, tuple[float, float]]:
        windows: dict[str, tuple[float, float]] = {}
        for leg in LEGS:
            start = self.phase_offsets[leg] % 1.0
            end = (start + self.duty_factor) % 1.0
            windows[leg] = (start, end)
        return windows


GAIT_TIMINGS: dict[str, GaitTiming] = {
    "walk": GaitTiming("Walk", {"FR": 0.50, "FL": 0.00, "HR": 0.25, "HL": 0.75}, 0.65),
    "amble": GaitTiming("Amble", {"FR": 0.50, "FL": 0.00, "HR": 0.70, "HL": 0.20}, 0.62),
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


def phase_bias_matrix(gait_name: str) -> np.ndarray:
    phases = phase_offsets(gait_name)
    phi = 2.0 * math.pi * (phases[None, :] - phases[:, None])
    return phi


def contact_timing_payload() -> dict[str, object]:
    return {
        "leg_order": list(LEGS),
        "note": "Phase timings transcribed from AllGaits Fig. 4 PDF text; strict reproduction should still visually verify the figure.",
        "gaits": {
            key: {
                "name": timing.name,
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
