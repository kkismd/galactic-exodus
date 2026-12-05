from __future__ import annotations
from dataclasses import replace
from typing import Any, Mapping
from galactic_exodus.srs.contracts import SrsContracts
from galactic_exodus.srs.log import INTERACT_ACCEPTED, INTERACT_REJECTED, OBJECT_CONSUMED, STATION_ACTIVATED, make_turn_event
from galactic_exodus.srs.model import SrsBaseUpgrade, Position, SrsActualMap, SrsCell, SrsCommand, SrsCommandResult, SrsEnemyCombatState, SrsEnemyTier, SrsGameState, SrsObjectType, SrsObjectState, SrsPlayerCombatState, SrsSalvageChoice, SrsPersistentState
from galactic_exodus.srs.model import SrsCombatError, SrsInteractionError, _current_player_state, _replace_player_state
from galactic_exodus.srs.geometry import _position_to_list


_RESOURCE_CACHE_FUEL_RESTORE = 3


_SALVAGE_BASE_VALUE = 1


_SUPPORTED_SALVAGE_RECOVERY_CHOICES = frozenset(
    {
        SrsSalvageChoice.RECOVER_ENERGY,
        SrsSalvageChoice.RECOVER_PHOTON_TORPEDO_AMMO,
        SrsSalvageChoice.STORE_ONLY,
    }
)


_SALVAGE_BASE_RECOVERY = {
    SrsSalvageChoice.RECOVER_ENERGY: 2,
    SrsSalvageChoice.RECOVER_PHOTON_TORPEDO_AMMO: 1,
    SrsSalvageChoice.STORE_ONLY: 0,
}


_SALVAGE_DROP_VALUES = {
    SrsEnemyTier.TIER1: 1,
    SrsEnemyTier.TIER2: 1,
    SrsEnemyTier.TIER3: 2,
    SrsEnemyTier.TIER4: 3,
}


_SALVAGE_DROP_RECOVERY = {
    SrsEnemyTier.TIER1: {
        SrsSalvageChoice.RECOVER_ENERGY: 2,
        SrsSalvageChoice.RECOVER_PHOTON_TORPEDO_AMMO: 1,
        SrsSalvageChoice.STORE_ONLY: 0,
    },
    SrsEnemyTier.TIER2: {
        SrsSalvageChoice.RECOVER_ENERGY: 2,
        SrsSalvageChoice.RECOVER_PHOTON_TORPEDO_AMMO: 1,
        SrsSalvageChoice.STORE_ONLY: 0,
    },
    SrsEnemyTier.TIER3: {
        SrsSalvageChoice.RECOVER_ENERGY: 3,
        SrsSalvageChoice.RECOVER_PHOTON_TORPEDO_AMMO: 1,
        SrsSalvageChoice.STORE_ONLY: 0,
    },
    SrsEnemyTier.TIER4: {
        SrsSalvageChoice.RECOVER_ENERGY: 4,
        SrsSalvageChoice.RECOVER_PHOTON_TORPEDO_AMMO: 2,
        SrsSalvageChoice.STORE_ONLY: 0,
    },
}


_BASE_UPGRADE_COSTS = {
    SrsBaseUpgrade.PHASER_POWER: 4,
    SrsBaseUpgrade.PHOTON_TORPEDO_POWER: 5,
    SrsBaseUpgrade.ENERGY_CAPACITY: 3,
    SrsBaseUpgrade.PHOTON_TORPEDO_AMMO_CAPACITY: 3,
    SrsBaseUpgrade.DEFENSE: 4,
    SrsBaseUpgrade.EVASION: 4,
}


_ENEMY_DROP_REWARD_SOURCE = "ENEMY_DROP"


_MAP_PICKUP_REWARD_SOURCE = "MAP_PICKUP"


_ENEMY_DROP_SKIP_OCCUPIED_CELL = "OCCUPIED_CELL"


_ENEMY_DROP_SKIP_OBJECT_ID_COLLISION = "OBJECT_ID_COLLISION"



