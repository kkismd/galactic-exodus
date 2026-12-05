from __future__ import annotations

from typing import Callable, Iterable
from .model import *
from .generate import create_playable_map, add_seed_offset, is_goal_reachable
from .log import build_game_log, snapshot_state
from . import generate as simulate

def validate_actual_map(actual_map: ActualMap, settings: GameSettings) -> None:
    expected_positions = {
        (x, y)
        for y in range(1, settings.height + 1)
        for x in range(1, settings.width + 1)
    }
    actual_positions = set(actual_map.cells)
    missing_positions = sorted(expected_positions - actual_positions)
    extra_positions = sorted(actual_positions - expected_positions)
    if missing_positions or extra_positions:
        raise ValueError(
            f"actual_map.cells must contain exactly the board positions; missing={missing_positions}, extra={extra_positions}"
        )

    for position, symbol in actual_map.cells.items():
        if symbol not in VALID_CELL_SYMBOLS:
            raise ValueError(f"actual_map.cells[{position}] contains invalid symbol {symbol!r}")

    if actual_map.cells[settings.start_position] != "S":
        raise ValueError("start_position cell must be 'S'")
    if actual_map.cells[settings.goal_position] != HOME_CELL:
        raise ValueError("goal_position cell must be 'H'")
    for position, symbol in actual_map.cells.items():
        if symbol == "S" and position != settings.start_position:
            raise ValueError(f"'S' may only appear at start_position, found at {position}")
        if symbol == HOME_CELL and position != settings.goal_position:
            raise ValueError(f"'H' may only appear at goal_position, found at {position}")

    if actual_map.cells[actual_map.base_position] != BASE_CELL:
        raise ValueError("base_position cell must be 'B'")
    base_cells = {position for position, symbol in actual_map.cells.items() if symbol == BASE_CELL}
    if base_cells != {actual_map.base_position}:
        raise ValueError("actual_map base_position must exactly match the board's 'B' cell")

    resource_positions = tuple(actual_map.resource_positions)
    if len(set(resource_positions)) != len(resource_positions):
        raise ValueError("resource_positions must not contain duplicates")
    for position in resource_positions:
        if actual_map.cells[position] != RESOURCE_CELL:
            raise ValueError(f"resource_positions cell {position} must be 'R'")
    resource_cells = {position for position, symbol in actual_map.cells.items() if symbol == RESOURCE_CELL}
    if resource_cells != set(resource_positions):
        raise ValueError("actual_map resource_positions must exactly match the board's 'R' cells")

    normalized_rift_edges: set[simulate.Edge] = set()
    for edge in actual_map.rift_edges:
        start, goal = edge
        if start not in expected_positions or goal not in expected_positions:
            raise ValueError(f"rift edge {edge} must stay inside the board")
        if abs(start[0] - goal[0]) + abs(start[1] - goal[1]) != 1:
            raise ValueError(f"rift edge {edge} must connect adjacent positions")
        normalized = simulate.normalize_edge(start, goal)
        if edge != normalized:
            raise ValueError(f"rift edge {edge} must be normalized")
        if normalized in normalized_rift_edges:
            raise ValueError(f"rift edge {edge} is duplicated")
        normalized_rift_edges.add(normalized)


def create_game_from_actual_map(
    actual_map: ActualMap,
    *,
    settings: GameSettings = DEFAULT_SETTINGS,
    requested_seed: int,
    effective_seed: int,
    reroll_count: int,
) -> GameState:
    settings.validate()
    validate_actual_map(actual_map, settings)
    state = GameState(
        settings=settings,
        actual_map=actual_map,
        known_cells={
            settings.goal_position: actual_map.cells[settings.goal_position],
        },
        visited_cells={settings.start_position},
        known_routes={},
        player_position=settings.start_position,
        remaining_fuel=settings.initial_fuel,
        used_resource_positions=set(),
        base_visit_count=0,
        base_refuel_count=0,
        resource_visit_count=0,
        resource_refuel_count=0,
        last_supply_source=None,
        turn_count=0,
        game_status=GAME_STATUS_IN_PROGRESS,
        requested_seed=requested_seed,
        effective_seed=effective_seed,
        reroll_count=reroll_count,
        path=[settings.start_position],
    )
    reveal_neighborhood(state, settings.start_position)
    state.game_status = determine_game_status(state)
    return state


def create_game(requested_seed: int, settings: GameSettings = DEFAULT_SETTINGS) -> GameState:
    settings.validate()
    galactic_map, effective_seed, reroll_count = create_playable_map(requested_seed, settings)
    actual_map = ActualMap(
        cells=dict(galactic_map.cells),
        rift_edges=tuple(galactic_map.rift_edges),
        base_position=galactic_map.b_position,
        resource_positions=tuple(galactic_map.r_positions),
    )
    return create_game_from_actual_map(
        actual_map,
        settings=settings,
        requested_seed=requested_seed,
        effective_seed=effective_seed,
        reroll_count=reroll_count,
    )


