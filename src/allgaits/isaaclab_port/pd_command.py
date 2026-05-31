"""PD command metadata for the AllGaits-Go2 engineering port."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Sequence

import numpy as np


@dataclass(frozen=True)
class PDCommandSpec:
    """Metadata-only PD tracking spec.

    The paper tracks IK-derived desired joint positions through PD torques.
    P6.2 records the formula and safe defaults, but normal tests do not send
    torques to Isaac Lab or any robot.
    """

    kp: float = 20.0
    kd: float = 0.5
    formula: str = "tau = Kp * (q_des - q) + Kd * (dq_des - dq)"
    sends_torque_commands: bool = False
    real_robot_control_allowed: bool = False
    torque_level_controller_validated: bool = False

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


DEFAULT_PD_COMMAND_SPEC = PDCommandSpec()


def preview_pd_torque(
    q_des: Sequence[float],
    q: Sequence[float],
    dq_des: Sequence[float] | None = None,
    dq: Sequence[float] | None = None,
    spec: PDCommandSpec = DEFAULT_PD_COMMAND_SPEC,
) -> np.ndarray:
    """Compute a local formula preview without sending torque anywhere."""

    q_des_arr = np.asarray(q_des, dtype=float)
    q_arr = np.asarray(q, dtype=float)
    if q_des_arr.shape != q_arr.shape:
        raise ValueError("q_des and q must have identical shapes")
    dq_des_arr = np.zeros_like(q_des_arr) if dq_des is None else np.asarray(dq_des, dtype=float)
    dq_arr = np.zeros_like(q_arr) if dq is None else np.asarray(dq, dtype=float)
    if dq_des_arr.shape != q_des_arr.shape or dq_arr.shape != q_des_arr.shape:
        raise ValueError("velocity arrays must match q_des shape")
    return spec.kp * (q_des_arr - q_arr) + spec.kd * (dq_des_arr - dq_arr)
