from __future__ import annotations

import json
from pathlib import Path
from typing import Any

REQUIRED_FIXTURES = {
    "no_reroll_initial_board",
    "reroll_requested_effective_seed",
    "normal_terrain_move",
    "unknown_rift_failure",
    "known_rift_retry",
    "base_supply",
    "resource_supply",
    "resource_second_visit_no_supply",
    "zero_fuel_goal_arrival_wins",
    "fuel_depletion_loss",
    "generation_error",
    "turn_limit_abort",
}
POSITION_KEYS = {"x", "y"}


class ReferenceFixtureError(ValueError):
    """The reference fixture file violates its schema."""


def require_object(value: Any, label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ReferenceFixtureError(f"{label} must be an object")
    return value


def validate_position(value: Any, label: str) -> None:
    position = require_object(value, label)
    if set(position) != POSITION_KEYS:
        raise ReferenceFixtureError(f"{label} must have exactly x and y")
    for key in POSITION_KEYS:
        coordinate = position[key]
        if isinstance(coordinate, bool) or not isinstance(coordinate, int):
            raise ReferenceFixtureError(f"{label}.{key} must be an integer")
        if not 1 <= coordinate <= 8:
            raise ReferenceFixtureError(f"{label}.{key} must be in 1..8")


def position_key(value: dict[str, Any]) -> tuple[int, int]:
    return int(value["x"]), int(value["y"])


def validate_injected_map(value: Any, label: str) -> None:
    actual_map = require_object(value, label)
    expected_keys = {"cells", "rift_edges", "base_position", "resource_positions"}
    if set(actual_map) != expected_keys:
        raise ReferenceFixtureError(f"{label}: keys must be {sorted(expected_keys)}")

    cells = actual_map["cells"]
    if not isinstance(cells, list):
        raise ReferenceFixtureError(f"{label}.cells must be an array")
    seen_positions: set[tuple[int, int]] = set()
    for index, cell in enumerate(cells):
        item = require_object(cell, f"{label}.cells[{index}]")
        validate_position(item.get("position"), f"{label}.cells[{index}].position")
        symbol = item.get("symbol")
        if not isinstance(symbol, str) or len(symbol) != 1:
            raise ReferenceFixtureError(f"{label}.cells[{index}].symbol must be one character")
        key = position_key(item["position"])
        if key in seen_positions:
            raise ReferenceFixtureError(f"{label}: duplicate cell position {key}")
        seen_positions.add(key)
    if len(seen_positions) != 64:
        raise ReferenceFixtureError(f"{label}.cells must contain exactly 64 positions")

    edges = actual_map["rift_edges"]
    if not isinstance(edges, list):
        raise ReferenceFixtureError(f"{label}.rift_edges must be an array")
    normalized_edges: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    for index, edge in enumerate(edges):
        edge_obj = require_object(edge, f"{label}.rift_edges[{index}]")
        if set(edge_obj) != {"from", "to"}:
            raise ReferenceFixtureError(f"{label}.rift_edges[{index}] must have exactly from and to")
        validate_position(edge_obj["from"], f"{label}.rift_edges[{index}].from")
        validate_position(edge_obj["to"], f"{label}.rift_edges[{index}].to")
        first = position_key(edge_obj["from"])
        second = position_key(edge_obj["to"])
        if first >= second:
            raise ReferenceFixtureError(f"{label}.rift_edges[{index}] must be lexicographically sorted")
        if abs(first[0] - second[0]) + abs(first[1] - second[1]) != 1:
            raise ReferenceFixtureError(f"{label}.rift_edges[{index}] positions must be adjacent")
        normalized = (first, second)
        if normalized in normalized_edges:
            raise ReferenceFixtureError(f"{label}: duplicate rift edge {normalized}")
        normalized_edges.add(normalized)

    validate_position(actual_map["base_position"], f"{label}.base_position")
    resources = actual_map["resource_positions"]
    if not isinstance(resources, list):
        raise ReferenceFixtureError(f"{label}.resource_positions must be an array")
    resource_keys: set[tuple[int, int]] = set()
    for index, position in enumerate(resources):
        validate_position(position, f"{label}.resource_positions[{index}]")
        key = position_key(position)
        if key in resource_keys:
            raise ReferenceFixtureError(f"{label}: duplicate resource position {key}")
        resource_keys.add(key)


def validate_reference_fixtures(path: str | Path) -> None:
    path = Path(path)
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ReferenceFixtureError(f"missing file: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ReferenceFixtureError(f"invalid JSON in {path}: {exc}") from exc
    root = require_object(payload, str(path))
    if root.get("schema_version") != 1:
        raise ReferenceFixtureError(f"{path}: fixture schema_version must be 1")
    if root.get("game_log_schema_version") != 3:
        raise ReferenceFixtureError(f"{path}: game_log_schema_version must be 3")
    fixtures = root.get("fixtures")
    if not isinstance(fixtures, list):
        raise ReferenceFixtureError(f"{path}.fixtures must be an array")

    names: set[str] = set()
    for index, fixture_value in enumerate(fixtures):
        fixture = require_object(fixture_value, f"fixture[{index}]")
        required = {
            "name", "purpose", "mode", "settings", "requested_seed", "effective_seed",
            "reroll_count", "initial_actual_map", "commands", "expected_initial",
            "expected_turns", "expected_final", "generation_stub", "max_turns",
        }
        missing = required - set(fixture)
        if missing:
            raise ReferenceFixtureError(f"fixture[{index}] missing keys {sorted(missing)}")
        name = fixture["name"]
        if not isinstance(name, str) or not name:
            raise ReferenceFixtureError(f"fixture[{index}].name must be non-empty")
        if name in names:
            raise ReferenceFixtureError(f"{path}: duplicate fixture name {name}")
        names.add(name)
        if fixture["mode"] not in {"generated", "injected", "generation_error"}:
            raise ReferenceFixtureError(f"fixture[{index}].mode is invalid")
        settings = require_object(fixture["settings"], f"fixture[{index}].settings")
        expected_setting_keys = {
            "width",
            "height",
            "start_position",
            "goal_position",
            "rift_density",
            "initial_fuel",
            "max_fuel",
            "resource_count",
            "resource_supply",
        }
        if set(settings) != expected_setting_keys:
            raise ReferenceFixtureError(f"fixture[{index}].settings keys must be {sorted(expected_setting_keys)}")
        for position_key_name in ("start_position", "goal_position"):
            validate_position(settings.get(position_key_name), f"fixture[{index}].settings.{position_key_name}")
        if isinstance(fixture["max_turns"], bool) or not isinstance(fixture["max_turns"], int) or fixture["max_turns"] < 0:
            raise ReferenceFixtureError(f"fixture[{index}].max_turns must be a non-negative integer")
        if not isinstance(fixture["commands"], list) or not all(isinstance(command, str) for command in fixture["commands"]):
            raise ReferenceFixtureError(f"fixture[{index}].commands must be an array of strings")
        if not isinstance(fixture["expected_turns"], list):
            raise ReferenceFixtureError(f"fixture[{index}].expected_turns must be an array")
        if fixture["expected_initial"] is not None:
            require_object(fixture["expected_initial"], f"fixture[{index}].expected_initial")
        require_object(fixture["expected_final"], f"fixture[{index}].expected_final")
        if fixture["mode"] in {"generated", "injected"}:
            validate_injected_map(fixture["initial_actual_map"], f"fixture[{index}].initial_actual_map")
            if fixture["generation_stub"] is not None:
                raise ReferenceFixtureError(f"fixture[{index}].generation_stub must be null outside generation_error mode")
        else:
            if fixture["initial_actual_map"] is not None:
                raise ReferenceFixtureError(f"fixture[{index}].initial_actual_map must be null in generation_error mode")
            generation_stub = require_object(fixture["generation_stub"], f"fixture[{index}].generation_stub")
            if set(generation_stub) != {"reachable_sequence"}:
                raise ReferenceFixtureError(f"fixture[{index}].generation_stub keys must be ['reachable_sequence']")
            reachable_sequence = generation_stub["reachable_sequence"]
            if (
                not isinstance(reachable_sequence, list)
                or not reachable_sequence
                or not all(isinstance(item, bool) for item in reachable_sequence)
            ):
                raise ReferenceFixtureError(
                    f"fixture[{index}].generation_stub.reachable_sequence must be a non-empty array of booleans"
                )

    missing_names = REQUIRED_FIXTURES - names
    if missing_names:
        raise ReferenceFixtureError(f"{path}: required fixtures missing: {sorted(missing_names)}")