def run_commands(
    requested_seed: int,
    commands: Iterable[str],
    settings: GameSettings = DEFAULT_SETTINGS,
    max_turns: int = 256,
) -> GameLog:
    simulate.validate_non_negative("max-turns", max_turns)
    try:
        state = create_game(requested_seed, settings)
    except GenerationError as exc:
        return GameLog(
            schema_version=SCHEMA_VERSION,
            settings=settings,
            requested_seed=requested_seed,
            effective_seed=None,
            reroll_count=None,
            initial_state=None,
            events=(),
            final_summary=None,
            generation_error=exc.to_info(),
        )

    return run_state_commands(state, commands, max_turns=max_turns)


def run_state_commands(
    state: GameState,
    commands: Iterable[str],
    *,
    max_turns: int = 256,
) -> GameLog:
    simulate.validate_non_negative("max-turns", max_turns)
    initial_state = snapshot_state(state)
    events: list[TurnEvent] = []
    command_iter = iter(commands)

    while state.game_status == GAME_STATUS_IN_PROGRESS:
        if state.turn_count >= max_turns:
            return build_game_log(
                settings=state.settings,
                requested_seed=state.requested_seed,
                state=state,
                initial_state=initial_state,
                events=events,
                final_outcome=FINAL_OUTCOME_ABORTED_TURN_LIMIT,
            )

        try:
            command = next(command_iter)
        except StopIteration:
            return build_game_log(
                settings=state.settings,
                requested_seed=state.requested_seed,
                state=state,
                initial_state=initial_state,
                events=events,
                final_outcome=FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION,
            )

        events.append(apply_command(state, command))

    return build_game_log(
        settings=state.settings,
        requested_seed=state.requested_seed,
        state=state,
        initial_state=initial_state,
        events=events,
        final_outcome=final_outcome_for_status(state.game_status),
    )


def apply_sector_exit(state: GameState, direction: str) -> tuple[Position, Position]:
    """Move between sectors without applying the standalone LRS fuel rules.

    All validation precedes mutation. The actual map, not the player's known
    routes, determines whether the edge is passable.
    """
    if direction not in COMMAND_DELTAS:
        raise ValueError(f"invalid sector exit direction: {direction!r}")
    old_position = state.player_position
    new_position = move_position(old_position, COMMAND_DELTAS[direction])
    if not is_inside_board(new_position):
        raise ValueError("sector exit is outside the board")
    edge = simulate.normalize_edge(old_position, new_position)
    if is_rift_edge(state, edge):
        raise ValueError("sector exit crosses a rift")

    state.player_position = new_position
    state.visited_cells.add(new_position)
    state.known_routes[edge] = ROUTE_OPEN
    state.turn_count += 1
    state.path.append(new_position)
    reveal_neighborhood(state, new_position)
    state.game_status = determine_game_status(state)
    return old_position, new_position


