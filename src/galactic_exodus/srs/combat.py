from __future__ import annotations
from dataclasses import replace
from heapq import heappop, heappush
from math import ceil
from typing import Any, Mapping, Sequence
from galactic_exodus.srs.contracts import SrsContracts
from galactic_exodus.srs.log import COMBAT_REJECTED, COMBAT_TRANSITIONED, make_turn_event
from galactic_exodus.srs.model import Direction, Position, SrsCombatPhase, SrsCommand, SrsCommandResult, SrsEnemyCombatState, SrsEnemyReaction, SrsGameState, SrsPlayerAttackAction, SrsPlayerCombatState, SrsWeaponType
from galactic_exodus.srs.geometry import _orthogonal_step_raw_cost, _position_sort_key, _position_to_list, _step_position, enemy_attackable_positions, is_attackable_position, is_impassable_cell
from galactic_exodus.srs.model import SrsCombatError
from galactic_exodus.srs.objects import _spawn_enemy_drop_salvage_object


_PLAYER_ATTACK_WEAPONS = (
    SrsWeaponType.PHOTON_TORPEDO,
    SrsWeaponType.PHASER,
)


_ENEMY_PATH_TIEBREAK_DIRECTIONS = (
    Direction.N,
    Direction.W,
    Direction.E,
    Direction.S,
)



def visible_combat_enemy_ids(state: SrsGameState) -> tuple[str, ...]:
    combat = state.combat_state
    if combat is None:
        return ()
    return tuple(enemy_id for enemy_id, enemy in combat.enemies.items()
                 if enemy.position != state.player_position
                 and enemy.position in state.known_state.discovered_cells)


def _apply_combat_step(
    state: SrsGameState,
    command: SrsCommand,
    *,
    contracts: SrsContracts,
    integrated: bool = False,
) -> SrsCommandResult:
    combat_state = state.combat_state
    if combat_state is None:
        return SrsCommandResult(
            state=state,
            events=(
                make_turn_event(
                    srs_turn=state.srs_turn,
                    event_type=COMBAT_REJECTED,
                    payload={
                        "command_type": command.command_type,
                        "outcome": "REJECTED_NO_COMBAT_STATE",
                    },
                ),
            ),
        )

    player_before = combat_state.player
    phase_from = combat_state.phase
    target_attackable = _player_target_is_attackable(state, available_profiles_only=integrated)
    phase_to = _next_combat_phase(state, target_attackable=target_attackable)
    if integrated and phase_from is SrsCombatPhase.PLAYER_MOVEMENT:
        phase_to = (SrsCombatPhase.PLAYER_ATTACK if combat_state.target_available
                    else SrsCombatPhase.ENEMY_ACTION)
    player_after = player_before
    player_action: Mapping[str, Any] | None = None
    combat_turn_after = combat_state.combat_turn
    enemy_actions: tuple[Mapping[str, Any], ...] = ()
    enemy_states = combat_state.enemies
    player_attack_target_id = combat_state.player_attack_target_id

    try:
        if phase_from is SrsCombatPhase.PLAYER_ATTACK:
            state, enemy_states, player_after, player_action = _resolve_player_attack_phase(state, command)
        elif phase_from is SrsCombatPhase.ENEMY_ACTION:
            state, enemy_states, player_after, enemy_actions = _resolve_enemy_action_phase(
                state,
                command,
                contracts=contracts,
                integrated=integrated,
            )
            combat_turn_after += 1
            player_after = _recover_player_energy(player_after)
        if player_attack_target_id not in enemy_states:
            player_attack_target_id = None
    except SrsCombatError as exc:
        return SrsCommandResult(
            state=state,
            events=(
                make_turn_event(
                    srs_turn=state.srs_turn,
                    event_type=COMBAT_REJECTED,
                    payload={
                        "command_type": command.command_type,
                        "phase": phase_from.value,
                        "outcome": str(exc),
                    },
                ),
            ),
        )

    updated_state = replace(
        state,
        player_state=player_after,
        combat_state=replace(
            combat_state,
            enemies=enemy_states,
            player=player_after,
            phase=phase_to,
            combat_turn=combat_turn_after,
            player_attack_target_id=player_attack_target_id,
        ),
    )
    return SrsCommandResult(
        state=updated_state,
        events=(
            make_turn_event(
                srs_turn=state.srs_turn,
                event_type=COMBAT_TRANSITIONED,
                payload={
                    "command_type": command.command_type,
                    "phase_from": phase_from.value,
                    "phase_to": phase_to.value,
                    "combat_turn_before": combat_state.combat_turn,
                    "combat_turn_after": combat_turn_after,
                    "enemy_presence": combat_state.enemy_presence,
                    "target_available": combat_state.target_available,
                    "target_attackable": target_attackable,
                    "player_action": player_action,
                    "enemy_actions": enemy_actions,
                    "player_durability_before": player_before.durability,
                    "player_durability_after": player_after.durability,
                    "player_energy_before": player_before.energy,
                    "player_energy_after": player_after.energy,
                    "player_torpedo_ammo_before": player_before.photon_torpedo_ammo,
                    "player_torpedo_ammo_after": player_after.photon_torpedo_ammo,
                    "outcome": "ACCEPTED",
                },
            ),
        ),
    )


