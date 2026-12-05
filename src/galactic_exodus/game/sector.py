"""Translate actual LRS topology into a newly generated SRS sector."""

from __future__ import annotations

from dataclasses import replace

from galactic_exodus.lrs import engine as lrs_engine
from galactic_exodus.lrs.model import COMMAND_DELTAS, GameState, Position as LrsPosition
from galactic_exodus.lrs.topology import normalize_edge
from galactic_exodus.srs import engine as srs_engine, generate as srs_generate
from galactic_exodus.srs.contracts import SrsContracts
from galactic_exodus.srs.model import Direction, Position, SectorDescriptor, SectorType, SrsGameState


_DIRECTIONS = {direction.value: direction for direction in Direction}


def sector_descriptor(
    state: GameState,
    position: LrsPosition,
    entry_direction: str | None = None,
) -> SectorDescriptor:
    """Describe a sector using actual, rather than player-known, topology."""
    allowed: set[Direction] = set()
    board: set[Direction] = set()
    rifts: set[Direction] = set()
    for name, direction in _DIRECTIONS.items():
        neighbor = lrs_engine.move_position(position, COMMAND_DELTAS[name])
        if not lrs_engine.is_inside_board(neighbor):
            board.add(direction)
        elif lrs_engine.is_rift_edge(state, normalize_edge(position, neighbor)):
            rifts.add(direction)
        else:
            allowed.add(direction)

    mapping = {
        ".": SectorType.RIFT if rifts else SectorType.NORMAL,
        "S": SectorType.NORMAL,
        "H": SectorType.NORMAL,
        "B": SectorType.BASE,
        "R": SectorType.RESOURCE,
        "N": SectorType.NEBULA,
        "A": SectorType.ASTEROID,
        "@": SectorType.GRAVITY,
    }
    return SectorDescriptor(
        sector_id=f"lrs-{position[0]}-{position[1]}",
        sector_type=mapping[state.actual_map.cells[position]],
        sector_seed=state.effective_seed,
        spawn_position=(Position(0, 0) if entry_direction is None
                        else srs_generate.EDGE_POSITIONS[_DIRECTIONS[entry_direction]]),
        allowed_exit_edges=frozenset(allowed),
        board_edge_directions=frozenset(board),
        rift_blocked_edges=frozenset(rifts),
    )


def create_srs_for_sector(
    state: GameState,
    position: LrsPosition,
    entry_direction: str | None = None,
    source: SrsGameState | None = None,
    *,
    contracts: SrsContracts,
) -> SrsGameState:
    """Generate and observe a sector, carrying the existing ship state if any."""
    descriptor = sector_descriptor(state, position, entry_direction)
    generated = srs_generate.create_sector(descriptor, contracts=contracts)
    generated = srs_engine.reveal_observation(
        generated, center=descriptor.spawn_position, contracts=contracts,
    )
    if source is None:
        return replace(generated, fuel=16, max_fuel=16)
    return replace(
        generated, fuel=source.fuel, max_fuel=source.max_fuel,
        player_state=source.player_state,
    )