def apply_command(state: GameState, command: str) -> TurnEvent:
    if state.game_status != GAME_STATUS_IN_PROGRESS:
        raise ValueError("game is already finished")

    normalized_command = command.strip().upper()
    if normalized_command not in COMMAND_DELTAS:
        state.invalid_or_rejected_action_count += 1
        return TurnEvent(
            turn=state.turn_count,
            command=normalized_command,
            outcome=OUTCOME_INVALID_COMMAND,
            from_position=state.player_position,
            attempted_position=None,
            to_position=state.player_position,
            fuel_before=state.remaining_fuel,
            fuel_spent=0,
            fuel_after=state.remaining_fuel,
            required_fuel=None,
            discovered_cells=(),
            discovered_rift=False,
            supply_result=SUPPLY_RESULT_NONE,
            supply_source=None,
            fuel_before_supply=None,
            fuel_after_supply=None,
            supply_amount=0,
            status_after=state.game_status,
        )

    from_position = state.player_position
    attempted_position = move_position(from_position, COMMAND_DELTAS[normalized_command])
    fuel_before = state.remaining_fuel

    if not is_inside_board(attempted_position):
        state.invalid_or_rejected_action_count += 1
        return TurnEvent(
            turn=state.turn_count,
            command=normalized_command,
            outcome=OUTCOME_OUT_OF_BOUNDS,
            from_position=from_position,
            attempted_position=attempted_position,
            to_position=from_position,
            fuel_before=fuel_before,
            fuel_spent=0,
            fuel_after=state.remaining_fuel,
            required_fuel=None,
            discovered_cells=(),
            discovered_rift=False,
            supply_result=SUPPLY_RESULT_NONE,
            supply_source=None,
            fuel_before_supply=None,
            fuel_after_supply=None,
            supply_amount=0,
            status_after=state.game_status,
        )

    edge = simulate.normalize_edge(from_position, attempted_position)
    route_state = state.known_routes.get(edge)
    if route_state == ROUTE_RIFT:
        state.invalid_or_rejected_action_count += 1
        return TurnEvent(
            turn=state.turn_count,
            command=normalized_command,
            outcome=OUTCOME_REJECTED_KNOWN_RIFT,
            from_position=from_position,
            attempted_position=attempted_position,
            to_position=from_position,
            fuel_before=fuel_before,
            fuel_spent=0,
            fuel_after=state.remaining_fuel,
            required_fuel=None,
            discovered_cells=(),
            discovered_rift=False,
            supply_result=SUPPLY_RESULT_NONE,
            supply_source=None,
            fuel_before_supply=None,
            fuel_after_supply=None,
            supply_amount=0,
            status_after=state.game_status,
        )

    if is_rift_edge(state, edge):
        if fuel_before < 1:
            state.invalid_or_rejected_action_count += 1
            return TurnEvent(
                turn=state.turn_count,
                command=normalized_command,
                outcome=OUTCOME_REJECTED_INSUFFICIENT_FUEL,
                from_position=from_position,
                attempted_position=attempted_position,
                to_position=from_position,
                fuel_before=fuel_before,
                fuel_spent=0,
                fuel_after=state.remaining_fuel,
                required_fuel=1,
                discovered_cells=(),
                discovered_rift=False,
                supply_result=SUPPLY_RESULT_NONE,
                supply_source=None,
                fuel_before_supply=None,
                fuel_after_supply=None,
                supply_amount=0,
                status_after=state.game_status,
            )

        state.remaining_fuel -= 1
        state.turn_count += 1
        state.known_routes[edge] = ROUTE_RIFT
        state.rift_attempt_count += 1
        state.game_status = determine_game_status(state)
        return TurnEvent(
            turn=state.turn_count,
            command=normalized_command,
            outcome=OUTCOME_BLOCKED_UNKNOWN_RIFT,
            from_position=from_position,
            attempted_position=attempted_position,
            to_position=from_position,
            fuel_before=fuel_before,
            fuel_spent=1,
            fuel_after=state.remaining_fuel,
            required_fuel=None,
            discovered_cells=(),
            discovered_rift=True,
            supply_result=SUPPLY_RESULT_NONE,
            supply_source=None,
            fuel_before_supply=None,
            fuel_after_supply=None,
            supply_amount=0,
            status_after=state.game_status,
        )

    destination_symbol = state.actual_map.cells[attempted_position]
    fuel_cost = simulate.terrain_cost(destination_symbol)
    if fuel_before < fuel_cost:
        state.invalid_or_rejected_action_count += 1
        return TurnEvent(
            turn=state.turn_count,
            command=normalized_command,
            outcome=OUTCOME_REJECTED_INSUFFICIENT_FUEL,
            from_position=from_position,
            attempted_position=attempted_position,
            to_position=from_position,
            fuel_before=fuel_before,
            fuel_spent=0,
            fuel_after=state.remaining_fuel,
            required_fuel=fuel_cost,
            discovered_cells=(),
            discovered_rift=False,
            supply_result=SUPPLY_RESULT_NONE,
            supply_source=None,
            fuel_before_supply=None,
            fuel_after_supply=None,
            supply_amount=0,
            status_after=state.game_status,
        )

    state.remaining_fuel -= fuel_cost
    state.turn_count += 1
    state.player_position = attempted_position
    state.known_routes[edge] = ROUTE_OPEN
    state.visited_cells.add(attempted_position)
    state.path.append(attempted_position)
    discovered_cells = reveal_neighborhood(state, attempted_position)

    supply_resolution = maybe_apply_supply(
        state,
        destination_symbol,
        attempted_position,
    )

    state.game_status = determine_game_status(state)
    return TurnEvent(
        turn=state.turn_count,
        command=normalized_command,
        outcome=OUTCOME_MOVED,
        from_position=from_position,
        attempted_position=attempted_position,
        to_position=attempted_position,
        fuel_before=fuel_before,
        fuel_spent=fuel_cost,
        fuel_after=state.remaining_fuel,
        required_fuel=None,
        discovered_cells=discovered_cells,
        discovered_rift=False,
        supply_result=supply_resolution.result,
        supply_source=supply_resolution.source,
        fuel_before_supply=supply_resolution.fuel_before_supply,
        fuel_after_supply=supply_resolution.fuel_after_supply,
        supply_amount=supply_resolution.supply_amount,
        status_after=state.game_status,
    )