def _apply_interact(
    state: SrsGameState,
    command: SrsCommand,
    *,
    contracts: SrsContracts,
) -> SrsCommandResult:
    target_object_id = command.target_object_id
    if target_object_id is None:
        raise SrsInteractionError("INTERACT requires a target_object_id")

    object_state = state.objects.get(target_object_id)
    if object_state is None:
        return _rejected_interaction_result(
            state,
            object_id=target_object_id,
            outcome="REJECTED_UNKNOWN_OBJECT",
        )

    interaction_contract = _interaction_contract_for_object_type(object_state.object_type, contracts=contracts)
    if interaction_contract is None:
        return _rejected_interaction_result(
            state,
            object_id=target_object_id,
            object_state=object_state,
            outcome="REJECTED_UNSUPPORTED_OBJECT",
        )
    if not _is_valid_interaction_range(state.player_position, object_state.position, interaction_contract["range"]):
        return _rejected_interaction_result(
            state,
            object_id=target_object_id,
            object_state=object_state,
            outcome="REJECTED_WRONG_RANGE",
        )

    if object_state.object_type in {SrsObjectType.RESOURCE_CACHE, SrsObjectType.SALVAGE} and _is_consumed_object(state, object_state):
        return _rejected_interaction_result(
            state,
            object_id=target_object_id,
            object_state=object_state,
            outcome="REJECTED_ALREADY_CONSUMED",
        )

    if object_state.object_type is SrsObjectType.RESOURCE_CACHE:
        return _apply_resource_cache_interaction(state, object_state, interaction_contract)
    if object_state.object_type is SrsObjectType.STATION:
        return _apply_station_interaction(
            state,
            object_state,
            interaction_contract,
            base_upgrade_choice=command.base_upgrade_choice,
        )
    if object_state.object_type is SrsObjectType.SALVAGE:
        return _apply_salvage_interaction(
            state,
            object_state,
            interaction_contract,
            salvage_choice=command.salvage_choice,
        )

    return _rejected_interaction_result(
        state,
        object_id=target_object_id,
        object_state=object_state,
        outcome="REJECTED_UNSUPPORTED_OBJECT",
    )


def _apply_resource_cache_interaction(
    state: SrsGameState,
    object_state: SrsObjectState,
    interaction_contract: Mapping[str, Any],
) -> SrsCommandResult:
    fuel_before = state.fuel
    fuel_after = min(state.max_fuel, fuel_before + _RESOURCE_CACHE_FUEL_RESTORE)
    fuel_delta = fuel_after - fuel_before
    if fuel_delta == 0:
        return _rejected_interaction_result(
            state,
            object_id=object_state.object_id,
            object_state=object_state,
            outcome="REJECTED_NO_EFFECT",
        )

    next_turn = state.srs_turn + 1
    updated_state = _accepted_interaction_state(
        state,
        fuel_after=fuel_after,
        next_turn=next_turn,
        object_state=replace(object_state, consumed=True),
        consumed_object_id=object_state.object_id,
    )
    events = (
        _interaction_event(
            srs_turn=next_turn,
            event_type=INTERACT_ACCEPTED,
            object_state=object_state,
            interaction_contract=interaction_contract,
            fuel_before=fuel_before,
            fuel_after=fuel_after,
            fuel_delta=fuel_delta,
            outcome="ACCEPTED",
        ),
        make_turn_event(
            srs_turn=next_turn,
            event_type=OBJECT_CONSUMED,
            payload={
                "object_id": object_state.object_id,
                "object_type": object_state.object_type.value,
                "fuel_restore": _RESOURCE_CACHE_FUEL_RESTORE,
                "fuel_before": fuel_before,
                "fuel_after": fuel_after,
                "fuel_delta": fuel_delta,
                "consumed": True,
            },
        ),
    )
    return SrsCommandResult(state=updated_state, events=events)