def _resolve_player_attack_phase(
    state: SrsGameState,
    command: SrsCommand,
) -> tuple[SrsGameState, Mapping[str, SrsEnemyCombatState], SrsPlayerCombatState, Mapping[str, Any]]:
    combat_state = state.combat_state
    if combat_state is None:
        raise SrsCombatError("combat_state is required for player attack resolution")

    action = command.player_attack_action or SrsPlayerAttackAction.SKIP
    payload: dict[str, Any] = {
        "selected_action": action.value,
        "selected_weapon": None if command.player_attack_weapon is None else command.player_attack_weapon.value,
        "target_enemy_id": combat_state.player_attack_target_id,
        "attack_executed": False,
        "damage_applied": 0,
        "resource_cost": 0,
        "resource_type": None,
        "target_destroyed": False,
    }
    if action is SrsPlayerAttackAction.SKIP:
        return state, combat_state.enemies, combat_state.player, payload
    if not combat_state.target_available:
        raise SrsCombatError("REJECTED_TARGET_UNAVAILABLE")
    if command.player_attack_weapon is None:
        raise SrsCombatError("REJECTED_ATTACK_WEAPON_REQUIRED")

    weapon_profile = combat_state.weapon_profiles.get(command.player_attack_weapon)
    if weapon_profile is None or weapon_profile.damage is None:
        raise SrsCombatError("REJECTED_INVALID_ATTACK_WEAPON")

    target_enemy_id = combat_state.player_attack_target_id
    target_enemy = combat_state.enemies[target_enemy_id]
    if not is_attackable_position(
        state,
        attacker=state.player_position,
        target=target_enemy.position,
        weapon_type=command.player_attack_weapon,
    ):
        raise SrsCombatError("REJECTED_TARGET_NOT_ATTACKABLE")

    player = combat_state.player
    if weapon_profile.ammo_cost > 0:
        if player.photon_torpedo_ammo < weapon_profile.ammo_cost:
            raise SrsCombatError("REJECTED_INSUFFICIENT_TORPEDO_AMMO")
        player = replace(
            player,
            photon_torpedo_ammo=player.photon_torpedo_ammo - weapon_profile.ammo_cost,
        )
        payload["resource_cost"] = weapon_profile.ammo_cost
        payload["resource_type"] = "PHOTON_TORPEDO_AMMO"
    if weapon_profile.energy_cost > 0:
        if player.energy < weapon_profile.energy_cost:
            raise SrsCombatError("REJECTED_INSUFFICIENT_PHASER_ENERGY")
        player = replace(
            player,
            energy=player.energy - weapon_profile.energy_cost,
        )
        payload["resource_cost"] = weapon_profile.energy_cost
        payload["resource_type"] = "ENERGY"

    updated_enemies = dict(combat_state.enemies)
    remaining_durability = target_enemy.durability - weapon_profile.damage
    payload["attack_executed"] = True
    payload["damage_applied"] = weapon_profile.damage
    if remaining_durability <= 0:
        del updated_enemies[target_enemy_id]
        payload["target_destroyed"] = True
        if target_enemy.drop_salvage:
            state, salvage_drop = _spawn_enemy_drop_salvage_object(
                state,
                enemy=target_enemy,
            )
            payload["salvage_drop"] = salvage_drop
    else:
        updated_enemies[target_enemy_id] = replace(target_enemy, durability=remaining_durability)
        payload["target_remaining_durability"] = remaining_durability
    return state, updated_enemies, player, payload


