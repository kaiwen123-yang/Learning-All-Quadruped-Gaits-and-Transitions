#!/usr/bin/env python3
"""Audit Fig. 3 gait timings and phase-bias matrices."""

from __future__ import annotations

from datetime import datetime
import json
import math
from pathlib import Path
import sys

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.gaits import (  # noqa: E402
    FIGURE3_RAW_TIMINGS,
    FIGURE3_VISUAL_LAYOUT,
    GAIT_TIMINGS,
    LEGS,
    figure3_phase_vector,
    phase_bias_matrix,
    phase_offsets,
)
from allgaits.paths import get_workspace_root, workspace_subdir  # noqa: E402


def _wrap_to_pi(values: np.ndarray) -> np.ndarray:
    return (values + math.pi) % (2.0 * math.pi) - math.pi


def _matrix_rows(matrix: np.ndarray) -> list[str]:
    return ["[" + ", ".join(f"{value: .6f}" for value in row) + "]" for row in matrix]


def main() -> int:
    workspace_root = get_workspace_root()
    json_path = workspace_root / "results" / "gait_phase_matrices.json"
    report_path = workspace_subdir("reports") / "figure3_timing_audit_report.md"
    audit_json_path = workspace_subdir("results") / "gait_matrix_audit.json"
    log_path = workspace_subdir("logs") / "gait_matrix_audit.log"

    issues: list[str] = []
    exported = None
    if json_path.exists():
        exported = json.loads(json_path.read_text(encoding="utf-8"))
    else:
        issues.append(f"Missing exported phase matrix JSON: {json_path}")

    audit: dict[str, object] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "leg_order": list(LEGS),
        "figure3_visual_layout": [list(row) for row in FIGURE3_VISUAL_LAYOUT],
        "phase_bias_formula": "phi_ij = 2*pi*(phase_j - phase_i)",
        "json_path": str(json_path),
        "gaits": {},
        "issues": issues,
    }

    report_lines = [
        "# Figure 3 Timing Audit Report",
        "",
        f"Generated: {audit['generated']}",
        "",
        f"Workspace JSON: `{json_path}`",
        "",
        "## Convention",
        "",
        f"- LEG_ORDER: `{list(LEGS)}`",
        f"- Fig. 3 visual 2x2 layout mapped as `{FIGURE3_VISUAL_LAYOUT}`.",
        "- Phase timing unit: single gait cycle fraction.",
        "- Phase bias unit: radians.",
        "- Formula: `phi_ij = 2*pi*(phase_j - phase_i)`.",
        "- Eq. 2 sign: `sin(theta_j - theta_i - phi_ij)` is zero when `theta_j - theta_i = phi_ij`.",
        "",
    ]

    for gait_name, timing in GAIT_TIMINGS.items():
        phases = phase_offsets(gait_name)
        raw_vector = figure3_phase_vector(gait_name)
        phi = phase_bias_matrix(gait_name)
        phi_cycles = phi / (2.0 * math.pi)
        diagonal_ok = bool(np.allclose(np.diag(phi), 0.0))
        finite_ok = bool(np.isfinite(phi).all() and np.isfinite(phases).all())
        antisymmetry_ok = bool(np.allclose(_wrap_to_pi(phi + phi.T), 0.0))
        raw_match_ok = bool(np.allclose(phases, raw_vector))

        json_match_ok = None
        if exported is not None:
            payload = exported.get("gaits", {}).get(gait_name)
            if payload is None:
                json_match_ok = False
                issues.append(f"{gait_name}: missing from exported JSON")
            else:
                exported_phases = np.array([payload["phase_offsets"][leg] for leg in LEGS], dtype=float)
                exported_phi = np.array(payload["phase_bias_matrix"], dtype=float)
                json_match_ok = bool(
                    np.allclose(exported_phases, phases)
                    and exported_phi.shape == (4, 4)
                    and np.allclose(exported_phi, phi, atol=1e-7)
                )
                if not json_match_ok:
                    issues.append(f"{gait_name}: exported JSON differs from src/allgaits/gaits.py")

        audit["gaits"][gait_name] = {
            "name": timing.name,
            "raw_timing_2x2": FIGURE3_RAW_TIMINGS[gait_name],
            "phase_vector_fr_fl_hr_hl": phases.tolist(),
            "phi_over_2pi": phi_cycles.tolist(),
            "phi_radians": phi.tolist(),
            "diagonal_ok": diagonal_ok,
            "finite_ok": finite_ok,
            "modulo_antisymmetry_ok": antisymmetry_ok,
            "raw_mapping_match_ok": raw_match_ok,
            "json_match_ok": json_match_ok,
        }

        report_lines.extend(
            [
                f"## {timing.name}",
                "",
                f"- Raw Fig. 3 2x2 timing: `{FIGURE3_RAW_TIMINGS[gait_name]}`",
                f"- Phase vector [FR, FL, HR, HL]: `{phases.round(6).tolist()}`",
                f"- Diagonal check: `{diagonal_ok}`",
                f"- Finite check: `{finite_ok}`",
                f"- Modulo antisymmetry check: `{antisymmetry_ok}`",
                f"- JSON match check: `{json_match_ok}`",
                "",
                "Phi / 2pi:",
                "",
                "```text",
                *_matrix_rows(phi_cycles),
                "```",
                "",
                "Phi radians:",
                "",
                "```text",
                *_matrix_rows(phi),
                "```",
                "",
            ]
        )

    if issues:
        report_lines.extend(["## Issues", "", *[f"- {issue}" for issue in issues], ""])
    else:
        report_lines.extend(["## Issues", "", "- No inconsistencies detected.", ""])

    audit["issues"] = issues
    audit_json_path.write_text(json.dumps(audit, indent=2), encoding="utf-8")
    report_path.write_text("\n".join(report_lines), encoding="utf-8")
    log_path.write_text(
        "\n".join(
            [
                f"generated={audit['generated']}",
                f"json_path={json_path}",
                f"report_path={report_path}",
                f"audit_json_path={audit_json_path}",
                f"issues={len(issues)}",
                *issues,
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"Audit report: {report_path}")
    print(f"Audit JSON: {audit_json_path}")
    print(f"Audit log: {log_path}")
    if issues:
        print("Inconsistencies detected; see report for minimal fix suggestions.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