def _apply_station_interaction(
    state: SrsGameState,
    object_state: SrsObjectState,
    interaction_contract: Mapping[str, Any],
    *,
    base_upgrade_choice: SrsBaseUpgrade | None,
) -> SrsCommandResult:
    player_before = _current_player_state(state)
    fuel_before = state.fuel
    fuel_after = state.max_fuel
    fuel_delta = fuel_after - fuel_before
    available_upgrades = [
        upgrade.value
        for upgrade, cost in _BASE_UPGRADE_COSTS.items()
        if player_before.salvage >= cost
    ]
    player_after_recovery = replace(
        player_before,
        durability=player_before.durability_capacity,
        energy=player_before.energy_capacity,
        photon_torpedo_ammo=player_before.photon_torpedo_ammo_capacity,
    )
    player_after_upgrade = player_after_recovery
    applied_upgrade = None
    salvage_spent = 0
    if base_upgrade_choice is not None:
        try:
            player_after_upgrade, salvage_spent, applied_upgrade = _apply_base_upgrade_choice(
                player_after_recovery,
                upgrade=base_upgrade_choice,
            )
        except SrsInteractionError:
            return _rejected_interaction_result(
                state,
                object_id=object_state.object_id,
                object_state=object_state,
                outcome="REJECTED_UPGRADE_UNAVAILABLE",
            )

    next_turn = state.srs_turn + 1
    updated_state = _accepted_interaction_state(
        state,
        fuel_after=fuel_after,
        next_turn=next_turn,
        object_state=replace(object_state, activated=True),
        activated_object_id=object_state.object_id,
    )
    updated_state = _replace_player_state(updated_state, player_after_upgrade)
    events = (
        _interaction_event(
            srs_turn=next_turn,
            event_type=INTERACT_ACCEPTED,
            object_state=object_state,
            interaction_contract=interaction_contract,
            fuel_before=fuel_before,
            fuel_after=fuel_after,
            fuel_delta=fuel_delta,
            outcome="ACCEPTED",
            player_before=player_before,
            player_after=player_after_upgrade,
            extra_payload={
                "available_upgrades": available_upgrades,
                "selected_upgrade": None if base_upgrade_choice is None else base_upgrade_choice.value,
                "applied_upgrade": applied_upgrade,
                "salvage_spent": salvage_spent,
            },
        ),
        make_turn_event(
            srs_turn=next_turn,
            event_type=STATION_ACTIVATED,
            payload={
                "object_id": object_state.object_id,
                "object_type": object_state.object_type.value,
                "fuel_before": fuel_before,
                "fuel_after": fuel_after,
                "fuel_delta": fuel_delta,
                "activated": True,
                "reusable": True,
                "player_durability_before": player_before.durability,
                "player_durability_after": player_after_upgrade.durability,
                "player_energy_before": player_before.energy,
                "player_energy_after": player_after_upgrade.energy,
                "player_torpedo_ammo_before": player_before.photon_torpedo_ammo,
                "player_torpedo_ammo_after": player_after_upgrade.photon_torpedo_ammo,
                "salvage_before": player_before.salvage,
                "salvage_after": player_after_upgrade.salvage,
                "available_upgrades": available_upgrades,
                "selected_upgrade": None if base_upgrade_choice is None else base_upgrade_choice.value,
                "applied_upgrade": applied_upgrade,
                "salvage_spent": salvage_spent,
            },
        ),
    )
    return SrsCommandResult(state=updated_state, events=events)


def _spawn_enemy_drop_salvage_object(
    state: SrsGameState,
    *,
    enemy: SrsEnemyCombatState,
) -> tuple[SrsGameState, Mapping[str, Any]]:
    cell = state.actual_map.cell_at(enemy.position)
    payload = {
        "reward_source": _ENEMY_DROP_REWARD_SOURCE,
        "object_id": _enemy_drop_object_id(enemy.enemy_id),
        "position": _position_to_list(enemy.position),
        "enemy_id": enemy.enemy_id,
        "enemy_tier": enemy.tier.value,
        "salvage_value": _SALVAGE_DROP_VALUES[enemy.tier],
    }
    if cell.object_id is not None:
        return state, payload | {
            "spawned": False,
            "skip_reason": _ENEMY_DROP_SKIP_OCCUPIED_CELL,
        }

    object_id = _enemy_drop_object_id(enemy.enemy_id)
    if object_id in state.objects:
        return state, payload | {
            "spawned": False,
            "skip_reason": _ENEMY_DROP_SKIP_OBJECT_ID_COLLISION,
        }
    object_state = SrsObjectState(
        object_id=object_id,
        object_type=SrsObjectType.SALVAGE,
        position=enemy.position,
        metadata={
            "reward_source": _ENEMY_DROP_REWARD_SOURCE,
            "dropped_by_enemy_id": enemy.enemy_id,
            "dropped_by_enemy_tier": enemy.tier.value,
            "salvage_value": _SALVAGE_DROP_VALUES[enemy.tier],
        },
    )
    return _state_with_added_object(state, object_state=object_state), payload | {"spawned": True}