def _player_target_is_attackable(
    state: SrsGameState, *, available_profiles_only: bool = False,
) -> bool:
    combat_state = state.combat_state
    if combat_state is None or not combat_state.target_available:
        return False

    enemy = combat_state.enemies[combat_state.player_attack_target_id]
    return any(
        is_attackable_position(
            state,
            attacker=state.player_position,
            target=enemy.position,
            weapon_type=weapon_type,
        )
        for weapon_type in _PLAYER_ATTACK_WEAPONS
        if not available_profiles_only or weapon_type in combat_state.weapon_profiles
    )


def _next_combat_phase(
    state: SrsGameState,
    *,
    target_attackable: bool,
) -> SrsCombatPhase:
    combat_state = state.combat_state
    if combat_state is None:
        raise SrsCombatError("combat_state is required for combat phase transitions")
    if combat_state.phase is SrsCombatPhase.PLAYER_MOVEMENT:
        if combat_state.enemy_presence and target_attackable:
            return SrsCombatPhase.PLAYER_ATTACK
        return SrsCombatPhase.ENEMY_ACTION
    if combat_state.phase is SrsCombatPhase.PLAYER_ATTACK:
        return SrsCombatPhase.ENEMY_ACTION
    return SrsCombatPhase.PLAYER_MOVEMENT


def _recover_player_energy(player: SrsPlayerCombatState) -> SrsPlayerCombatState:
    return replace(
        player,
        energy=min(player.energy_capacity, player.energy + player.energy_recovery),
    )


def _resolve_enemy_attack_reaction(
    state: SrsGameState,
    *,
    command: SrsCommand,
    enemy: SrsEnemyCombatState,
) -> tuple[SrsPlayerCombatState, SrsEnemyCombatState | None, Mapping[str, Any]]:
    combat_state = state.combat_state
    if combat_state is None:
        raise SrsCombatError("combat_state is required for enemy reaction resolution")

    selected_reaction = command.enemy_reactions.get(enemy.enemy_id, SrsEnemyReaction.DEFEND)
    counterattack_available = _counterattack_available(state, enemy=enemy)
    resolved_reaction = selected_reaction
    if selected_reaction is SrsEnemyReaction.COUNTERATTACK and not counterattack_available:
        resolved_reaction = SrsEnemyReaction.DEFEND

    damage_to_player = enemy.attack_damage
    player = combat_state.player
    updated_enemy: SrsEnemyCombatState | None = enemy
    counterattack_damage = 0
    if resolved_reaction is SrsEnemyReaction.DEFEND:
        damage_to_player = ceil(enemy.attack_damage * 0.5)
    else:
        phaser_profile = combat_state.weapon_profiles[SrsWeaponType.PHASER]
        player = replace(
            player,
            energy=player.energy - phaser_profile.energy_cost,
        )
        counterattack_damage = phaser_profile.damage or 0
        remaining_enemy_durability = enemy.durability - counterattack_damage
        if remaining_enemy_durability <= 0:
            updated_enemy = None
        else:
            updated_enemy = replace(enemy, durability=remaining_enemy_durability)

    player = replace(
        player,
        durability=max(0, player.durability - damage_to_player),
    )
    reaction_payload: dict[str, Any] = {
        "selected_reaction": selected_reaction.value,
        "resolved_reaction": resolved_reaction.value,
        "counterattack_available": counterattack_available,
        "fallback_to_defend": (
            selected_reaction is SrsEnemyReaction.COUNTERATTACK
            and resolved_reaction is SrsEnemyReaction.DEFEND
        ),
        "damage_to_player": damage_to_player,
        "counterattack_damage": counterattack_damage,
        "enemy_destroyed": updated_enemy is None,
    }
    return player, updated_enemy, reaction_payload


