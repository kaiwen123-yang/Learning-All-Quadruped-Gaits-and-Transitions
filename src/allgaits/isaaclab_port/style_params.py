"""Pattern-formation style parameters for dry-run validation."""

from __future__ import annotations

from dataclasses import dataclass

from allgaits.pattern_formation import PatternFormationConfig


@dataclass(frozen=True)
class StyleRange:
    minimum: float
    maximum: float
    source: str


@dataclass(frozen=True)
class StyleParams:
    h: float = 0.28
    xoff: float = 0.0
    gc: float = 0.08
    gp: float = 0.01
    dstep: float = 0.08

    def to_pattern_config(self) -> PatternFormationConfig:
        return PatternFormationConfig(h=self.h, xoff=self.xoff, gc=self.gc, gp=self.gp, dstep=self.dstep)


PAPER_STYLE_RANGES: dict[str, StyleRange] = {
    "h": StyleRange(0.18, 0.35, "paper training range"),
    "xoff": StyleRange(-0.08, 0.03, "paper training range"),
    "gc": StyleRange(0.02, 0.12, "paper training range"),
    "gp": StyleRange(0.0, 0.015, "paper training range"),
    "dstep": StyleRange(0.04, 0.10, "engineering dry-run parameter; not directly specified by paper"),
}

SAFE_DRYRUN_STYLE = StyleParams()


def validate_style_params(style: StyleParams, ranges: dict[str, StyleRange] = PAPER_STYLE_RANGES) -> None:
    for field_name, range_ in ranges.items():
        value = getattr(style, field_name)
        if value < range_.minimum or value > range_.maximum:
            raise ValueError(f"{field_name}={value} outside [{range_.minimum}, {range_.maximum}]")
