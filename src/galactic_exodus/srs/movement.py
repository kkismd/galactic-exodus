from __future__ import annotations
from collections import deque
from dataclasses import replace
from typing import Mapping, Sequence
from galactic_exodus.srs.contracts import SrsContracts
from galactic_exodus.srs.log import MOVE_ACCEPTED, MOVE_REJECTED, OBSERVATION_UPDATED, STOPPED_BEFORE_IMPASSABLE, WAIT_ACCEPTED, WARP_EXIT_ACCEPTED, WARP_EXIT_REJECTED, make_turn_event
from galactic_exodus.srs.model import Direction, CostMode, MovementRule, Position, SrsCommand, SrsCommandResult, SrsGameState
from galactic_exodus.srs.geometry import _movement_raw_cost_denominator, _position_to_list, _step_position, is_impassable_cell, movement_raw_cost_for_step
from galactic_exodus.srs.model import SrsMovementError
from galactic_exodus.srs.observation import reveal_observation





def resolve_move_route(
    state: SrsGameState,
    route: Sequence[Direction],
    *,
    contracts: SrsContracts,
    occupied: frozenset[Position] = frozenset(),
) -> tuple[tuple[Position, ...], Position | None, int]:
    entered_cells: list[Position] = []
    blocked_position: Position | None = None
    raw_cost = 0
    current = state.player_position

    for direction in route:
        next_position = _step_position(current, direction)
        if next_position in occupied or is_impassable_cell(state, next_position):
            blocked_position = next_position
            break

        destination = state.actual_map.cell_at(next_position)
        step_cost = movement_raw_cost_for_step(destination, direction=direction, contracts=contracts)
        if raw_cost + step_cost > contracts.movement.movement_cost_budget_raw:
            break

        entered_cells.append(next_position)
        raw_cost += step_cost
        current = next_position

    return tuple(entered_cells), blocked_position, raw_cost


def route_to_known_target(
    state: SrsGameState,
    target: Position,
) -> tuple[Direction, ...]:
    start = state.player_position
    if start == target:
        return ()

    came_from: dict[Position, tuple[Position, Direction] | None] = {start: None}
    frontier: deque[Position] = deque([start])
    directions = (Direction.N, Direction.E, Direction.S, Direction.W)

    while frontier:
        current = frontier.popleft()
        for direction in directions:
            next_position = _step_position(current, direction)
            if next_position in came_from:
                continue
            if next_position not in state.known_state.discovered_cells:
                continue
            if not state.actual_map.contains(next_position):
                continue
            if is_impassable_cell(state, next_position):
                continue

            came_from[next_position] = (current, direction)
            if next_position == target:
                return _reconstruct_route(came_from, start=start, target=target)
            frontier.append(next_position)

    raise SrsMovementError(f"no route to known target: {target}")