def _counterattack_available(
    state: SrsGameState,
    *,
    enemy: SrsEnemyCombatState,
) -> bool:
    combat_state = state.combat_state
    if combat_state is None:
        raise SrsCombatError("combat_state is required for counterattack checks")
    phaser_profile = combat_state.weapon_profiles.get(SrsWeaponType.PHASER)
    if phaser_profile is None:
        raise SrsCombatError("missing weapon profile: PHASER")
    if combat_state.player.energy < phaser_profile.energy_cost:
        return False
    return is_attackable_position(
        state,
        attacker=state.player_position,
        target=enemy.position,
        weapon_type=SrsWeaponType.PHASER,
    )


def _resolve_enemy_action_phase(
    state: SrsGameState,
    command: SrsCommand,
    *,
    contracts: SrsContracts,
    integrated: bool = False,
) -> tuple[SrsGameState, Mapping[str, Any], SrsPlayerCombatState, tuple[Mapping[str, Any], ...]]:
    combat_state = state.combat_state
    if combat_state is None:
        raise SrsCombatError("combat_state is required for enemy action resolution")

    updated_enemies = dict(combat_state.enemies)
    player = combat_state.player
    actions = []
    attackable_positions = enemy_attackable_positions(state)
    updated_state = state
    for enemy_id in tuple(updated_enemies):
        enemy = updated_enemies.get(enemy_id)
        if enemy is None:
            continue
        working_state = replace(
            updated_state,
            combat_state=replace(
                combat_state,
                enemies=updated_enemies,
                player=player,
                player_attack_target_id=(
                    combat_state.player_attack_target_id
                    if combat_state.player_attack_target_id in updated_enemies
                    else None
                ),
            ),
        )
        updated_state, updated_enemy, player, action = _resolve_enemy_action(
            working_state,
            command=command,
            enemy=enemy,
            attackable_positions=attackable_positions,
            contracts=contracts,
            integrated=integrated,
        )
        if updated_enemy is None:
            del updated_enemies[enemy_id]
        else:
            updated_enemies[enemy_id] = updated_enemy
        actions.append(action)

    return updated_state, updated_enemies, player, tuple(actions)


def _resolve_enemy_action(
    state: SrsGameState,
    *,
    command: SrsCommand,
    enemy: SrsEnemyCombatState,
    attackable_positions: Sequence[Position],
    contracts: SrsContracts,
    integrated: bool = False,
) -> tuple[SrsGameState, SrsEnemyCombatState | None, SrsPlayerCombatState, Mapping[str, Any]]:
    combat_state = state.combat_state
    if combat_state is None:
        raise SrsCombatError("combat_state is required for enemy action resolution")

    can_attack_before_move = is_attackable_position(
        state,
        attacker=enemy.position,
        target=state.player_position,
        weapon_type=SrsWeaponType.ENEMY_WEAPON,
    )
    if can_attack_before_move:
        player_after, enemy_after, reaction = _resolve_enemy_attack_reaction(
            state,
            command=command,
            enemy=enemy,
        )
        if enemy_after is None and enemy.drop_salvage:
            state, salvage_drop = _spawn_enemy_drop_salvage_object(state, enemy=enemy)
            reaction = dict(reaction)
            reaction["salvage_drop"] = salvage_drop
        return state, enemy_after, player_after, {
            "enemy_id": enemy.enemy_id,
            "start_position": _position_to_list(enemy.position),
            "target_attackable_position": _position_to_list(enemy.position),
            "planned_path": [],
            "moved_path": [],
            "final_position": _position_to_list(enemy.position),
            "movement_power": enemy.movement_power,
            "movement_cost": 0,
            "attacked_player": True,
            "can_attack_before_move": True,
            "can_attack_after_move": True,
            "reaction": reaction,
        }

    planned_target, planned_path, movement_cost = _select_enemy_path_to_attack_position(
        state,
        start=enemy.position,
        attackable_positions=attackable_positions,
        contracts=contracts,
        occupied=(
            frozenset(e.position for e in combat_state.enemies.values() if e.enemy_id != enemy.enemy_id)
            if integrated else frozenset()
        ),
    )
    moved_path = planned_path[: enemy.movement_power]
    final_position = enemy.position if not moved_path else moved_path[-1]
    updated_enemy = replace(enemy, position=final_position)
    can_attack_after_move = is_attackable_position(
        state,
        attacker=final_position,
        target=state.player_position,
        weapon_type=SrsWeaponType.ENEMY_WEAPON,
    )
    return state, updated_enemy, combat_state.player, {
        "enemy_id": enemy.enemy_id,
        "start_position": _position_to_list(enemy.position),
        "target_attackable_position": None if planned_target is None else _position_to_list(planned_target),
        "planned_path": [_position_to_list(position) for position in planned_path],
        "moved_path": [_position_to_list(position) for position in moved_path],
        "final_position": _position_to_list(final_position),
        "movement_power": enemy.movement_power,
        "movement_cost": movement_cost,
        "attacked_player": False,
        "can_attack_before_move": False,
        "can_attack_after_move": can_attack_after_move,
        "reaction": None,
    }