def _enemy_drop_object_id(enemy_id: str) -> str:
    return f"enemy-drop-salvage-{enemy_id}"


def _state_with_added_object(
    state: SrsGameState,
    *,
    object_state: SrsObjectState,
) -> SrsGameState:
    rows = [list(row) for row in state.actual_map.cells]
    current_cell = state.actual_map.cell_at(object_state.position)
    rows[object_state.position.y][object_state.position.x] = SrsCell(
        terrain=current_cell.terrain,
        object_id=object_state.object_id,
        actor_id=current_cell.actor_id,
        warp_flags=current_cell.warp_flags,
    )
    actual_map = SrsActualMap(
        width=state.actual_map.width,
        height=state.actual_map.height,
        cells=tuple(tuple(row) for row in rows),
    )
    known_cells = dict(state.known_state.known_cells)
    if object_state.position in known_cells:
        known_cells[object_state.position] = actual_map.cell_at(object_state.position)
    return replace(
        state,
        actual_map=actual_map,
        known_state=replace(state.known_state, known_cells=known_cells),
        objects={
            **state.objects,
            object_state.object_id: object_state,
        },
    )


def _salvage_reward_profile(
    object_state: SrsObjectState,
) -> tuple[str, int, Mapping[SrsSalvageChoice, int]]:
    reward_source = object_state.metadata.get("reward_source")
    if reward_source == _ENEMY_DROP_REWARD_SOURCE:
        enemy_tier = SrsEnemyTier(object_state.metadata["dropped_by_enemy_tier"])
        salvage_value = int(object_state.metadata["salvage_value"])
        return reward_source, salvage_value, _SALVAGE_DROP_RECOVERY[enemy_tier]
    return _MAP_PICKUP_REWARD_SOURCE, _SALVAGE_BASE_VALUE, _SALVAGE_BASE_RECOVERY


def _apply_salvage_interaction(
    state: SrsGameState,
    object_state: SrsObjectState,
    interaction_contract: Mapping[str, Any],
    *,
    salvage_choice: SrsSalvageChoice | None,
) -> SrsCommandResult:
    player_before = _current_player_state(state)
    try:
        reward_source, salvage_value, recovery_amounts = _salvage_reward_profile(object_state)
        resolved_choice = _resolve_salvage_choice(
            salvage_choice,
            error_type=SrsInteractionError,
        )
        player_after, salvage_reward = _apply_salvage_reward_to_player(
            player_before,
            salvage_value=salvage_value,
            resolved_choice=resolved_choice,
            recovery_amounts=recovery_amounts,
            source=reward_source,
        )
    except SrsInteractionError as exc:
        return _rejected_interaction_result(
            state,
            object_id=object_state.object_id,
            object_state=object_state,
            outcome=str(exc),
        )
    next_turn = state.srs_turn + 1
    updated_state = _accepted_interaction_state(
        state,
        fuel_after=state.fuel,
        next_turn=next_turn,
        object_state=replace(object_state, consumed=True),
        consumed_object_id=object_state.object_id,
    )
    updated_state = _replace_player_state(updated_state, player_after)
    events = (
        _interaction_event(
            srs_turn=next_turn,
            event_type=INTERACT_ACCEPTED,
            object_state=object_state,
            interaction_contract=interaction_contract,
            fuel_before=state.fuel,
            fuel_after=state.fuel,
            fuel_delta=0,
            outcome="ACCEPTED",
            player_before=player_before,
            player_after=player_after,
            extra_payload=salvage_reward,
        ),
        make_turn_event(
            srs_turn=next_turn,
            event_type=OBJECT_CONSUMED,
            payload={
                "object_id": object_state.object_id,
                "object_type": object_state.object_type.value,
                "consumed": True,
                "outcome": "ACCEPTED",
                **salvage_reward,
            },
        ),
    )
    return SrsCommandResult(state=updated_state, events=events)


