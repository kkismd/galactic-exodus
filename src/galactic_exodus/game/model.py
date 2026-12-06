from dataclasses import dataclass
from typing import Any, Mapping

from galactic_exodus.lrs.model import GameState
from galactic_exodus.srs.model import Position, SrsGameState, SrsTurnEvent


@dataclass(slots=True)
class IntegratedGameState:
    lrs_state: GameState
    srs_state: SrsGameState


@dataclass(frozen=True, slots=True)
class GameEvent:
    kind: str
    payload: Mapping[str, Any]


@dataclass(frozen=True, slots=True)
class IntegratedCommandResult:
    accepted: bool
    command_type: str
    reason: str | None
    events: tuple[GameEvent | SrsTurnEvent, ...]
    lrs_before: tuple[int, int]
    lrs_after: tuple[int, int]
    srs_before: Position
    srs_after: Position

    @property
    def changed_lrs_position(self) -> bool:
        return self.lrs_before != self.lrs_after

    @property
    def changed_srs_position(self) -> bool:
        return self.srs_before != self.srs_after
