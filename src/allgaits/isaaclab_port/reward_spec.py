"""Reward boundary specification for the future AllGaits-Go2 task."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class RewardTermSpec:
    name: str
    paper_boundary: str
    implemented: bool
    note: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


REWARD_SPEC: tuple[RewardTermSpec, ...] = (
    RewardTermSpec("linear_velocity_tracking", "paper reward family", False, "future command tracking term"),
    RewardTermSpec("lateral_velocity_penalty", "paper reward family", False, "future body-frame penalty"),
    RewardTermSpec("vertical_velocity_penalty", "paper reward family", False, "future base-motion penalty"),
    RewardTermSpec("angular_velocity_penalty", "paper reward family", False, "future base-rate penalty"),
    RewardTermSpec("power_penalty", "paper reward family", False, "requires torque/current proxy"),
    RewardTermSpec("style_reward", "not implemented", False, "no style reward or paper-result claim in this port skeleton"),
)


def reward_spec_payload() -> list[dict[str, object]]:
    return [item.to_dict() for item in REWARD_SPEC]


def any_reward_implemented() -> bool:
    return any(item.implemented for item in REWARD_SPEC)
