from __future__ import annotations

from .model import *

def build_game_log(
    *,
    settings: GameSettings,
    requested_seed: int,
    state: GameState,
    initial_state: dict[str, object],
    events: list[TurnEvent],
    final_outcome: str,
) -> GameLog:
    return GameLog(
        schema_version=SCHEMA_VERSION,
        settings=settings,
        requested_seed=requested_seed,
        effective_seed=state.effective_seed,
        reroll_count=state.reroll_count,
        initial_state=initial_state,
        events=tuple(events),
        final_summary=FinalSummary(
            outcome=final_outcome,
            turn_count=state.turn_count,
            remaining_fuel=state.remaining_fuel,
            max_fuel=state.settings.max_fuel,
            used_resource_positions=tuple(sorted(state.used_resource_positions)),
            base_visit_count=state.base_visit_count,
            base_refuel_count=state.base_refuel_count,
            resource_visit_count=state.resource_visit_count,
            resource_refuel_count=state.resource_refuel_count,
            last_supply_source=state.last_supply_source,
            rift_attempts=state.rift_attempt_count,
            invalid_or_rejected_actions=state.invalid_or_rejected_action_count,
            path=tuple(state.path),
        ),
        generation_error=None,
    )


def snapshot_state(state: GameState) -> dict[str, object]:
    return {
        "actual_map": actual_map_to_dict(state.actual_map),
        "known_cells": known_cells_to_dict(state.known_cells),
        "visited_cells": positions_to_sorted_dicts(state.visited_cells),
        "known_routes": known_routes_to_dict(state.known_routes),
        "player_position": position_to_dict(state.player_position),
        "remaining_fuel": state.remaining_fuel,
        "max_fuel": state.settings.max_fuel,
        "used_resource_positions": positions_to_sorted_dicts(state.used_resource_positions),
        "base_visit_count": state.base_visit_count,
        "base_refuel_count": state.base_refuel_count,
        "resource_visit_count": state.resource_visit_count,
        "resource_refuel_count": state.resource_refuel_count,
        "last_supply_source": optional_supply_source_to_dict(state.last_supply_source),
        "turn_count": state.turn_count,
        "game_status": state.game_status,
        "requested_seed": state.requested_seed,
        "effective_seed": state.effective_seed,
        "reroll_count": state.reroll_count,
    }
