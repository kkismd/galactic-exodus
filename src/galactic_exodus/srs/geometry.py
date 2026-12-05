from __future__ import annotations
from galactic_exodus.srs.contracts import SrsContracts
from galactic_exodus.srs.model import Direction, Position, SrsActualMap, SrsCell, SrsGameState, SrsObjectType, SrsTerrainType, SrsWeaponType, default_weapon_profiles
from galactic_exodus.srs.model import SrsCombatError, SrsMovementError





def movement_raw_cost_for_step(
    destination: SrsCell,
    *,
    direction: Direction,
    contracts: SrsContracts,
) -> int:
    if direction not in contracts.movement.directions:
        raise SrsMovementError(f"unsupported movement direction: {direction}")
    return _orthogonal_step_raw_cost(destination, contracts=contracts)


def _orthogonal_step_raw_cost(
    destination: SrsCell,
    *,
    contracts: SrsContracts,
) -> int:
    terrain_multipliers = {
        SrsTerrainType.FLOOR: 1,
        SrsTerrainType.DEBRIS: 2,
        SrsTerrainType.NEBULA: 2,
        SrsTerrainType.ASTEROID_FIELD: 3,
        SrsTerrainType.GRAVITY_FIELD_VERTICAL: 1,
        SrsTerrainType.GRAVITY_FIELD_HORIZONTAL: 1,
        SrsTerrainType.RIFT_DISTORTION: 1,
    }
    multiplier = terrain_multipliers.get(destination.terrain)
    if multiplier is None:
        raise SrsMovementError(f"impassable terrain has no movement cost: {destination.terrain.value}")
    return _movement_raw_cost_denominator(contracts) * multiplier


def is_impassable_cell(
    state: SrsGameState,
    position: Position,
) -> bool:
    if not state.actual_map.contains(position):
        return True

    cell = state.actual_map.cell_at(position)
    if cell.terrain in {SrsTerrainType.ASTEROID, SrsTerrainType.RIFT_BARRIER}:
        return True
    if cell.object_id is None:
        return False

    object_type = state.objects[cell.object_id].object_type
    return object_type in {
        SrsObjectType.STAR,
        SrsObjectType.PLANET,
        SrsObjectType.STATION,
    }


def bresenham_line(
    start: Position,
    end: Position,
) -> tuple[Position, ...]:
    x0 = start.x
    y0 = start.y
    x1 = end.x
    y1 = end.y
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy

    line: list[Position] = []
    while True:
        line.append(Position(x0, y0))
        if x0 == x1 and y0 == y1:
            return tuple(line)

        err_twice = err * 2
        if err_twice > -dy:
            err -= dy
            x0 += sx
        if err_twice < dx:
            err += dx
            y0 += sy


def combat_range_distance(
    attacker: Position,
    target: Position,
) -> int:
    return max(abs(attacker.x - target.x), abs(attacker.y - target.y))


def has_clear_line_of_sight(
    state: SrsGameState,
    *,
    attacker: Position,
    target: Position,
) -> bool:
    if not state.actual_map.contains(attacker):
        raise SrsCombatError(f"attacker position out of bounds: {attacker}")
    if not state.actual_map.contains(target):
        raise SrsCombatError(f"target position out of bounds: {target}")

    for position in bresenham_line(attacker, target)[1:-1]:
        if is_impassable_cell(state, position):
            return False
    return True


def is_attackable_position(
    state: SrsGameState,
    *,
    attacker: Position,
    target: Position,
    weapon_type: SrsWeaponType,
) -> bool:
    weapon_profiles = default_weapon_profiles() if state.combat_state is None else state.combat_state.weapon_profiles
    weapon_profile = weapon_profiles.get(weapon_type)
    if weapon_profile is None:
        raise SrsCombatError(f"missing weapon profile: {weapon_type.value}")

    if combat_range_distance(attacker, target) > weapon_profile.range:
        return False
    return has_clear_line_of_sight(state, attacker=attacker, target=target)


def enemy_attackable_positions(
    state: SrsGameState,
) -> tuple[Position, ...]:
    player_position = state.player_position
    attackable_positions = []
    for position in _iter_positions(state.actual_map):
        if position == player_position:
            continue
        if is_impassable_cell(state, position):
            continue
        if is_attackable_position(
            state,
            attacker=position,
            target=player_position,
            weapon_type=SrsWeaponType.ENEMY_WEAPON,
        ):
            attackable_positions.append(position)
    return tuple(sorted(attackable_positions, key=_position_sort_key))


def _iter_positions(actual_map: SrsActualMap):
    for y, row in enumerate(actual_map.cells):
        for x, _ in enumerate(row):
            yield Position(x, y)


def _movement_raw_cost_denominator(contracts: SrsContracts) -> int:
    denominator = contracts.movement.orthogonal_raw_cost
    if not isinstance(denominator, int) or isinstance(denominator, bool) or denominator <= 0:
        raise SrsMovementError("raw_cost_denominator must be a positive integer")
    return denominator


def _step_position(position: Position, direction: Direction) -> Position:
    deltas = {
        Direction.N: (0, 1),
        Direction.E: (1, 0),
        Direction.S: (0, -1),
        Direction.W: (-1, 0),
    }
    dx, dy = deltas[direction]
    return Position(position.x + dx, position.y + dy)


def _position_sort_key(position: Position) -> tuple[int, int]:
    return (position.y, position.x)


def _position_to_list(position: Position) -> list[int]:
    return [position.x, position.y]


def _has_floor_square(cells: list[list[SrsCell]], position: Position) -> bool:
    width = len(cells[0])
    height = len(cells)
    for min_x in range(position.x - 1, position.x + 1):
        for min_y in range(position.y - 1, position.y + 1):
            if min_x < 0 or min_y < 0:
                continue
            if min_x + 1 >= width or min_y + 1 >= height:
                continue
            square = (
                cells[min_y][min_x],
                cells[min_y][min_x + 1],
                cells[min_y + 1][min_x],
                cells[min_y + 1][min_x + 1],
            )
            if all(cell.terrain is SrsTerrainType.FLOOR for cell in square):
                return True
    return False