def _apply_move_route(
    state: SrsGameState,
    command: SrsCommand,
    *,
    contracts: SrsContracts,
    cost_mode: CostMode,
    occupied: frozenset[Position] = frozenset(),
) -> SrsCommandResult:
    if not all(direction in contracts.movement.directions for direction in command.route):
        return _rejected_movement_result(
            state,
            command_type=command.command_type,
            outcome="REJECTED_UNKNOWN_COMMAND",
            cost_mode=cost_mode,
        )

    entered_cells, blocked_position, movement_raw_cost = resolve_move_route(
        state,
        command.route,
        contracts=contracts,
        occupied=occupied,
    )
    if not entered_cells and blocked_position is None:
        return _rejected_movement_result(
            state,
            command_type=command.command_type,
            outcome="REJECTED_ZERO_STEP",
            cost_mode=cost_mode,
        )

    next_turn = state.srs_turn + _movement_turn_cost(contracts)
    fuel_before = state.fuel
    fuel_delta = fuel_delta_for_movement_raw_cost(
        movement_raw_cost,
        cost_mode=cost_mode,
        contracts=contracts,
    )
    fuel_after = max(0, fuel_before + fuel_delta)

    if not entered_cells:
        result_state = replace(state, srs_turn=next_turn, fuel=fuel_after)
        event = _movement_event(
            srs_turn=next_turn,
            event_type=STOPPED_BEFORE_IMPASSABLE,
            command_type=command.command_type,
            cost_mode=cost_mode,
            start_position=state.player_position,
            end_position=state.player_position,
            entered_cells=(),
            blocked_position=blocked_position,
            movement_raw_cost=0,
            fuel_delta=fuel_delta,
            fuel_before=fuel_before,
            fuel_after=fuel_after,
            observation_updates=(),
            outcome="STOPPED_BEFORE_IMPASSABLE",
        )
        return SrsCommandResult(state=result_state, events=(event,))

    current_state = replace(
        state,
        player_position=entered_cells[-1],
        srs_turn=next_turn,
        fuel=fuel_after,
    )
    observation_updates: list[Position] = []
    observation_events = []
    for center in entered_cells:
        previous_count = len(current_state.known_state.discovered_cells)
        current_state = reveal_observation(current_state, center=center, contracts=contracts)
        total_count = len(current_state.known_state.discovered_cells)
        observation_updates.append(center)
        observation_events.append(
            make_turn_event(
                srs_turn=next_turn,
                event_type=OBSERVATION_UPDATED,
                payload={
                    "center": _position_to_list(center),
                    "newly_discovered_count": total_count - previous_count,
                    "total_discovered_count": total_count,
                },
            )
        )

    movement_event_type = MOVE_ACCEPTED if blocked_position is None else STOPPED_BEFORE_IMPASSABLE
    outcome = _movement_outcome(
        route=command.route,
        entered_cells=entered_cells,
        blocked_position=blocked_position,
    )
    movement_event = _movement_event(
        srs_turn=next_turn,
        event_type=movement_event_type,
        command_type=command.command_type,
        cost_mode=cost_mode,
        start_position=state.player_position,
        end_position=entered_cells[-1],
        entered_cells=entered_cells,
        blocked_position=blocked_position,
        movement_raw_cost=movement_raw_cost,
        fuel_delta=fuel_delta,
        fuel_before=fuel_before,
        fuel_after=fuel_after,
        observation_updates=tuple(observation_updates),
        outcome=outcome,
    )
    return SrsCommandResult(
        state=current_state,
        events=(movement_event, *observation_events),
    )


def _apply_move_to(
    state: SrsGameState,
    command: SrsCommand,
    *,
    contracts: SrsContracts,
    cost_mode: CostMode,
) -> SrsCommandResult:
    target = command.target
    if target is None:
        raise SrsMovementError("MOVE_TO requires a target")
    if not state.actual_map.contains(target):
        return _rejected_movement_result(
            state,
            command_type=command.command_type,
            outcome="REJECTED_OUT_OF_BOUNDS",
            cost_mode=cost_mode,
            target_position=target,
            resolved_route=(),
        )
    if target == state.player_position:
        return _rejected_movement_result(
            state,
            command_type=command.command_type,
            outcome="REJECTED_SAME_POSITION",
            cost_mode=cost_mode,
            target_position=target,
            resolved_route=(),
        )
    if target not in state.known_state.discovered_cells:
        return _rejected_movement_result(
            state,
            command_type=command.command_type,
            outcome="REJECTED_UNKNOWN_TARGET",
            cost_mode=cost_mode,
            target_position=target,
            resolved_route=(),
        )

    try:
        route = route_to_known_target(state, target)
    except SrsMovementError:
        return _rejected_movement_result(
            state,
            command_type=command.command_type,
            outcome="REJECTED_NO_PATH",
            cost_mode=cost_mode,
            target_position=target,
            resolved_route=(),
        )

    result = _apply_move_route(
        state,
        SrsCommand(command_type="MOVE_ROUTE", route=route),
        contracts=contracts,
        cost_mode=cost_mode,
    )
    movement_event = _override_move_to_event(
        result.events[0],
        target_position=target,
        resolved_route=route,
    )
    return SrsCommandResult(
        state=result.state,
        events=(movement_event, *result.events[1:]),
    )


def _rejected_movement_result(
    state: SrsGameState,
    *,
    command_type: str,
    outcome: str,
    cost_mode: CostMode,
    target_position: Position | None = None,
    resolved_route: Sequence[Direction] | None = None,
) -> SrsCommandResult:
    event = _movement_event(
        srs_turn=state.srs_turn,
        event_type=MOVE_REJECTED,
        command_type=command_type,
        cost_mode=cost_mode,
        start_position=state.player_position,
        end_position=state.player_position,
        entered_cells=(),
        blocked_position=None,
        movement_raw_cost=0,
        fuel_delta=0,
        fuel_before=state.fuel,
        fuel_after=state.fuel,
        observation_updates=(),
        outcome=outcome,
        target_position=target_position,
        resolved_route=resolved_route,
    )
    return SrsCommandResult(state=state, events=(event,))


