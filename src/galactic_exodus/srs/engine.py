from __future__ import annotations
from dataclasses import replace
from typing import Any, Mapping, Sequence
from galactic_exodus.srs.contracts import SrsContracts
from galactic_exodus.srs.log import COMBAT_REJECTED, MOVE_REJECTED, make_turn_event
from galactic_exodus.srs.model import Direction, CostMode, Position, SectorDescriptor, SrsActualMap, SrsCombatPhase, SrsCommand, SrsCommandResult, SrsGameState, SrsKnownState, SrsObjectType, SrsObjectState, SrsPlayerAttackAction, SrsPersistentState, SrsTerrainType, SrsWeaponType, validate_sector_descriptor, SrsModelError
from galactic_exodus.srs.movement import _apply_move_route, _apply_move_to, _apply_wait, _apply_warp_exit, _movement_event, _movement_outcome, _movement_turn_cost, _normalize_cost_mode, _override_move_to_event, _reconstruct_route, _rejected_movement_result, _warp_exit_event, fuel_delta_for_movement_raw_cost, resolve_move_route, route_to_known_target
from galactic_exodus.srs.objects import _accepted_interaction_state, _apply_base_upgrade_choice, _apply_interact, _apply_persistent_object_flags, _apply_resource_cache_interaction, _apply_salvage_interaction, _apply_salvage_reward_to_player, _apply_station_interaction, _enemy_drop_object_id, _interaction_contract_for_object_type, _interaction_event, _is_consumed_object, _is_valid_interaction_range, _rejected_interaction_result, _resolve_salvage_choice, _salvage_reward_profile, _spawn_enemy_drop_salvage_object, _state_with_added_object
from galactic_exodus.srs.model import SrsCombatError, SrsInteractionError, SrsMovementError, SrsObservationError, _current_player_state, _replace_player_state
from galactic_exodus.srs.combat import _apply_combat_step, _counterattack_available, _dijkstra_enemy_paths, _next_combat_phase, _player_target_is_attackable, _recover_player_energy, _resolve_enemy_action, _resolve_enemy_action_phase, _resolve_enemy_attack_reaction, _resolve_player_attack_phase, _select_enemy_path_to_attack_position, visible_combat_enemy_ids
from galactic_exodus.srs.observation import _validate_positions_within_map, _validated_observation_size, known_cell_at, observation_area, observation_size_for_terrain, reveal_full_observation, reveal_observation
from galactic_exodus.srs.geometry import _has_floor_square, _iter_positions, _movement_raw_cost_denominator, _orthogonal_step_raw_cost, _position_sort_key, _position_to_list, _step_position, bresenham_line, combat_range_distance, enemy_attackable_positions, has_clear_line_of_sight, is_attackable_position, is_impassable_cell, movement_raw_cost_for_step


_PLAYER_ATTACK_WEAPONS = (
    SrsWeaponType.PHOTON_TORPEDO,
    SrsWeaponType.PHASER,
)



def snapshot_srs_state(
    state: SrsGameState,
) -> SrsPersistentState:
    return replace(
        state.persistent_state,
        discovered_cells=state.known_state.discovered_cells,
    )


