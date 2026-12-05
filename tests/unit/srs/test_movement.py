import unittest
from dataclasses import replace

from galactic_exodus.srs.engine import apply_srs_command, route_to_known_target
from galactic_exodus.srs.contracts import load_default_contracts
from galactic_exodus.srs.model import Direction, Position, SrsTerrainType, SrsCommand, SrsModelError
from tests.support.srs_state import make_state, replace_cell_terrain, reveal_positions


class SrsMovementTests(unittest.TestCase):
    def test_move_to_uses_known_map_when_actual_differs(self):
        state = make_state()
        for p in (Position(4, 1), Position(4, 2), Position(5, 1), Position(5, 2)):
            state = replace_cell_terrain(state, p, SrsTerrainType.FLOOR)
        known = (Position(4, 0), Position(4, 1), Position(4, 2), Position(5, 1), Position(5, 2))
        state = reveal_positions(state, known)
        changed_position = Position(0, 0)
        self.assertNotIn(changed_position, state.known_state.discovered_cells)
        original_terrain = state.actual_map.cell_at(changed_position).terrain
        changed_terrain = SrsTerrainType.NEBULA if original_terrain != SrsTerrainType.NEBULA else SrsTerrainType.FLOOR
        changed = replace_cell_terrain(state, changed_position, changed_terrain)
        self.assertNotEqual(original_terrain, changed.actual_map.cell_at(changed_position).terrain)
        self.assertEqual(state.known_state, changed.known_state)
        expected = (Direction.N, Direction.N, Direction.E)
        self.assertEqual(route_to_known_target(state, Position(5, 2)), expected)
        self.assertEqual(route_to_known_target(changed, Position(5, 2)), expected)

    def test_route_budget_resets_each_command(self):
        state = make_state()
        for y in range(1, 7):
            state = replace_cell_terrain(state, Position(4, y), SrsTerrainType.FLOOR)
        contracts = load_default_contracts()
        first = apply_srs_command(state, SrsCommand(command_type="MOVE_ROUTE", route=(Direction.N,)), contracts=contracts)
        second = apply_srs_command(first.state, SrsCommand(command_type="MOVE_ROUTE", route=(Direction.N,) * 5), contracts=contracts)
        self.assertEqual(first.events[0].payload["movement_raw_cost"], 10)
        self.assertEqual(first.state.player_position, Position(4, 1))
        self.assertEqual(second.state.player_position, Position(4, 5))
        self.assertEqual(second.state.srs_turn, 2)
        self.assertEqual(second.events[0].payload["movement_raw_cost"], 40)
        self.assertEqual(second.events[0].payload["entered_cells"], [[4, 2], [4, 3], [4, 4], [4, 5]])
        self.assertEqual(second.events[0].payload["outcome"], "BUDGET_EXHAUSTED")

    def test_route_rejects_non_cardinal_direction(self):
        with self.assertRaises(SrsModelError):
            SrsCommand(command_type="MOVE_ROUTE", route=("NE",))