def _apply_wait(
    state: SrsGameState,
) -> SrsCommandResult:
    next_turn = state.srs_turn + 1
    return SrsCommandResult(
        state=replace(state, srs_turn=next_turn),
        events=(
            make_turn_event(
                srs_turn=next_turn,
                event_type=WAIT_ACCEPTED,
                payload={
                    "command_type": "WAIT",
                    "start_position": _position_to_list(state.player_position),
                    "end_position": _position_to_list(state.player_position),
                    "fuel_delta": 0,
                    "fuel_before": state.fuel,
                    "fuel_after": state.fuel,
                    "outcome": "ACCEPTED",
                },
            ),
        ),
    )


def _apply_warp_exit(
    state: SrsGameState,
    command: SrsCommand,
) -> SrsCommandResult:
    exit_direction = command.exit_direction
    if exit_direction is None:
        raise SrsMovementError("WARP_EXIT requires an exit_direction")

    start_position = state.player_position
    if state.combat_state is not None and state.combat_state.enemy_presence:
        return SrsCommandResult(
            state=state,
            events=(
                _warp_exit_event(
                    srs_turn=state.srs_turn,
                    event_type=WARP_EXIT_REJECTED,
                    state=state,
                    exit_direction=exit_direction,
                    start_position=start_position,
                    outcome="REJECTED_ENEMY_PRESENCE",
                ),
            ),
        )

    if not state.actual_map.contains(start_position):
        return SrsCommandResult(
            state=state,
            events=(
                _warp_exit_event(
                    srs_turn=state.srs_turn,
                    event_type=WARP_EXIT_REJECTED,
                    state=state,
                    exit_direction=exit_direction,
                    start_position=start_position,
                    outcome="REJECTED_OUT_OF_BOUNDS",
                ),
            ),
        )

    if exit_direction not in state.descriptor.allowed_exit_edges:
        return SrsCommandResult(
            state=state,
            events=(
                _warp_exit_event(
                    srs_turn=state.srs_turn,
                    event_type=WARP_EXIT_REJECTED,
                    state=state,
                    exit_direction=exit_direction,
                    start_position=start_position,
                    outcome="REJECTED_BLOCKED_EDGE",
                ),
            ),
        )

    current_cell = state.actual_map.cell_at(start_position)
    if exit_direction not in current_cell.warp_flags:
        return SrsCommandResult(
            state=state,
            events=(
                _warp_exit_event(
                    srs_turn=state.srs_turn,
                    event_type=WARP_EXIT_REJECTED,
                    state=state,
                    exit_direction=exit_direction,
                    start_position=start_position,
                    outcome="REJECTED_NO_WARP_FLAG",
                ),
            ),
        )

    next_turn = state.srs_turn + 1
    return SrsCommandResult(
        state=replace(state, srs_turn=next_turn),
        events=(
            _warp_exit_event(
                srs_turn=next_turn,
                event_type=WARP_EXIT_ACCEPTED,
                state=state,
                exit_direction=exit_direction,
                start_position=start_position,
                outcome="ACCEPTED",
            ),
        ),
    )


def _warp_exit_event(
    *,
    srs_turn: int,
    event_type: str,
    state: SrsGameState,
    exit_direction: Direction,
    start_position: Position,
    outcome: str,
):
    return make_turn_event(
        srs_turn=srs_turn,
        event_type=event_type,
        payload={
            "command_type": "WARP_EXIT",
            "exit_direction": exit_direction.value,
            "start_position": _position_to_list(start_position),
            "warp_position": _position_to_list(start_position),
            "sector_id": state.descriptor.sector_id,
            "generated_map_id": state.persistent_state.generated_map_id,
            "allowed_exit_edges": [d.value for d in Direction if d in state.descriptor.allowed_exit_edges],
            "board_edge_directions": [d.value for d in Direction if d in state.descriptor.board_edge_directions],
            "rift_blocked_edges": [d.value for d in Direction if d in state.descriptor.rift_blocked_edges],
            "outcome": outcome,
        },
    )


