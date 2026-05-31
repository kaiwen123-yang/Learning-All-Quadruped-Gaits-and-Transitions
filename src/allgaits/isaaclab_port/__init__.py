"""Pure Python scaffolding for the Isaac Lab Go2 engineering port."""

from .action_interface import ActionSpec, split_action, validate_action
from .leg_mapping import ALLGAITS_TO_GO2_LEG_MAP, ALLGAITS_LEG_ORDER, GO2_LEG_ORDER

__all__ = [
    "ActionSpec",
    "ALLGAITS_LEG_ORDER",
    "ALLGAITS_TO_GO2_LEG_MAP",
    "GO2_LEG_ORDER",
    "split_action",
    "validate_action",
]