def _select_enemy_path_to_attack_position(
    state: SrsGameState,
    *,
    start: Position,
    attackable_positions: Sequence[Position],
    contracts: SrsContracts,
    occupied: frozenset[Position] = frozenset(),
) -> tuple[Position | None, tuple[Position, ...], int]:
    if not state.actual_map.contains(start):
        raise SrsCombatError(f"enemy position out of bounds: {start}")

    best_paths = _dijkstra_enemy_paths(state, start=start, contracts=contracts, occupied=occupied)
    best_target: Position | None = None
    best_path: tuple[Position, ...] = ()
    best_cost: int | None = None
    for target in attackable_positions:
        if target == start:
            continue
        candidate = best_paths.get(target)
        if candidate is None:
            continue
        candidate_cost, candidate_path = candidate
        target_key = _position_sort_key(target)
        best_target_key = None if best_target is None else _position_sort_key(best_target)
        if best_cost is None or (candidate_cost, target_key) < (best_cost, best_target_key):
            best_target = target
            best_path = candidate_path
            best_cost = candidate_cost

    if best_target is None or best_cost is None:
        return None, (), 0
    return best_target, best_path, best_cost


def _dijkstra_enemy_paths(
    state: SrsGameState,
    *,
    start: Position,
    contracts: SrsContracts,
    occupied: frozenset[Position] = frozenset(),
) -> Mapping[Position, tuple[int, tuple[Position, ...]]]:
    best_paths: dict[Position, tuple[int, tuple[tuple[int, int], ...], tuple[Position, ...]]] = {
        start: (0, (), ())
    }
    frontier: list[tuple[int, tuple[tuple[int, int], ...], Position]] = [(0, (), start)]

    while frontier:
        current_cost, current_path_key, current_position = heappop(frontier)
        recorded_cost, recorded_path_key, recorded_path = best_paths[current_position]
        if (current_cost, current_path_key) != (recorded_cost, recorded_path_key):
            continue

        for direction in _ENEMY_PATH_TIEBREAK_DIRECTIONS:
            next_position = _step_position(current_position, direction)
            if next_position == state.player_position or next_position in occupied:
                continue
            if not state.actual_map.contains(next_position):
                continue
            if is_impassable_cell(state, next_position):
                continue

            step_cost = _orthogonal_step_raw_cost(
                state.actual_map.cell_at(next_position),
                contracts=contracts,
            )
            next_path = recorded_path + (next_position,)
            next_path_key = current_path_key + (_position_sort_key(next_position),)
            candidate = (current_cost + step_cost, next_path_key, next_path)
            existing = best_paths.get(next_position)
            if existing is not None and candidate[:2] >= existing[:2]:
                continue
            best_paths[next_position] = candidate
            heappush(frontier, (candidate[0], candidate[1], next_position))

    return {
        position: (cost, path)
        for position, (cost, _path_key, path) in best_paths.items()
    }
