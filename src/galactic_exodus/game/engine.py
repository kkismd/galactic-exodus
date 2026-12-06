"""Coordinate the existing LRS and SRS operations without presentation state."""

from collections.abc import Mapping
from copy import deepcopy

from galactic_exodus.game.commands import COMMAND_EXIT, COMMAND_INTERACT, COMMAND_MOVE, IntegratedCommand
from galactic_exodus.game.model import GameEvent, IntegratedCommandResult, IntegratedGameState
from galactic_exodus.game import sector
from galactic_exodus.lrs import engine as lrs_engine
from galactic_exodus.lrs.model import COMMAND_DELTAS
from galactic_exodus.lrs.topology import normalize_edge
from galactic_exodus.srs import engine as srs_engine, log as srs_log
from galactic_exodus.srs.contracts import SrsContracts
from galactic_exodus.srs.model import Direction, SrsCommand, SrsGameState, SrsObjectType

_DIRECTIONS = {name: Direction(name) for name in ("N", "E", "S", "W")}
_OPPOSITE = {"N": "S", "S": "N", "E": "W", "W": "E"}


def create_game(seed: int, *, contracts: SrsContracts) -> IntegratedGameState:
    lrs = lrs_engine.create_game(seed)
    return IntegratedGameState(lrs, sector.create_srs_for_sector(lrs, lrs.player_position, contracts=contracts))


def _target(state: SrsGameState, contracts: SrsContracts) -> str | None:
    candidates = []
    for object_id, obj in state.objects.items():
        if obj.object_type not in (SrsObjectType.RESOURCE_CACHE, SrsObjectType.SALVAGE, SrsObjectType.STATION):
            continue
        contract = contracts.movement.interaction.get(obj.object_type.value)
        interaction_range = contract.get("range") if isinstance(contract, Mapping) else None
        dx = abs(obj.position.x - state.player_position.x)
        dy = abs(obj.position.y - state.player_position.y)
        if (interaction_range == "SAME_CELL" and dx + dy == 0) or (interaction_range == "ADJACENT" and dx + dy == 1):
            candidates.append((0 if dx + dy == 0 else 1, obj.position.y, obj.position.x, object_id))
    return min(candidates)[3] if candidates else None


def apply_command(state: IntegratedGameState, command: IntegratedCommand, *, contracts: SrsContracts) -> IntegratedCommandResult:
    lrs_before = state.lrs_state.player_position
    srs_before = state.srs_state.player_position

    def result(accepted, reason=None, events=()):
        return IntegratedCommandResult(accepted, command.kind, reason, tuple(events), lrs_before,
                                       state.lrs_state.player_position, srs_before, state.srs_state.player_position)

    def reject(reason, **payload):
        return result(False, reason, (GameEvent("COMMAND_REJECTED", {"command_type": command.kind, "reason": reason, **payload}),))

    if command.kind == COMMAND_MOVE:
        if not command.directions or any(d not in _DIRECTIONS for d in command.directions):
            return reject("INVALID_DIRECTION")
        response = srs_engine.apply_srs_command(state.srs_state, SrsCommand("MOVE_ROUTE", route=tuple(_DIRECTIONS[d] for d in command.directions)), contracts=contracts)
        state.srs_state = response.state
        accepted = bool(response.events) and response.events[0].event_type != srs_log.MOVE_REJECTED
        reason = response.events[0].payload.get("outcome") if response.events and not accepted else None
        return result(accepted, reason, response.events)
    if command.kind == COMMAND_INTERACT:
        combat = state.srs_state.combat_state
        if combat is not None and combat.enemy_presence:
            return reject("ENEMY_PRESENCE")
        target = _target(state.srs_state, contracts)
        if target is None:
            return reject("NO_OBJECT", position=srs_before)
        response = srs_engine.apply_srs_command(state.srs_state, SrsCommand("INTERACT", target_object_id=target), contracts=contracts)
        state.srs_state = response.state
        accepted = bool(response.events) and response.events[0].event_type == srs_log.INTERACT_ACCEPTED
        reason = response.events[0].payload.get("outcome") if response.events and not accepted else None
        return result(accepted, reason, response.events)
    if command.kind != COMMAND_EXIT:
        raise ValueError(f"unsupported game command: {command.kind}")
    direction = command.directions[0] if command.directions else ""
    if direction not in _DIRECTIONS:
        return reject("INVALID_DIRECTION")
    response = srs_engine.apply_srs_command(state.srs_state, SrsCommand("WARP_EXIT", exit_direction=_DIRECTIONS[direction]), contracts=contracts)
    if not response.events or response.events[0].event_type != srs_log.WARP_EXIT_ACCEPTED:
        if response.events:
            return result(False, "WARP_REJECTED", response.events)
        return reject("WARP_REJECTED", direction=direction, position=srs_before)
    destination = lrs_engine.move_position(lrs_before, COMMAND_DELTAS[direction])
    if not lrs_engine.is_inside_board(destination):
        return reject("LRS_OUT_OF_BOUNDS", direction=direction)
    if lrs_engine.is_rift_edge(state.lrs_state, normalize_edge(lrs_before, destination)):
        return reject("LRS_RIFT_BLOCKED", direction=direction)
    next_srs = sector.create_srs_for_sector(state.lrs_state, destination, entry_direction=_OPPOSITE[direction], source=state.srs_state, contracts=contracts)
    next_lrs = deepcopy(state.lrs_state)
    old_position, new_position = lrs_engine.apply_sector_exit(next_lrs, direction)
    state.lrs_state, state.srs_state = next_lrs, next_srs
    return result(True, events=(
        GameEvent("EXIT_ACCEPTED", {"direction": direction, "source_srs_position": srs_before}),
        GameEvent("LRS_MOVED", {"direction": direction, "from_position": old_position, "to_position": new_position}),
        GameEvent("SRS_ENTERED", {"sector_type": next_srs.descriptor.sector_type.value, "position": next_srs.player_position}),
    ))
