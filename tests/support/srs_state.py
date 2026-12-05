from __future__ import annotations
from dataclasses import replace
from pathlib import Path
from typing import Iterable
from galactic_exodus.srs.contracts import load_default_contracts
from galactic_exodus.srs.engine import reveal_full_observation
from galactic_exodus.srs.generate import EDGE_POSITIONS, create_sector
from galactic_exodus.srs.model import CostMode, Direction, Position, SectorDescriptor, SectorType, SrsActualMap, SrsCell, SrsGameState, SrsObjectState, SrsObjectType, SrsTerrainType

REPO_ROOT = Path(__file__).resolve().parents[2]

def make_state(
    *,
    sector_type: SectorType = SectorType.NORMAL,
    sector_seed: int = 1001,
    entry_edge: Direction = Direction.S,
    blocked_edges: frozenset[Direction] = frozenset(),
    fuel: int = 0,
    max_fuel: int = 0,
) -> SrsGameState:
    contracts = load_default_contracts(REPO_ROOT)
    descriptor = SectorDescriptor(
        sector_id=f"{sector_type.value.lower()}-{sector_seed}",
        sector_type=sector_type,
        sector_seed=sector_seed,
        spawn_position=EDGE_POSITIONS[entry_edge],
        allowed_exit_edges=frozenset(Direction) - blocked_edges,
        board_edge_directions=frozenset(),
        rift_blocked_edges=blocked_edges,
    )
    state = create_sector(descriptor, contracts=contracts)
    return replace(
        _clear_objects(state),
        fuel=fuel,
        max_fuel=max_fuel,
    )


def replace_cell_terrain(
    state: SrsGameState,
    position: Position,
    terrain: SrsTerrainType,
) -> SrsGameState:
    rows = [list(row) for row in state.actual_map.cells]
    current = state.actual_map.cell_at(position)
    rows[position.y][position.x] = SrsCell(
        terrain=terrain,
        object_id=current.object_id,
        actor_id=current.actor_id,
        warp_flags=current.warp_flags,
    )
    return replace(state, actual_map=_build_map(state, rows))


def place_object(
    state: SrsGameState,
    position: Position,
    object_type: SrsObjectType,
    object_id: str,
) -> SrsGameState:
    rows = [list(row) for row in state.actual_map.cells]
    current = state.actual_map.cell_at(position)
    rows[position.y][position.x] = SrsCell(
        terrain=current.terrain,
        object_id=object_id,
        actor_id=current.actor_id,
        warp_flags=current.warp_flags,
    )
    return replace(
        state,
        actual_map=_build_map(state, rows),
        objects={
            **state.objects,
            object_id: SrsObjectState(
                object_id=object_id,
                object_type=object_type,
                position=position,
            ),
        },
    )


def _clear_objects(state: SrsGameState) -> SrsGameState:
    rows = []
    for row in state.actual_map.cells:
        rows.append(
            [
                SrsCell(
                    terrain=cell.terrain,
                    object_id=None,
                    actor_id=cell.actor_id,
                    warp_flags=cell.warp_flags,
                )
                for cell in row
            ]
        )
    return replace(state, actual_map=_build_map(state, rows), objects={})


def _build_map(state: SrsGameState, rows: list[list[SrsCell]]) -> SrsActualMap:
    return SrsActualMap(
        width=state.actual_map.width,
        height=state.actual_map.height,
        cells=tuple(tuple(row) for row in rows),
    )


def reveal_all_for_move_to(state: SrsGameState) -> SrsGameState:
    return reveal_full_observation(state)


def reveal_positions(
    state: SrsGameState,
    positions: Iterable[Position],
) -> SrsGameState:
    discovered_cells = frozenset(positions)
    known_cells = {
        position: state.actual_map.cell_at(position)
        for position in discovered_cells
    }
    return replace(
        state,
        known_state=replace(
            state.known_state,
            discovered_cells=discovered_cells,
            known_cells=known_cells,
        ),
        persistent_state=replace(
            state.persistent_state,
            discovered_cells=discovered_cells,
        ),
    )