def maybe_apply_supply(
    state: GameState,
    destination_symbol: str,
    position: simulate.Position,
) -> SupplyResolution:
    if destination_symbol == BASE_CELL:
        return apply_base_supply(state, position)
    if destination_symbol == RESOURCE_CELL:
        return apply_resource_supply(state, position)
    return SupplyResolution(
        result=SUPPLY_RESULT_NONE,
        source=None,
        fuel_before_supply=None,
        fuel_after_supply=None,
        supply_amount=0,
    )


def apply_base_supply(
    state: GameState,
    position: simulate.Position,
) -> SupplyResolution:
    state.base_visit_count += 1
    source = SupplySource(kind=BASE_CELL, position=position)
    fuel_before_supply = state.remaining_fuel
    supply_amount = state.settings.max_fuel - fuel_before_supply
    if supply_amount <= 0:
        return SupplyResolution(
            result=SUPPLY_RESULT_BASE_ALREADY_FULL,
            source=source,
            fuel_before_supply=fuel_before_supply,
            fuel_after_supply=fuel_before_supply,
            supply_amount=0,
        )

    state.remaining_fuel = state.settings.max_fuel
    state.base_refuel_count += 1
    state.last_supply_source = source
    return SupplyResolution(
        result=SUPPLY_RESULT_BASE_REFUELED,
        source=source,
        fuel_before_supply=fuel_before_supply,
        fuel_after_supply=state.remaining_fuel,
        supply_amount=supply_amount,
    )


def apply_resource_supply(
    state: GameState,
    position: simulate.Position,
) -> SupplyResolution:
    state.resource_visit_count += 1
    source = SupplySource(kind=RESOURCE_CELL, position=position)
    fuel_before_supply = state.remaining_fuel
    if position in state.used_resource_positions:
        return SupplyResolution(
            result=SUPPLY_RESULT_RESOURCE_ALREADY_USED,
            source=source,
            fuel_before_supply=fuel_before_supply,
            fuel_after_supply=fuel_before_supply,
            supply_amount=0,
        )

    supply_amount = min(
        state.settings.resource_supply,
        state.settings.max_fuel - state.remaining_fuel,
    )
    if supply_amount <= 0:
        return SupplyResolution(
            result=SUPPLY_RESULT_RESOURCE_ALREADY_FULL,
            source=source,
            fuel_before_supply=fuel_before_supply,
            fuel_after_supply=fuel_before_supply,
            supply_amount=0,
        )

    state.remaining_fuel += supply_amount
    state.used_resource_positions.add(position)
    state.resource_refuel_count += 1
    state.last_supply_source = source
    return SupplyResolution(
        result=SUPPLY_RESULT_RESOURCE_REFUELED,
        source=source,
        fuel_before_supply=fuel_before_supply,
        fuel_after_supply=state.remaining_fuel,
        supply_amount=supply_amount,
    )


def reveal_neighborhood(
    state: GameState,
    center: simulate.Position,
    radius: int = 1,
) -> tuple[DiscoveredCell, ...]:
    discovered: list[DiscoveredCell] = []
    for y in range(center[1] - radius, center[1] + radius + 1):
        for x in range(center[0] - radius, center[0] + radius + 1):
            position = (x, y)
            if not is_inside_board(position):
                continue
            if position in state.known_cells:
                continue
            symbol = state.actual_map.cells[position]
            state.known_cells[position] = symbol
            discovered.append(DiscoveredCell(position=position, symbol=symbol))
    return tuple(sorted(discovered, key=lambda cell: cell.position))


def determine_game_status(state: GameState) -> str:
    if state.player_position == simulate.SPECIAL_H:
        return GAME_STATUS_WON
    if can_continue(state):
        return GAME_STATUS_IN_PROGRESS
    return GAME_STATUS_LOST_FUEL


def can_continue(state: GameState) -> bool:
    for neighbor in simulate.neighbors(state.player_position):
        edge = simulate.normalize_edge(state.player_position, neighbor)
        if is_rift_edge(state, edge):
            continue
        terrain_symbol = state.actual_map.cells[neighbor]
        if simulate.terrain_cost(terrain_symbol) <= state.remaining_fuel:
            return True
    return False


def is_rift_edge(state: GameState, edge: simulate.Edge) -> bool:
    return edge in state.actual_map.rift_edges


def move_position(position: simulate.Position, delta: tuple[int, int]) -> simulate.Position:
    return (position[0] + delta[0], position[1] + delta[1])


def is_inside_board(position: simulate.Position) -> bool:
    x, y = position
    return 1 <= x <= simulate.WIDTH and 1 <= y <= simulate.HEIGHT


def final_outcome_for_status(status: str) -> str:
    if status == GAME_STATUS_WON:
        return FINAL_OUTCOME_WON
    if status == GAME_STATUS_LOST_FUEL:
        return FINAL_OUTCOME_LOST_FUEL
    raise ValueError(f"unexpected terminal status: {status}")
