"""Small, engine-free model of three interaction rules from In her company.

Inputs stand in for an actor, a player and a simulation. All examples are
synthetic. This module does not infer a player's intentions from their motion.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from math import isfinite


class Phase(str, Enum):
    IDLE = "idle"
    REACHING = "reaching"
    CARRYING = "carrying"
    LOWERING = "lowering"


@dataclass(frozen=True)
class Frame:
    """One sample. A new reach is a one-frame event, not a latched request."""

    starts_reach: bool = False
    held: bool = False
    support: bool = False
    departing: bool = False
    withdrawn: bool = False
    grounded: bool = False


def advance(phase: Phase, frame: Frame) -> Phase:
    """Return the requested animation phase. Physics is supplied externally."""
    if phase is Phase.LOWERING:
        return Phase.IDLE if frame.grounded else Phase.LOWERING

    stop = frame.departing or frame.withdrawn
    if phase is Phase.IDLE:
        if frame.starts_reach and not stop:
            return Phase.REACHING
        return Phase.IDLE

    if phase is Phase.REACHING:
        if stop:
            return Phase.IDLE
        if frame.held and frame.support:
            return Phase.CARRYING
        return Phase.REACHING

    if phase is Phase.CARRYING:
        if stop or not frame.held or not frame.support:
            return Phase.LOWERING
        return Phase.CARRYING
    raise ValueError("Unrecognised interaction phase")


@dataclass
class Route:
    """New walking requests receive strictly increasing positive IDs."""

    last_request: int = 0
    moving: bool = False

    def request(self, request_id: int) -> bool:
        if request_id <= self.last_request:
            return False
        self.last_request = request_id
        self.moving = True
        return True

    def stop(self, request_id: int) -> bool:
        if request_id != self.last_request or not self.moving:
            return False
        self.moving = False
        return True


@dataclass(frozen=True)
class WaterReading:
    wave_cm: float
    level_cm: float

    def __post_init__(self) -> None:
        if not isfinite(self.wave_cm) or self.wave_cm < 0 or not isfinite(self.level_cm):
            raise ValueError("Wave amplitude must be nonnegative and readings finite")


@dataclass(frozen=True)
class Observation:
    waves_calmed: bool
    level_changed: bool
    black_motion: str | None
    cause: str = "unknown"


def observe_water(
    before: WaterReading,
    after: WaterReading | None,
    *,
    black_visible: bool = False,
    motion: str | None = None,
) -> Observation | None:
    """Compare two readings. A missing reading leaves the result unresolved."""
    if after is None:
        return None
    return Observation(
        waves_calmed=after.wave_cm < before.wave_cm,
        level_changed=not isclose_cm(before.level_cm, after.level_cm),
        black_motion=motion if black_visible else None,
    )


def isclose_cm(left: float, right: float) -> bool:
    """Tolerance for this synthetic example, in centimetres."""
    return abs(left - right) <= 1e-6
