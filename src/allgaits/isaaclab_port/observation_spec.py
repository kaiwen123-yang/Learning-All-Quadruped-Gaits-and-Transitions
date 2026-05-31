"""Observation specification for a future AllGaits-Go2 Isaac Lab task."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class ObservationItem:
    name: str
    shape: tuple[int, ...]
    source: str
    implemented: bool
    note: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


OBSERVATION_SPEC: tuple[ObservationItem, ...] = (
    ObservationItem("velocity_command", (3,), "command generator", False, "future Isaac Lab command input"),
    ObservationItem("body_orientation", (4,), "Isaac Lab articulation state", False, "quaternion or projected gravity"),
    ObservationItem("base_linear_velocity", (3,), "Isaac Lab articulation state", False, "body-frame preferred"),
    ObservationItem("base_angular_velocity", (3,), "Isaac Lab articulation state", False, "body-frame preferred"),
    ObservationItem("joint_positions", (12,), "Go2 articulation joints", False, "explicit Go2 control joint order"),
    ObservationItem("joint_velocities", (12,), "Go2 articulation joints", False, "explicit Go2 control joint order"),
    ObservationItem("foot_contact_booleans", (4,), "future contact sensors", False, "AllGaits leg order"),
    ObservationItem("last_action", (8,), "policy action cache", True, "a=[mu, omega] in R^8"),
    ObservationItem("cpg_r", (4,), "CPG dry-run bridge", True, "AllGaits leg order"),
    ObservationItem("cpg_r_dot", (4,), "CPG dry-run bridge", True, "AllGaits leg order"),
    ObservationItem("cpg_theta", (4,), "CPG dry-run bridge", True, "AllGaits leg order"),
    ObservationItem("cpg_theta_dot", (4,), "CPG dry-run bridge", False, "future explicit derivative export"),
)


def observation_spec_payload() -> list[dict[str, object]]:
    return [item.to_dict() for item in OBSERVATION_SPEC]


def dry_run_observation_names() -> tuple[str, ...]:
    return tuple(item.name for item in OBSERVATION_SPEC if item.implemented)
