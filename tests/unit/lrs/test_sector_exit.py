import copy
import unittest

from galactic_exodus.lrs import engine, model
from tests.unit.lrs.test_engine import filled_cells, make_actual_map, make_state


class SectorExitTests(unittest.TestCase):
    def test_success_updates_observation_and_route_without_fuel_or_supply(self):
        actual_map = make_actual_map(cells=filled_cells(), base_position=(2, 1))
        state = make_state(actual_map=actual_map, remaining_fuel=3)
        state.known_routes[((1, 1), (2, 1))] = model.ROUTE_RIFT

        self.assertEqual(engine.apply_sector_exit(state, "E"), ((1, 1), (2, 1)))

        self.assertEqual(state.player_position, (2, 1))
        self.assertEqual(state.visited_cells, {(1, 1), (2, 1)})
        self.assertEqual(state.known_routes[((1, 1), (2, 1))], model.ROUTE_OPEN)
        self.assertEqual(state.turn_count, 1)
        self.assertEqual(state.path, [(1, 1), (2, 1)])
        self.assertEqual(state.known_cells[(3, 2)], actual_map.cells[(3, 2)])
        self.assertEqual(state.remaining_fuel, 3)
        self.assertEqual(state.base_visit_count, 0)
        self.assertEqual(state.base_refuel_count, 0)
        self.assertEqual(state.resource_visit_count, 0)
        self.assertEqual(state.resource_refuel_count, 0)
        self.assertIsNone(state.last_supply_source)
        self.assertEqual(state.invalid_or_rejected_action_count, 0)

    def test_goal_updates_status(self):
        actual_map = make_actual_map(cells=filled_cells())
        state = make_state(actual_map=actual_map, player_position=(7, 8))
        engine.apply_sector_exit(state, "E")
        self.assertEqual(state.game_status, model.GAME_STATUS_WON)

    def test_invalid_direction_boundary_and_actual_rift_leave_state_untouched(self):
        actual_map = make_actual_map(
            cells=filled_cells(), rift_edges=(((1, 1), (2, 1)),)
        )
        for direction in ("east", "S", "E"):
            with self.subTest(direction=direction):
                state = make_state(actual_map=actual_map)
                before = copy.deepcopy(state)
                with self.assertRaises(ValueError):
                    engine.apply_sector_exit(state, direction)
                self.assertEqual(state, before)


if __name__ == "__main__":
    unittest.main()