def _apply_salvage_reward_to_player(
    player: SrsPlayerCombatState,
    *,
    salvage_value: int,
    resolved_choice: SrsSalvageChoice,
    recovery_amounts: Mapping[SrsSalvageChoice, int],
    source: str,
) -> tuple[SrsPlayerCombatState, Mapping[str, Any]]:
    recovery_amount = recovery_amounts[resolved_choice]
    durability_before = player.durability
    energy_before = player.energy
    ammo_before = player.photon_torpedo_ammo

    updated_player = player
    if resolved_choice is SrsSalvageChoice.RECOVER_ENERGY:
        updated_player = replace(
            updated_player,
            energy=min(updated_player.energy_capacity, updated_player.energy + recovery_amount),
        )
    elif resolved_choice is SrsSalvageChoice.RECOVER_PHOTON_TORPEDO_AMMO:
        updated_player = replace(
            updated_player,
            photon_torpedo_ammo=min(
                updated_player.photon_torpedo_ammo_capacity,
                updated_player.photon_torpedo_ammo + recovery_amount,
            ),
        )

    updated_player = replace(updated_player, salvage=updated_player.salvage + salvage_value)
    return updated_player, {
        "reward_source": source,
        "salvage_value": salvage_value,
        "salvage_before": player.salvage,
        "salvage_after": updated_player.salvage,
        "selected_salvage_choice": resolved_choice.value,
        "durability_before": durability_before,
        "durability_after": updated_player.durability,
        "durability_delta": updated_player.durability - durability_before,
        "energy_before": energy_before,
        "energy_after": updated_player.energy,
        "energy_delta": updated_player.energy - energy_before,
        "photon_torpedo_ammo_before": ammo_before,
        "photon_torpedo_ammo_after": updated_player.photon_torpedo_ammo,
        "photon_torpedo_ammo_delta": updated_player.photon_torpedo_ammo - ammo_before,
    }


def _resolve_salvage_choice(
    choice: SrsSalvageChoice | None,
    *,
    error_type: type[SrsInteractionError] | type[SrsCombatError],
) -> SrsSalvageChoice:
    if choice is None:
        return SrsSalvageChoice.STORE_ONLY
    if choice in _SUPPORTED_SALVAGE_RECOVERY_CHOICES:
        return choice
    raise error_type("REJECTED_UNSUPPORTED_SALVAGE_CHOICE")


def _apply_base_upgrade_choice(
    player: SrsPlayerCombatState,
    *,
    upgrade: SrsBaseUpgrade,
) -> tuple[SrsPlayerCombatState, int, str]:
    cost = _BASE_UPGRADE_COSTS[upgrade]
    if player.salvage < cost:
        raise SrsInteractionError(f"insufficient salvage for base upgrade: {upgrade.value}")

    updated_player = replace(player, salvage=player.salvage - cost)
    if upgrade is SrsBaseUpgrade.PHASER_POWER:
        updated_player = replace(updated_player, phaser_power=updated_player.phaser_power + 1)
    elif upgrade is SrsBaseUpgrade.PHOTON_TORPEDO_POWER:
        updated_player = replace(updated_player, photon_torpedo_power=updated_player.photon_torpedo_power + 1)
    elif upgrade is SrsBaseUpgrade.ENERGY_CAPACITY:
        updated_player = replace(
            updated_player,
            energy_capacity=updated_player.energy_capacity + 1,
            energy=updated_player.energy + 1,
        )
    elif upgrade is SrsBaseUpgrade.PHOTON_TORPEDO_AMMO_CAPACITY:
        updated_player = replace(
            updated_player,
            photon_torpedo_ammo_capacity=updated_player.photon_torpedo_ammo_capacity + 1,
            photon_torpedo_ammo=updated_player.photon_torpedo_ammo + 1,
        )
    elif upgrade is SrsBaseUpgrade.DEFENSE:
        updated_player = replace(updated_player, defense=updated_player.defense + 1)
    elif upgrade is SrsBaseUpgrade.EVASION:
        updated_player = replace(updated_player, evasion=updated_player.evasion + 1)

    return updated_player, cost, upgrade.value


def _accepted_interaction_state(
    state: SrsGameState,
    *,
    fuel_after: int,
    next_turn: int,
    object_state: SrsObjectState,
    consumed_object_id: str | None = None,
    activated_object_id: str | None = None,
) -> SrsGameState:
    objects = dict(state.objects)
    objects[object_state.object_id] = object_state
    consumed_object_ids = set(state.persistent_state.consumed_object_ids)
    activated_object_ids = set(state.persistent_state.activated_object_ids)
    if consumed_object_id is not None:
        consumed_object_ids.add(consumed_object_id)
    if activated_object_id is not None:
        activated_object_ids.add(activated_object_id)
    persistent_state = replace(
        state.persistent_state,
        consumed_object_ids=frozenset(consumed_object_ids),
        activated_object_ids=frozenset(activated_object_ids),
    )
    return replace(
        state,
        objects=objects,
        persistent_state=persistent_state,
        srs_turn=next_turn,
        fuel=fuel_after,
    )


