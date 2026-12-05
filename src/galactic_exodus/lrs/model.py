from __future__ import annotations

from dataclasses import dataclass, field
import json
from typing import Callable, TypeAlias

WIDTH = 8
HEIGHT = 8
DEFAULT_SEED = 42
DEFAULT_RESOURCE_COUNT = 3
DEFAULT_RIFT_DENSITY = 0.10
DEFAULT_INITIAL_FUEL = 16
DEFAULT_BASE_SUPPLY = 8
DEFAULT_RESOURCE_SUPPLY = 5
TOTAL_UNDIRECTED_EDGES = WIDTH * (HEIGHT - 1) + HEIGHT * (WIDTH - 1)

SPECIAL_S = (1, 1)
SPECIAL_H = (8, 8)
CENTRAL_B_CANDIDATES = [(4, 4), (5, 4), (4, 5), (5, 5)]
TERRAIN_SYMBOLS = [".", "N", "A", "@"]
TERRAIN_WEIGHTS = [0.60, 0.20, 0.12, 0.08]
TERRAIN_COSTS = {
    ".": 1,
    "N": 2,
    "A": 3,
    "@": 2,
    "B": 1,
    "R": 1,
    "S": 0,
    "H": 1,
}

Position: TypeAlias = tuple[int, int]
Cells: TypeAlias = dict[Position, str]
Edge: TypeAlias = tuple[Position, Position]
CostFunction: TypeAlias = Callable[[str], int]


@dataclass(frozen=True)
class GalacticMap:
    seed: int
    resource_count: int
    rift_density: float
    b_position: Position
    r_positions: list[Position]
    rift_edges: tuple[Edge, ...]
    cells: Cells


@dataclass(frozen=True)
class PathResult:
    cost: int
    steps: int


def validate_resource_count(resource_count: int) -> None:
    available_cells = WIDTH * HEIGHT - 2 - len(CENTRAL_B_CANDIDATES)
    if resource_count < 0:
        raise ValueError("resource-count must be non-negative")
    if resource_count > available_cells:
        raise ValueError(f"resource-count must be at most {available_cells}")


def validate_rift_density(rift_density: float) -> None:
    if not 0.0 <= rift_density <= 1.0:
        raise ValueError("rift-density must be between 0.0 and 1.0")


def validate_non_negative(name: str, value: int) -> None:
    if value < 0:
        raise ValueError(f"{name} must be non-negative")


SCHEMA_VERSION = 3
MAX_GENERATION_ATTEMPTS = 100
MIN_INT64 = -(2**63)
MAX_INT64 = 2**63 - 1

GAME_STATUS_IN_PROGRESS = "IN_PROGRESS"
GAME_STATUS_WON = "WON"
GAME_STATUS_LOST_FUEL = "LOST_FUEL"

OUTCOME_MOVED = "MOVED"
OUTCOME_BLOCKED_UNKNOWN_RIFT = "BLOCKED_UNKNOWN_RIFT"
OUTCOME_REJECTED_KNOWN_RIFT = "REJECTED_KNOWN_RIFT"
OUTCOME_REJECTED_INSUFFICIENT_FUEL = "REJECTED_INSUFFICIENT_FUEL"
OUTCOME_INVALID_COMMAND = "INVALID_COMMAND"
OUTCOME_OUT_OF_BOUNDS = "OUT_OF_BOUNDS"

FINAL_OUTCOME_WON = "WON"
FINAL_OUTCOME_LOST_FUEL = "LOST_FUEL"
FINAL_OUTCOME_ABORTED_TURN_LIMIT = "ABORTED_TURN_LIMIT"
FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION = "ABORTED_NO_POLICY_ACTION"

ROUTE_OPEN = "OPEN"
ROUTE_RIFT = "RIFT"

RESOURCE_CELL = "R"
BASE_CELL = "B"
HOME_CELL = "H"

SUPPLY_RESULT_NONE = "NONE"
SUPPLY_RESULT_BASE_REFUELED = "BASE_REFUELED"
SUPPLY_RESULT_BASE_ALREADY_FULL = "BASE_ALREADY_FULL"
SUPPLY_RESULT_RESOURCE_REFUELED = "RESOURCE_REFUELED"
SUPPLY_RESULT_RESOURCE_ALREADY_FULL = "RESOURCE_ALREADY_FULL"
SUPPLY_RESULT_RESOURCE_ALREADY_USED = "RESOURCE_ALREADY_USED"

COMMAND_DELTAS: dict[str, tuple[int, int]] = {
    "N": (0, 1),
    "E": (1, 0),
    "S": (0, -1),
    "W": (-1, 0),
}

VALID_CELL_SYMBOLS = frozenset({".", "N", "A", "@", BASE_CELL, RESOURCE_CELL, "S", HOME_CELL})

CandidateGenerator = Callable[[int, int, float], GalacticMap]
ReachabilityPredicate = Callable[[GalacticMap], bool]