def restore_srs_state(
    *,
    descriptor: SectorDescriptor,
    actual_map: SrsActualMap,
    persistent: SrsPersistentState,
    player_position: Position,
    objects: Mapping[str, SrsObjectState],
) -> SrsGameState:
    if persistent.generation_schema_version != 2:
        raise SrsModelError("unsupported generation schema version")
    validate_sector_descriptor(descriptor)
    for name in ("sector_type", "spawn_position", "allowed_exit_edges", "board_edge_directions", "rift_blocked_edges"):
        if getattr(persistent, name) != getattr(descriptor, name):
            raise SrsModelError(f"persistent {name} does not match descriptor")
    if persistent.generation_seed != descriptor.sector_seed:
        raise SrsModelError("persistent generation_seed does not match descriptor")
    if actual_map.width != 9 or actual_map.height != 9:
        raise SrsModelError("restore requires a 9x9 actual_map")
    actual_flags = {}
    for position in _iter_positions(actual_map):
        cell = actual_map.cell_at(position)
        touching = {
            direction for direction, on_edge in (
                (Direction.N, position.y == actual_map.height - 1),
                (Direction.E, position.x == actual_map.width - 1),
                (Direction.S, position.y == 0),
                (Direction.W, position.x == 0),
            ) if on_edge
        }
        on_rift = bool(touching & descriptor.rift_blocked_edges)
        if on_rift != (cell.terrain is SrsTerrainType.RIFT_BARRIER):
            raise SrsModelError("actual_map RIFT_BARRIER does not match descriptor")
        if touching & descriptor.board_edge_directions and not on_rift:
            obj = objects.get(cell.object_id) if cell.object_id is not None else None
            if (cell.terrain is SrsTerrainType.ASTEROID
                or (cell.object_id is not None and obj is None)
                or (obj is not None and obj.object_type in {
                    SrsObjectType.STAR, SrsObjectType.PLANET, SrsObjectType.STATION,
                })):
                raise SrsModelError("actual_map board edge must be passable")
        if not cell.warp_flags <= touching & descriptor.allowed_exit_edges:
            raise SrsModelError("actual_map warp flags do not match descriptor")
        if cell.warp_flags:
            if cell.terrain is not SrsTerrainType.FLOOR:
                raise SrsModelError("actual_map warp flags require FLOOR terrain")
            if cell.object_id is not None or not _has_floor_square(actual_map.cells, position):
                raise SrsModelError("actual_map warp flags require an unoccupied 2x2 FLOOR cluster")
            actual_flags[position] = cell.warp_flags
    if actual_flags != dict(persistent.warp_flags):
        raise SrsModelError("persistent warp_flags do not match actual_map")
    flag_directions = frozenset(direction for flags in actual_flags.values() for direction in flags)
    if flag_directions != descriptor.allowed_exit_edges:
        raise SrsModelError("actual_map must have warp flags for every allowed exit")
    spawn_cell = actual_map.cell_at(descriptor.spawn_position)
    if spawn_cell.terrain in {SrsTerrainType.ASTEROID, SrsTerrainType.RIFT_BARRIER} or spawn_cell.object_id is not None:
        raise SrsModelError("actual_map spawn_position must be passable and unoccupied")
    discovered_cells = frozenset(persistent.discovered_cells)
    _validate_positions_within_map(discovered_cells, actual_map=actual_map, context="persistent discovered cell")
    known_cells = {
        position: actual_map.cell_at(position)
        for position in discovered_cells
    }
    normalized_objects = _apply_persistent_object_flags(objects, persistent=persistent)
    return SrsGameState(
        descriptor=descriptor,
        actual_map=actual_map,
        known_state=SrsKnownState(
            discovered_cells=discovered_cells,
            known_cells=known_cells,
            visited_cells=frozenset(),
        ),
        persistent_state=persistent,
        player_position=player_position,
        objects=normalized_objects,
        srs_turn=0,
        fuel=0,
        max_fuel=0,
    )


def apply_srs_command(
    state: SrsGameState,
    command: SrsCommand,
    *,
    contracts: SrsContracts,
    cost_mode: CostMode | None = None,
) -> SrsCommandResult:
    resolved_cost_mode = _normalize_cost_mode(cost_mode, contracts=contracts)
    if command.command_type == "MOVE_ROUTE":
        return _apply_move_route(state, command, contracts=contracts, cost_mode=resolved_cost_mode)
    if command.command_type == "MOVE_TO":
        return _apply_move_to(state, command, contracts=contracts, cost_mode=resolved_cost_mode)
    if command.command_type == "INTERACT":
        return _apply_interact(state, command, contracts=contracts)
    if command.command_type == "COMBAT_STEP":
        return _apply_combat_step(state, command, contracts=contracts)
    if command.command_type == "WAIT":
        return _apply_wait(state)
    if command.command_type == "WARP_EXIT":
        return _apply_warp_exit(state, command)
    return _rejected_movement_result(
        state,
        command_type=command.command_type,
        outcome="REJECTED_UNKNOWN_COMMAND",
        cost_mode=resolved_cost_mode,
    )


def _integrated_rejected(state: SrsGameState, command_type: str, outcome: str) -> SrsCommandResult:
    payload = {"command_type": command_type, "outcome": outcome}
    if state.combat_state is not None:
        payload["phase"] = state.combat_state.phase.value
    return SrsCommandResult(state=state, events=(make_turn_event(
        srs_turn=state.srs_turn, event_type=COMBAT_REJECTED, payload=payload),))


def _integrated_state_error(state: SrsGameState) -> str | None:
    combat = state.combat_state
    if combat is None:
        return "REJECTED_NO_COMBAT_STATE"
    if combat.player.durability <= 0:
        return "REJECTED_PLAYER_DESTROYED"
    if not combat.enemies:
        return "REJECTED_NO_ENEMIES"
    positions = [state.player_position, *(enemy.position for enemy in combat.enemies.values())]
    if len(set(positions)) != len(positions):
        return "REJECTED_DUPLICATE_OCCUPANCY"
    return None


def finish_integrated_combat_movement(state: SrsGameState, *, contracts: SrsContracts) -> SrsCommandResult:
    error = _integrated_state_error(state)
    if error:
        return _integrated_rejected(state, "COMBAT_STEP", error)
    combat = state.combat_state
    if combat.phase is not SrsCombatPhase.PLAYER_MOVEMENT:
        return _integrated_rejected(state, "COMBAT_STEP", "REJECTED_PHASE_MISMATCH")
    try:
        target = None
        for enemy_id in visible_combat_enemy_ids(state):
            enemy = combat.enemies[enemy_id]
            for weapon in _PLAYER_ATTACK_WEAPONS:
                profile = combat.weapon_profiles.get(weapon)
                if (profile is not None and profile.damage is not None
                    and combat.player.energy >= profile.energy_cost
                    and combat.player.photon_torpedo_ammo >= profile.ammo_cost
                    and is_attackable_position(state, attacker=state.player_position,
                                               target=enemy.position, weapon_type=weapon)):
                    target = enemy_id
                    break
            if target is not None:
                break
        working = replace(state, combat_state=replace(combat, player_attack_target_id=target))
        result = _apply_combat_step(working, SrsCommand(command_type="COMBAT_STEP"),
                                    contracts=contracts, integrated=True)
        if result.events[0].event_type == COMBAT_REJECTED:
            return _integrated_rejected(state, "COMBAT_STEP", result.events[0].payload["outcome"])
        return result
    except SrsCombatError:
        return _integrated_rejected(state, "COMBAT_STEP", "REJECTED_PHASE_ADVANCE_FAILED")


