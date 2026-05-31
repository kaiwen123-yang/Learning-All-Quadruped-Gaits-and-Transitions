"""Joint order constants and fail-closed remapping helpers for Go2."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Sequence

from .leg_mapping import ALLGAITS_LEG_ORDER, ALLGAITS_TO_GO2_LEG_MAP


ALLGAITS_INTERNAL_JOINT_ORDER: tuple[str, ...] = tuple(
    f"{leg}_{joint}" for leg in ALLGAITS_LEG_ORDER for joint in ("hip", "thigh", "calf")
)

GO2_CONTROL_JOINT_ORDER: tuple[str, ...] = (
    "FR_hip_joint",
    "FR_thigh_joint",
    "FR_calf_joint",
    "FL_hip_joint",
    "FL_thigh_joint",
    "FL_calf_joint",
    "RR_hip_joint",
    "RR_thigh_joint",
    "RR_calf_joint",
    "RL_hip_joint",
    "RL_thigh_joint",
    "RL_calf_joint",
)

GO2_NORMALIZED_URDF_MOVABLE_JOINT_ORDER: tuple[str, ...] = (
    "FL_hip_joint",
    "FL_thigh_joint",
    "FL_calf_joint",
    "FR_hip_joint",
    "FR_thigh_joint",
    "FR_calf_joint",
    "RL_hip_joint",
    "RL_thigh_joint",
    "RL_calf_joint",
    "RR_hip_joint",
    "RR_thigh_joint",
    "RR_calf_joint",
)

CONTROL_TO_NORMALIZED_URDF_INDICES: tuple[int, ...] = (3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8)
NORMALIZED_URDF_TO_CONTROL_INDICES: tuple[int, ...] = CONTROL_TO_NORMALIZED_URDF_INDICES


def internal_to_urdf_joint_names(
    internal_order: Sequence[str] = ALLGAITS_INTERNAL_JOINT_ORDER,
) -> tuple[str, ...]:
    """Map AllGaits semantic joint names to Go2 control joint names."""

    names: list[str] = []
    for name in internal_order:
        try:
            leg, joint = name.split("_", 1)
            go2_leg = ALLGAITS_TO_GO2_LEG_MAP[leg]
        except (ValueError, KeyError) as exc:
            raise ValueError(f"invalid AllGaits joint name: {name}") from exc
        if joint not in {"hip", "thigh", "calf"}:
            raise ValueError(f"invalid joint type in {name}")
        names.append(f"{go2_leg}_{joint}_joint")
    return tuple(names)


def index_remap(source_order: Sequence[str], target_order: Sequence[str]) -> tuple[int, ...]:
    """Return indices that select target-order vectors into source order."""

    missing = [name for name in source_order if name not in target_order]
    if missing:
        raise ValueError(f"target order is missing joints: {missing}")
    duplicates = [name for name in target_order if target_order.count(name) > 1]
    if duplicates:
        raise ValueError(f"target order has duplicate joints: {sorted(set(duplicates))}")
    return tuple(target_order.index(name) for name in source_order)


def validate_go2_joint_order(joint_names: Sequence[str]) -> None:
    """Validate that a runtime Go2 articulation exposes exactly the 12 movable joints."""

    missing = [name for name in GO2_CONTROL_JOINT_ORDER if name not in joint_names]
    if missing:
        raise ValueError(f"missing Go2 joints: {missing}")
    extra = [name for name in joint_names if name not in GO2_CONTROL_JOINT_ORDER]
    if extra:
        raise ValueError(f"unexpected Go2 joints: {extra}")
    if len(joint_names) != len(set(joint_names)):
        raise ValueError("joint names must be unique")


def reorder_values(values: Sequence[float], indices: Sequence[int]) -> tuple[float, ...]:
    if len(values) != len(indices):
        raise ValueError("values and indices must have the same length")
    return tuple(values[index] for index in indices)


def validate_current_go2_audit_report(report_path: Path) -> None:
    """Validate the current Go2 audit report if it is available."""

    if not report_path.exists():
        return
    payload = json.loads(report_path.read_text(encoding="utf-8"))
    movable_joint_names = payload.get("movable_joint_names")
    if not isinstance(movable_joint_names, list):
        raise ValueError("Go2 audit report does not contain movable_joint_names")
    missing = [name for name in GO2_CONTROL_JOINT_ORDER if name not in movable_joint_names]
    if missing:
        raise ValueError(f"Go2 audit report is missing expected joints: {missing}")
