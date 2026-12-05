import unittest

from galactic_exodus.lrs import generate, model, topology


class LrsGenerationTests(unittest.TestCase):
    def test_seed_42_map_generation_is_unchanged(self) -> None:
        galactic_map = generate.generate_map(42, 3)
        rows = [
            '. . @ N . . N H',
            '. N N N R N . .',
            'N @ A A . . A .',
            '. . N A . . . N',
            '. . . B . . . @',
            'A N R . . . N .',
            '. N . N N . . .',
            'S . R N . . . .',
        ]
        expected_cells = {
            (x, 8 - row_index): symbol
            for row_index, row in enumerate(rows)
            for x, symbol in enumerate(row.split(), start=1)
        }
        self.assertEqual(galactic_map.cells, expected_cells)
        self.assertEqual(galactic_map.b_position, (4, 4))
        self.assertEqual(galactic_map.r_positions, [(5, 7), (3, 3), (3, 1)])
        self.assertEqual(galactic_map.rift_density, 0.10)
        self.assertEqual(galactic_map.rift_edges, (
            ((1, 3), (1, 4)), ((1, 7), (1, 8)), ((3, 1), (3, 2)),
            ((4, 1), (5, 1)), ((5, 1), (5, 2)), ((5, 2), (5, 3)),
            ((5, 3), (5, 4)), ((5, 4), (6, 4)), ((6, 3), (7, 3)),
            ((6, 4), (7, 4)), ((8, 3), (8, 4)),
        ))

    def test_zero_resource_count_generates_no_resource_cells(self) -> None:
        galactic_map = generate.generate_map(42, 0)
        self.assertEqual(len(galactic_map.cells), 64)
        self.assertEqual(galactic_map.r_positions, [])
        self.assertNotIn('R', galactic_map.cells.values())
        self.assertIsNotNone(topology.shortest_path(
            galactic_map.cells, model.SPECIAL_S, model.SPECIAL_H,
            set(galactic_map.rift_edges),
        ))
