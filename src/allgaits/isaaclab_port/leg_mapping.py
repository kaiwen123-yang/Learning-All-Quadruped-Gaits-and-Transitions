"""Leg-name mapping between AllGaits and Unitree Go2 conventions."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import TypeVar


ALLGAITS_LEG_ORDER: tuple[str, str, str, str] = ("FR", "FL", "HR", "HL")
GO2_LEG_ORDER: tuple[str, str, str, str] = ("FR", "FL", "RR", "RL")
ALLGAITS_TO_GO2_LEG_MAP: dict[str, str] = {
    "FR": "FR",
    "FL": "FL",
    "HR": "RR",
    "HL": "RL",
}
GO2_TO_ALLGAITS_LEG_MAP: dict[str, str] = {value: key for key, value in ALLGAITS_TO_GO2_LEG_MAP.items()}

T = TypeVar("T")


def validate_leg_mapping(mapping: Mapping[str, str] = ALLGAITS_TO_GO2_LEG_MAP) -> None:
    """Fail closed if the leg mapping is incomplete or ambiguous."""

    if tuple(mapping.keys()) != ALLGAITS_LEG_ORDER:
        raise ValueError(f"mapping keys must be ordered as {ALLGAITS_LEG_ORDER}")
    values = tuple(mapping.values())
    if values != GO2_LEG_ORDER:
        raise ValueError(f"mapping values must be ordered as {GO2_LEG_ORDER}")
    if len(set(values)) != len(values):
        raise ValueError("mapping values must be unique")


def to_go2_leg(allgaits_leg: str) -> str:
    validate_leg_mapping()
    try:
        return ALLGAITS_TO_GO2_LEG_MAP[allgaits_leg]
    except KeyError as exc:
        raise ValueError(f"unknown AllGaits leg: {allgaits_leg}") from exc


def to_allgaits_leg(go2_leg: str) -> str:
    validate_leg_mapping()
    try:
        return GO2_TO_ALLGAITS_LEG_MAP[go2_leg]
    except KeyError as exc:
        raise ValueError(f"unknown Go2 leg: {go2_leg}") from exc


def remap_allgaits_leg_values_to_go2(values: Sequence[T]) -> dict[str, T]:
    """Return values keyed by Go2 leg names from AllGaits-ordered values."""

    validate_leg_mapping()
    if len(values) != len(ALLGAITS_LEG_ORDER):
        raise ValueError("values must contain one entry per AllGaits leg")
    return {to_go2_leg(leg): values[index] for index, leg in enumerate(ALLGAITS_LEG_ORDER)}


def remap_go2_leg_values_to_allgaits(values: Mapping[str, T]) -> tuple[T, T, T, T]:
    """Return Go2 keyed values in AllGaits order."""

    validate_leg_mapping()
    missing = [leg for leg in GO2_LEG_ORDER if leg not in values]
    if missing:
        raise ValueError(f"missing Go2 leg values: {missing}")
    return tuple(values[to_go2_leg(leg)] for leg in ALLGAITS_LEG_ORDER)  # type: ignore[return-value]