def _movement_event(
    *,
    srs_turn: int,
    event_type: str,
    command_type: str,
    cost_mode: CostMode,
    start_position: Position,
    end_position: Position,
    entered_cells: Sequence[Position],
    blocked_position: Position | None,
    movement_raw_cost: int,
    fuel_delta: int,
    fuel_before: int,
    fuel_after: int,
    observation_updates: Sequence[Position],
    outcome: str,
    target_position: Position | None = None,
    resolved_route: Sequence[Direction] | None = None,
):
    payload = {
        "command_type": command_type,
        "movement_rule": MovementRule.MOVEMENT_POINTS.value,
        "cost_mode": cost_mode.value,
        "start_position": _position_to_list(start_position),
        "end_position": _position_to_list(end_position),
        "entered_cells": [_position_to_list(position) for position in entered_cells],
        "blocked_position": None if blocked_position is None else _position_to_list(blocked_position),
        "movement_raw_cost": movement_raw_cost,
        "fuel_delta": fuel_delta,
        "fuel_before": fuel_before,
        "fuel_after": fuel_after,
        "observation_updates": [_position_to_list(position) for position in observation_updates],
        "outcome": outcome,
    }
    if target_position is not None or resolved_route is not None:
        payload["target_position"] = None if target_position is None else _position_to_list(target_position)
        payload["resolved_route"] = [] if resolved_route is None else [direction.value for direction in resolved_route]
    return make_turn_event(
        srs_turn=srs_turn,
        event_type=event_type,
        payload=payload,
    )


def _movement_outcome(
    *,
    route: Sequence[Direction],
    entered_cells: Sequence[Position],
    blocked_position: Position | None,
) -> str:
    if blocked_position is not None:
        return "STOPPED_BEFORE_IMPASSABLE"
    if len(entered_cells) < len(route):
        return "BUDGET_EXHAUSTED"
    return "ACCEPTED"


def _movement_turn_cost(contracts: SrsContracts) -> int:
    turn_cost = contracts.movement.command_turn_rules.get("movement_turn_cost")
    if not isinstance(turn_cost, int) or isinstance(turn_cost, bool) or turn_cost <= 0:
        raise SrsMovementError("movement_turn_cost must be a positive integer")
    return turn_cost


def fuel_delta_for_movement_raw_cost(
    movement_raw_cost: int,
    *,
    cost_mode: CostMode,
    contracts: SrsContracts,
) -> int:
    if not isinstance(movement_raw_cost, int) or isinstance(movement_raw_cost, bool):
        raise SrsMovementError("movement_raw_cost must be an integer")
    if movement_raw_cost < 0:
        raise SrsMovementError("movement_raw_cost must be non-negative")
    if cost_mode is CostMode.TURN_ONLY or movement_raw_cost == 0:
        return 0
    if cost_mode is not CostMode.SHARED_FUEL:
        raise SrsMovementError(f"unsupported cost mode: {cost_mode}")

    denominator = _movement_raw_cost_denominator(contracts)
    return -((movement_raw_cost + denominator - 1) // denominator)


def _normalize_cost_mode(
    cost_mode: CostMode | None,
    *,
    contracts: SrsContracts,
) -> CostMode:
    raw_cost_mode = contracts.movement.baseline_cost_mode if cost_mode is None else cost_mode
    try:
        normalized = CostMode(raw_cost_mode)
    except ValueError as exc:
        raise SrsMovementError(f"unsupported cost mode: {raw_cost_mode}") from exc
    if normalized not in {CostMode.TURN_ONLY, CostMode.SHARED_FUEL}:
        raise SrsMovementError(f"unsupported cost mode: {raw_cost_mode}")
    return normalized


def _reconstruct_route(
    came_from: Mapping[Position, tuple[Position, Direction] | None],
    *,
    start: Position,
    target: Position,
) -> tuple[Direction, ...]:
    route: list[Direction] = []
    current = target
    while current != start:
        previous = came_from.get(current)
        if previous is None:
            raise SrsMovementError(f"route reconstruction failed: {target}")
        current, direction = previous
        route.append(direction)
    route.reverse()
    return tuple(route)


def _override_move_to_event(
    event,
    *,
    target_position: Position,
    resolved_route: Sequence[Direction],
):
    payload = dict(event.payload)
    payload["command_type"] = "MOVE_TO"
    payload["target_position"] = _position_to_list(target_position)
    payload["resolved_route"] = [direction.value for direction in resolved_route]
    return make_turn_event(
        srs_turn=event.srs_turn,
        event_type=event.event_type,
        payload=payload,
    )