@dataclass(frozen=True)
class GameSettings:
    width: int = WIDTH
    height: int = HEIGHT
    start_position: Position = SPECIAL_S
    goal_position: Position = SPECIAL_H
    rift_density: float = DEFAULT_RIFT_DENSITY
    initial_fuel: int = DEFAULT_INITIAL_FUEL
    max_fuel: int = DEFAULT_INITIAL_FUEL
    resource_count: int = DEFAULT_RESOURCE_COUNT
    resource_supply: int = DEFAULT_RESOURCE_SUPPLY

    def validate(self) -> None:
        if self.width != WIDTH or self.height != HEIGHT:
            raise ValueError("only the fixed 8x8 board is supported")
        if self.start_position != SPECIAL_S:
            raise ValueError("start_position must be (1, 1)")
        if self.goal_position != SPECIAL_H:
            raise ValueError("goal_position must be (8, 8)")
        validate_rift_density(self.rift_density)
        validate_non_negative("initial-fuel", self.initial_fuel)
        validate_non_negative("max-fuel", self.max_fuel)
        validate_non_negative("resource-supply", self.resource_supply)
        validate_resource_count(self.resource_count)
        if self.initial_fuel > self.max_fuel:
            raise ValueError("initial-fuel must be less than or equal to max-fuel")


DEFAULT_SETTINGS = GameSettings()


@dataclass(frozen=True)
class ActualMap:
    cells: Cells
    rift_edges: tuple[Edge, ...]
    base_position: Position
    resource_positions: tuple[Position, ...]


@dataclass(frozen=True)
class SupplySource:
    kind: str
    position: Position

    def to_dict(self) -> dict[str, object]:
        return {
            "kind": self.kind,
            "position": position_to_dict(self.position),
        }


@dataclass(frozen=True)
class DiscoveredCell:
    position: Position
    symbol: str

    def to_dict(self) -> dict[str, object]:
        return {
            "position": position_to_dict(self.position),
            "symbol": self.symbol,
        }


@dataclass
class GameState:
    settings: GameSettings
    actual_map: ActualMap
    known_cells: dict[Position, str]
    visited_cells: set[Position]
    known_routes: dict[Edge, str]
    player_position: Position
    remaining_fuel: int
    used_resource_positions: set[Position]
    base_visit_count: int
    base_refuel_count: int
    resource_visit_count: int
    resource_refuel_count: int
    last_supply_source: SupplySource | None
    turn_count: int
    game_status: str
    requested_seed: int
    effective_seed: int
    reroll_count: int
    rift_attempt_count: int = 0
    invalid_or_rejected_action_count: int = 0
    path: list[Position] = field(default_factory=list)


@dataclass(frozen=True)
class GenerationErrorInfo:
    kind: str
    requested_seed: int
    attempts: int
    last_candidate_seed: int | None
    reason: str
    message: str

    def to_dict(self) -> dict[str, object]:
        return {
            "kind": self.kind,
            "requested_seed": self.requested_seed,
            "attempts": self.attempts,
            "last_candidate_seed": self.last_candidate_seed,
            "reason": self.reason,
            "message": self.message,
        }


@dataclass(frozen=True)
class TurnEvent:
    turn: int
    command: str
    outcome: str
    from_position: Position
    attempted_position: Position | None
    to_position: Position
    fuel_before: int
    fuel_spent: int
    fuel_after: int
    required_fuel: int | None
    discovered_cells: tuple[DiscoveredCell, ...]
    discovered_rift: bool
    supply_result: str
    supply_source: SupplySource | None
    fuel_before_supply: int | None
    fuel_after_supply: int | None
    supply_amount: int
    status_after: str

    def to_dict(self) -> dict[str, object]:
        return {
            "turn": self.turn,
            "command": self.command,
            "outcome": self.outcome,
            "from_position": position_to_dict(self.from_position),
            "attempted_position": optional_position_to_dict(self.attempted_position),
            "to_position": position_to_dict(self.to_position),
            "fuel_before": self.fuel_before,
            "fuel_spent": self.fuel_spent,
            "fuel_after": self.fuel_after,
            "required_fuel": self.required_fuel,
            "discovered_cells": [cell.to_dict() for cell in self.discovered_cells],
            "discovered_rift": self.discovered_rift,
            "supply_result": self.supply_result,
            "supply_source": optional_supply_source_to_dict(self.supply_source),
            "fuel_before_supply": self.fuel_before_supply,
            "fuel_after_supply": self.fuel_after_supply,
            "supply_amount": self.supply_amount,
            "status_after": self.status_after,
        }


