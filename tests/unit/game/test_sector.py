import unittest
from dataclasses import replace

from galactic_exodus.game import sector
from galactic_exodus.lrs import engine, model, topology
from galactic_exodus.srs import generate
from galactic_exodus.srs.contracts import load_default_contracts
from galactic_exodus.srs.model import Direction, Position, SectorType


class SectorTests(unittest.TestCase):
    def setUp(self):
        self.state = engine.create_game(42)
        self.contracts = load_default_contracts()

    def test_descriptors_follow_actual_topology_and_are_symmetric(self):
        opposites = {"N": "S", "E": "W", "S": "N", "W": "E"}
        for position in self.state.actual_map.cells:
            descriptor = sector.sector_descriptor(self.state, position)
            for name, delta in model.COMMAND_DELTAS.items():
                direction = Direction(name)
                neighbor = engine.move_position(position, delta)
                if not engine.is_inside_board(neighbor):
                    self.assertIn(direction, descriptor.board_edge_directions)
                    continue
                other = sector.sector_descriptor(self.state, neighbor)
                edge = topology.normalize_edge(position, neighbor)
                if edge in self.state.actual_map.rift_edges:
                    self.assertIn(direction, descriptor.rift_blocked_edges)
                    self.assertIn(Direction(opposites[name]), other.rift_blocked_edges)
                else:
                    self.assertIn(direction, descriptor.allowed_exit_edges)
                    self.assertIn(Direction(opposites[name]), other.allowed_exit_edges)

    def test_all_symbols_keep_profiles_with_rift_edges(self):
        expected = {".": SectorType.RIFT, "S": SectorType.NORMAL, "H": SectorType.NORMAL,
                    "B": SectorType.BASE, "R": SectorType.RESOURCE, "N": SectorType.NEBULA,
                    "A": SectorType.ASTEROID, "@": SectorType.GRAVITY}
        position = (4, 4)
        cells = dict(self.state.actual_map.cells)
        for symbol, sector_type in expected.items():
            with self.subTest(symbol=symbol):
                cells[position] = symbol
                self.state.actual_map = replace(self.state.actual_map, cells=dict(cells),
                    rift_edges=(topology.normalize_edge(position, (4, 5)),))
                descriptor = sector.sector_descriptor(self.state, position)
                self.assertEqual(descriptor.sector_type, sector_type)
                self.assertEqual(descriptor.rift_blocked_edges, frozenset({Direction.N}))
        cells[position] = "."
        self.state.actual_map = replace(self.state.actual_map, cells=cells, rift_edges=())
        self.assertEqual(sector.sector_descriptor(self.state, position).sector_type, SectorType.NORMAL)

    def test_generation_observation_reproducibility_and_ship_carryover(self):
        position = self.state.player_position
        first = sector.create_srs_for_sector(self.state, position, contracts=self.contracts)
        second = sector.create_srs_for_sector(self.state, position, contracts=self.contracts)
        self.assertEqual(first.actual_map, second.actual_map)
        self.assertEqual(first.objects, second.objects)
        self.assertEqual((first.fuel, first.max_fuel), (16, 16))
        self.assertEqual(first.player_position, Position(0, 0))
        self.assertEqual(first.known_state.visited_cells, frozenset({Position(0, 0)}))
        self.assertEqual(first.known_state.discovered_cells, first.persistent_state.discovered_cells)
        source = replace(first, fuel=7, max_fuel=20,
                         player_state=replace(first.player_state, energy=2))
        for direction in Direction:
            with self.subTest(direction=direction):
                descriptor = sector.sector_descriptor(self.state, (4, 4), direction.value)
                self.assertEqual(descriptor.spawn_position, generate.EDGE_POSITIONS[direction])
        destination = sector.create_srs_for_sector(self.state, (4, 4), "W", source,
                                                   contracts=self.contracts)
        self.assertEqual(destination.player_position, generate.EDGE_POSITIONS[Direction.W])
        self.assertEqual((destination.fuel, destination.max_fuel), (7, 20))
        self.assertEqual(destination.player_state, source.player_state)
        self.assertEqual(destination.known_state.visited_cells, frozenset({destination.player_position}))


if __name__ == "__main__":
    unittest.main()
