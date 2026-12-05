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
        changed = replace_cell_terrain(state, Position(0, 0), SrsTerrainType.NEBULA)
        self.assertEqual(state.known_state, changed.known_state)
        self.assertEqual(route_to_known_target(state, Position(5, 2)), route_to_known_target(changed, Position(5, 2)))

    def test_route_budget_resets_each_command(self):
        state = make_state()
        contracts = load_default_contracts()
        first = apply_srs_command(state, SrsCommand(command_type="MOVE_ROUTE", route=(Direction.N,) * 4), contracts=contracts)
        second = apply_srs_command(first.state, SrsCommand(command_type="MOVE_ROUTE", route=(Direction.S,) * 4), contracts=contracts)
        self.assertEqual(first.state.player_position, Position(4, 4))
        self.assertEqual(second.state.player_position, Position(4, 0))
        self.assertEqual(second.state.srs_turn, 2)
        self.assertEqual(second.events[0].payload["movement_raw_cost"], 40)

    def test_route_rejects_non_cardinal_direction(self):
        with self.assertRaises(SrsModelError):
            SrsCommand(command_type="MOVE_ROUTE", route=("NE",))