def apply_integrated_combat_command(
    state: SrsGameState, command: SrsCommand, *, contracts: SrsContracts,
    target_enemy_id: str | None = None,
) -> SrsCommandResult:
    error = _integrated_state_error(state)
    if error:
        return _integrated_rejected(state, command.command_type, error)
    combat = state.combat_state
    phase = combat.phase
    allowed = ((phase is SrsCombatPhase.PLAYER_MOVEMENT and command.command_type in {"MOVE_ROUTE", "WAIT"})
               or (phase in {SrsCombatPhase.PLAYER_ATTACK, SrsCombatPhase.ENEMY_ACTION}
                   and command.command_type == "COMBAT_STEP"))
    if not allowed:
        return _integrated_rejected(state, command.command_type, "REJECTED_PHASE_MISMATCH")
    common_invalid = (command.target is not None or command.target_object_id is not None
                      or command.exit_direction is not None or command.salvage_choice is not None
                      or command.base_upgrade_choice is not None)
    invalid = common_invalid
    if phase is SrsCombatPhase.PLAYER_MOVEMENT:
        invalid |= bool(command.enemy_reactions or command.player_attack_action is not None
                        or command.player_attack_weapon is not None or target_enemy_id is not None
                        or (command.command_type == "WAIT" and command.route))
    elif phase is SrsCombatPhase.PLAYER_ATTACK:
        invalid |= bool(command.route or command.enemy_reactions or command.player_attack_action is None)
        if command.player_attack_action is SrsPlayerAttackAction.ATTACK:
            invalid |= target_enemy_id not in visible_combat_enemy_ids(state)
        else:
            invalid |= target_enemy_id is not None or command.player_attack_weapon is not None
    else:
        invalid |= bool(command.route or command.player_attack_action is not None
                        or command.player_attack_weapon is not None or target_enemy_id is not None
                        or set(command.enemy_reactions) - set(combat.enemies))
    if invalid:
        return _integrated_rejected(state, command.command_type, "REJECTED_INVALID_PAYLOAD")
    if phase is SrsCombatPhase.PLAYER_MOVEMENT:
        if command.command_type == "WAIT":
            movement = _apply_wait(state)
        else:
            movement = _apply_move_route(state, command, contracts=contracts, cost_mode=CostMode.TURN_ONLY,
                occupied=frozenset(enemy.position for enemy in combat.enemies.values()))
        if movement.events[0].event_type == MOVE_REJECTED:
            return movement
        advance = finish_integrated_combat_movement(movement.state, contracts=contracts)
        if advance.events[0].event_type == COMBAT_REJECTED:
            return _integrated_rejected(state, "COMBAT_STEP", advance.events[0].payload["outcome"])
        return SrsCommandResult(state=advance.state, events=movement.events + advance.events)
    working = state
    if phase is SrsCombatPhase.PLAYER_ATTACK and target_enemy_id is not None:
        working = replace(state, combat_state=replace(combat, player_attack_target_id=target_enemy_id))
    if phase is SrsCombatPhase.ENEMY_ACTION:
        visible = set(visible_combat_enemy_ids(state))
        command = replace(command, enemy_reactions={enemy_id: reaction for enemy_id, reaction in command.enemy_reactions.items() if enemy_id in visible})
    try:
        result = _apply_combat_step(working, command, contracts=contracts, integrated=True)
    except SrsCombatError:
        return _integrated_rejected(state, command.command_type, "REJECTED_PHASE_ADVANCE_FAILED")
    if result.events[0].event_type == COMBAT_REJECTED:
        return SrsCommandResult(state=state, events=result.events)
    return result


def run_srs_commands(
    state: SrsGameState,
    commands: Sequence[SrsCommand],
    *,
    contracts: SrsContracts,
    cost_mode: CostMode | None = None,
) -> SrsCommandResult:
    resolved_cost_mode = _normalize_cost_mode(cost_mode, contracts=contracts)
    current_state = state
    all_events: list[Any] = []
    for command in commands:
        result = apply_srs_command(current_state, command, contracts=contracts, cost_mode=resolved_cost_mode)
        current_state = result.state
        all_events.extend(result.events)
    return SrsCommandResult(state=current_state, events=tuple(all_events))