def _rejected_interaction_result(
    state: SrsGameState,
    *,
    object_id: str,
    outcome: str,
    object_state: SrsObjectState | None = None,
) -> SrsCommandResult:
    event = _interaction_event(
        srs_turn=state.srs_turn,
        event_type=INTERACT_REJECTED,
        object_state=object_state,
        interaction_contract=None,
        fuel_before=state.fuel,
        fuel_after=state.fuel,
        fuel_delta=0,
        outcome=outcome,
        object_id=object_id,
    )
    return SrsCommandResult(state=state, events=(event,))


def _interaction_event(
    *,
    srs_turn: int,
    event_type: str,
    object_state: SrsObjectState | None,
    interaction_contract: Mapping[str, Any] | None,
    fuel_before: int,
    fuel_after: int,
    fuel_delta: int,
    outcome: str,
    object_id: str | None = None,
    player_before: SrsPlayerCombatState | None = None,
    player_after: SrsPlayerCombatState | None = None,
    extra_payload: Mapping[str, Any] | None = None,
) -> Any:
    resolved_object_id = object_id if object_id is not None else object_state.object_id
    payload = {
        "command_type": "INTERACT",
        "object_id": resolved_object_id,
        "object_type": None if object_state is None else object_state.object_type.value,
        "interaction_range": None if interaction_contract is None else interaction_contract["range"],
        "effect": None if interaction_contract is None else interaction_contract["effect"],
        "position": None if object_state is None else _position_to_list(object_state.position),
        "fuel_before": fuel_before,
        "fuel_after": fuel_after,
        "fuel_delta": fuel_delta,
        "outcome": outcome,
    }
    if player_before is not None and player_after is not None:
        payload |= {
            "player_durability_before": player_before.durability,
            "player_durability_after": player_after.durability,
            "player_energy_before": player_before.energy,
            "player_energy_after": player_after.energy,
            "player_torpedo_ammo_before": player_before.photon_torpedo_ammo,
            "player_torpedo_ammo_after": player_after.photon_torpedo_ammo,
            "salvage_before": player_before.salvage,
            "salvage_after": player_after.salvage,
        }
    if extra_payload is not None:
        payload |= dict(extra_payload)
    return make_turn_event(
        srs_turn=srs_turn,
        event_type=event_type,
        payload=payload,
    )


def _interaction_contract_for_object_type(
    object_type: SrsObjectType,
    *,
    contracts: SrsContracts,
) -> Mapping[str, Any] | None:
    contract = contracts.movement.interaction.get(object_type.value)
    if contract is None:
        return None
    if not isinstance(contract, Mapping):
        raise SrsInteractionError(f"interaction contract for {object_type.value} must be a mapping")
    return contract


def _is_valid_interaction_range(player_position: Position, object_position: Position, interaction_range: object) -> bool:
    if interaction_range == "SAME_CELL":
        return player_position == object_position
    if interaction_range == "ADJACENT":
        distance = abs(player_position.x - object_position.x) + abs(player_position.y - object_position.y)
        return distance == 1
    raise SrsInteractionError(f"unsupported interaction range: {interaction_range}")


def _is_consumed_object(state: SrsGameState, object_state: SrsObjectState) -> bool:
    return object_state.consumed or object_state.object_id in state.persistent_state.consumed_object_ids


def _apply_persistent_object_flags(
    objects: Mapping[str, SrsObjectState],
    *,
    persistent: SrsPersistentState,
) -> Mapping[str, SrsObjectState]:
    normalized: dict[str, SrsObjectState] = {}
    for object_id, object_state in objects.items():
        normalized[object_id] = replace(
            object_state,
            consumed=object_state.consumed or object_id in persistent.consumed_object_ids,
            activated=object_state.activated or object_id in persistent.activated_object_ids,
        )
    return normalized