@dataclass(frozen=True)
class FinalSummary:
    outcome: str
    turn_count: int
    remaining_fuel: int
    max_fuel: int
    used_resource_positions: tuple[Position, ...]
    base_visit_count: int
    base_refuel_count: int
    resource_visit_count: int
    resource_refuel_count: int
    last_supply_source: SupplySource | None
    rift_attempts: int
    invalid_or_rejected_actions: int
    path: tuple[Position, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "outcome": self.outcome,
            "turn_count": self.turn_count,
            "remaining_fuel": self.remaining_fuel,
            "max_fuel": self.max_fuel,
            "used_resource_positions": positions_to_sorted_dicts(set(self.used_resource_positions)),
            "base_visit_count": self.base_visit_count,
            "base_refuel_count": self.base_refuel_count,
            "resource_visit_count": self.resource_visit_count,
            "resource_refuel_count": self.resource_refuel_count,
            "last_supply_source": optional_supply_source_to_dict(self.last_supply_source),
            "rift_attempts": self.rift_attempts,
            "invalid_or_rejected_actions": self.invalid_or_rejected_actions,
            "path": [position_to_dict(position) for position in self.path],
        }


@dataclass(frozen=True)
class SupplyResolution:
    result: str
    source: SupplySource | None
    fuel_before_supply: int | None
    fuel_after_supply: int | None
    supply_amount: int


@dataclass(frozen=True)
class GameLog:
    schema_version: int
    settings: GameSettings
    requested_seed: int
    effective_seed: int | None
    reroll_count: int | None
    initial_state: dict[str, object] | None
    events: tuple[TurnEvent, ...]
    final_summary: FinalSummary | None
    generation_error: GenerationErrorInfo | None

    def to_dict(self) -> dict[str, object]:
        return {
            "schema_version": self.schema_version,
            "settings": settings_to_dict(self.settings),
            "requested_seed": self.requested_seed,
            "effective_seed": self.effective_seed,
            "reroll_count": self.reroll_count,
            "initial_state": self.initial_state,
            "events": [event.to_dict() for event in self.events],
            "final_summary": None if self.final_summary is None else self.final_summary.to_dict(),
            "generation_error": None if self.generation_error is None else self.generation_error.to_dict(),
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=True, separators=(",", ":"))


class GenerationError(ValueError):
    def __init__(
        self,
        *,
        requested_seed: int,
        attempts: int,
        last_candidate_seed: int | None,
        reason: str,
        message: str,
    ):
        super().__init__(message)
        self.requested_seed = requested_seed
        self.attempts = attempts
        self.last_candidate_seed = last_candidate_seed
        self.reason = reason

    def to_info(self) -> GenerationErrorInfo:
        return GenerationErrorInfo(
            kind="GENERATION_ERROR",
            requested_seed=self.requested_seed,
            attempts=self.attempts,
            last_candidate_seed=self.last_candidate_seed,
            reason=self.reason,
            message=str(self),
        )



def settings_to_dict(settings: GameSettings) -> dict[str, object]:
    return {
        "width": settings.width,
        "height": settings.height,
        "start_position": position_to_dict(settings.start_position),
        "goal_position": position_to_dict(settings.goal_position),
        "rift_density": settings.rift_density,
        "initial_fuel": settings.initial_fuel,
        "max_fuel": settings.max_fuel,
        "resource_count": settings.resource_count,
        "resource_supply": settings.resource_supply,
    }


def actual_map_to_dict(actual_map: ActualMap) -> dict[str, object]:
    return {
        "cells": cells_to_sorted_rows(actual_map.cells),
        "rift_edges": [
            edge_to_dict(edge)
            for edge in sorted(actual_map.rift_edges)
        ],
        "base_position": position_to_dict(actual_map.base_position),
        "resource_positions": [position_to_dict(position) for position in sorted(actual_map.resource_positions)],
    }


def known_cells_to_dict(known_cells: dict[Position, str]) -> list[dict[str, object]]:
    return [
        {
            "position": position_to_dict(position),
            "symbol": known_cells[position],
        }
        for position in sorted(known_cells)
    ]


def known_routes_to_dict(known_routes: dict[Edge, str]) -> list[dict[str, object]]:
    return [
        {
            "edge": edge_to_dict(edge),
            "state": known_routes[edge],
        }
        for edge in sorted(known_routes)
    ]


def cells_to_sorted_rows(cells: Cells) -> list[dict[str, object]]:
    return [
        {
            "position": position_to_dict(position),
            "symbol": cells[position],
        }
        for position in sorted(cells)
    ]


def positions_to_sorted_dicts(positions: set[Position]) -> list[dict[str, int]]:
    return [position_to_dict(position) for position in sorted(positions)]


def position_to_dict(position: Position) -> dict[str, int]:
    return {
        "x": position[0],
        "y": position[1],
    }


def optional_position_to_dict(position: Position | None) -> dict[str, int] | None:
    if position is None:
        return None
    return position_to_dict(position)


def optional_supply_source_to_dict(source: SupplySource | None) -> dict[str, object] | None:
    if source is None:
        return None
    return source.to_dict()


def edge_to_dict(edge: Edge) -> dict[str, object]:
    return {
        "from": position_to_dict(edge[0]),
        "to": position_to_dict(edge[1]),
    }
