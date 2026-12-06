from galactic_exodus.lrs import engine, model


def filled_cells(symbol: str = ".") -> model.Cells:
    return {
        (x, y): symbol
        for y in range(1, model.HEIGHT + 1)
        for x in range(1, model.WIDTH + 1)
    }


def make_actual_map(
    *,
    cells: model.Cells,
    base_position: model.Position = (4, 4),
    resource_positions: tuple[model.Position, ...] = (),
    rift_edges: tuple[model.Edge, ...] = (),
) -> engine.ActualMap:
    map_cells = dict(cells)
    map_cells[model.SPECIAL_S] = "S"
    map_cells[model.SPECIAL_H] = "H"
    map_cells[base_position] = "B"
    for position in resource_positions:
        map_cells[position] = "R"
    return engine.ActualMap(
        cells=map_cells,
        rift_edges=rift_edges,
        base_position=base_position,
        resource_positions=resource_positions,
    )


def make_state(
    *,
    actual_map: engine.ActualMap,
    settings: engine.GameSettings | None = None,
    player_position: model.Position = model.SPECIAL_S,
    remaining_fuel: int = 16,
    known_cells: dict[model.Position, str] | None = None,
    visited_cells: set[model.Position] | None = None,
    known_routes: dict[model.Edge, str] | None = None,
    used_resource_positions: set[model.Position] | None = None,
    base_visit_count: int = 0,
    base_refuel_count: int = 0,
    resource_visit_count: int = 0,
    resource_refuel_count: int = 0,
    last_supply_source: engine.SupplySource | None = None,
    turn_count: int = 0,
    requested_seed: int = 1,
    effective_seed: int = 1,
    reroll_count: int = 0,
    path: list[model.Position] | None = None,
) -> engine.GameState:
    effective_settings = settings or engine.DEFAULT_SETTINGS
    state = engine.GameState(
        settings=effective_settings,
        actual_map=actual_map,
        known_cells=(
            {
                model.SPECIAL_S: actual_map.cells[model.SPECIAL_S],
                model.SPECIAL_H: actual_map.cells[model.SPECIAL_H],
            }
            if known_cells is None
            else dict(known_cells)
        ),
        visited_cells={player_position} if visited_cells is None else set(visited_cells),
        known_routes={} if known_routes is None else dict(known_routes),
        player_position=player_position,
        remaining_fuel=remaining_fuel,
        used_resource_positions=set() if used_resource_positions is None else set(used_resource_positions),
        base_visit_count=base_visit_count,
        base_refuel_count=base_refuel_count,
        resource_visit_count=resource_visit_count,
        resource_refuel_count=resource_refuel_count,
        last_supply_source=last_supply_source,
        turn_count=turn_count,
        game_status=engine.GAME_STATUS_IN_PROGRESS,
        requested_seed=requested_seed,
        effective_seed=effective_seed,
        reroll_count=reroll_count,
        path=[player_position] if path is None else list(path),
    )
    state.game_status = engine.determine_game_status(state)
    return state
