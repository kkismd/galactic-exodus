import unittest
from galactic_exodus.lrs import generate, model, topology


def filled_cells(symbol: str = ".") -> model.Cells:
    return {
        (x, y): symbol
        for y in range(1, model.HEIGHT + 1)
        for x in range(1, model.WIDTH + 1)
    }


def make_map(
    *,
    cells: model.Cells,
    b_position: model.Position = (4, 4),
    r_positions: list[model.Position] | None = None,
    rift_edges: tuple[model.Edge, ...] = (),
) -> model.GalacticMap:
    map_cells = dict(cells)
    map_cells[model.SPECIAL_S] = "S"
    map_cells[model.SPECIAL_H] = "H"
    map_cells[b_position] = "B"
    resource_positions = [] if r_positions is None else list(r_positions)
    for position in resource_positions:
        map_cells[position] = "R"
    return model.GalacticMap(
        seed=0,
        resource_count=len(resource_positions),
        rift_density=0.0,
        b_position=b_position,
        r_positions=resource_positions,
        rift_edges=rift_edges,
        cells=map_cells,
    )


class TerrainCostTests(unittest.TestCase):
    def test_terrain_cost_table_and_unknown_symbol(self) -> None:
        self.assertEqual(topology.terrain_cost("."), 1)
        self.assertEqual(topology.terrain_cost("N"), 2)
        self.assertEqual(topology.terrain_cost("A"), 3)
        self.assertEqual(topology.terrain_cost("@"), 2)
        self.assertEqual(topology.terrain_cost("B"), 1)
        self.assertEqual(topology.terrain_cost("R"), 1)
        self.assertEqual(topology.terrain_cost("S"), 0)
        self.assertEqual(topology.terrain_cost("H"), 1)

        with self.assertRaisesRegex(ValueError, "unknown terrain symbol"):
            topology.terrain_cost("?")

    def test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown(self) -> None:
        self.assertEqual(topology.plain_movement_cost("."), 1)
        self.assertEqual(topology.plain_movement_cost("N"), 1)
        self.assertEqual(topology.plain_movement_cost("A"), 1)
        self.assertEqual(topology.plain_movement_cost("@"), 1)
        self.assertEqual(topology.plain_movement_cost("B"), 1)
        self.assertEqual(topology.plain_movement_cost("R"), 1)
        self.assertEqual(topology.plain_movement_cost("S"), 1)
        self.assertEqual(topology.plain_movement_cost("H"), 1)

        with self.assertRaisesRegex(ValueError, "unknown terrain symbol"):
            topology.plain_movement_cost("?")


class NeighborTests(unittest.TestCase):
    def test_neighbors_for_corner_edge_and_center(self) -> None:
        self.assertEqual(topology.neighbors((1, 1)), [(1, 2), (2, 1)])
        self.assertEqual(topology.neighbors((1, 4)), [(1, 5), (2, 4), (1, 3)])
        self.assertEqual(
            topology.neighbors((4, 4)),
            [(4, 5), (5, 4), (4, 3), (3, 4)],
        )

    def test_undirected_adjacent_edges_cover_full_grid_without_duplicates(self) -> None:
        edges = topology.undirected_adjacent_edges()

        self.assertEqual(len(edges), model.TOTAL_UNDIRECTED_EDGES)
        self.assertEqual(len(set(edges)), model.TOTAL_UNDIRECTED_EDGES)
        self.assertEqual(edges[0], ((1, 1), (2, 1)))
        self.assertEqual(edges[1], ((1, 1), (1, 2)))


class ShortestPathTests(unittest.TestCase):
    def test_shortest_path_on_plain_grid_is_fourteen_cost_and_steps(self) -> None:
        cells = filled_cells(".")
        cells[model.SPECIAL_S] = "S"
        cells[model.SPECIAL_H] = "H"

        result = topology.shortest_path(cells, model.SPECIAL_S, model.SPECIAL_H)

        self.assertEqual(result, model.PathResult(cost=14, steps=14))

    def test_shortest_path_avoids_high_cost_route(self) -> None:
        cells = filled_cells(".")
        cells[(2, 1)] = "A"
        cells[(3, 1)] = "A"
        cells[(4, 1)] = "H"

        result = topology.shortest_path(cells, (1, 1), (4, 1))

        self.assertEqual(result, model.PathResult(cost=5, steps=5))

    def test_shortest_path_excludes_blocked_rift_edges(self) -> None:
        cells = filled_cells(".")
        cells[(4, 1)] = "H"
        blocked_edges = {
            topology.normalize_edge((1, 1), (2, 1)),
            topology.normalize_edge((2, 1), (3, 1)),
            topology.normalize_edge((3, 1), (4, 1)),
        }

        result = topology.shortest_path(cells, (1, 1), (4, 1), blocked_edges)

        self.assertEqual(result, model.PathResult(cost=5, steps=5))

    def test_shortest_path_prefers_fewer_steps_when_costs_are_equal(self) -> None:
        cells = filled_cells("A")
        cells.update(
            {
                (1, 1): ".",
                (2, 1): ".",
                (3, 1): ".",
                (1, 2): ".",
                (2, 2): ".",
                (3, 2): "S",
                (1, 3): "S",
                (2, 3): "S",
                (3, 3): "S",
            }
        )

        result = topology.shortest_path(cells, (1, 1), (3, 1))

        self.assertEqual(result, model.PathResult(cost=2, steps=2))

    def test_shortest_path_returns_none_when_rifts_cut_off_start(self) -> None:
        cells = filled_cells(".")
        blocked_edges = {
            topology.normalize_edge((1, 1), (2, 1)),
            topology.normalize_edge((1, 1), (1, 2)),
        }

        result = topology.shortest_path(cells, (1, 1), (3, 1), blocked_edges)

        self.assertIsNone(result)

    def test_shortest_path_can_forbid_intermediate_nodes(self) -> None:
        cells = filled_cells(".")
        cells[(2, 1)] = "B"
        cells[(3, 1)] = "H"

        result = topology.shortest_path(cells, (1, 1), (3, 1), forbidden_nodes={(2, 1)})

        self.assertEqual(result, model.PathResult(cost=4, steps=4))

    def test_shortest_path_can_use_plain_cost_function(self) -> None:
        cells = filled_cells(".")
        cells[(2, 1)] = "A"
        cells[(3, 1)] = "A"
        cells[(4, 1)] = "H"

        result = topology.shortest_path(
            cells,
            (1, 1),
            (4, 1),
            cost_function=topology.plain_movement_cost,
        )

        self.assertEqual(result, model.PathResult(cost=3, steps=3))


class RiftGenerationTests(unittest.TestCase):
    def test_rift_count_uses_total_undirected_edges(self) -> None:
        self.assertEqual(generate.rift_count_for_density(0.0), 0)
        self.assertEqual(generate.rift_count_for_density(0.10), 11)
        self.assertEqual(generate.rift_count_for_density(0.50), 56)
        self.assertEqual(generate.rift_count_for_density(1.0), model.TOTAL_UNDIRECTED_EDGES)

    def test_rift_density_validation_rejects_out_of_range_values(self) -> None:
        with self.assertRaisesRegex(ValueError, "rift-density"):
            generate.rift_count_for_density(-0.01)
        with self.assertRaisesRegex(ValueError, "rift-density"):
            generate.rift_count_for_density(1.01)

    def test_sample_rift_edges_is_deterministic_and_unique(self) -> None:
        cells = filled_cells(".")

        first = generate.sample_rift_edges(42, 0.10, cells)
        second = generate.sample_rift_edges(42, 0.10, cells)

        self.assertEqual(first, second)
        self.assertEqual(len(first), 11)
        self.assertEqual(len(set(first)), 11)

    def test_eligible_rift_edges_excludes_edges_with_no_plain_endpoint(self) -> None:
        cells = filled_cells("N")
        cells[(1, 1)] = "."
        cells[(2, 2)] = "."

        eligible = set(generate.eligible_rift_edges(cells))

        self.assertIn(topology.normalize_edge((1, 1), (2, 1)), eligible)
        self.assertIn(topology.normalize_edge((2, 2), (2, 3)), eligible)
        self.assertNotIn(topology.normalize_edge((3, 2), (3, 3)), eligible)
        self.assertNotIn(topology.normalize_edge((3, 3), (4, 3)), eligible)

    def test_eligible_rift_edges_include_plain_to_special_and_plain_to_plain_edges(self) -> None:
        cells = filled_cells("N")
        cells[(1, 1)] = "S"
        cells[(2, 1)] = "."
        cells[(2, 2)] = "."
        cells[(3, 2)] = "B"

        eligible = set(generate.eligible_rift_edges(cells))

        self.assertIn(topology.normalize_edge((1, 1), (2, 1)), eligible)
        self.assertIn(topology.normalize_edge((2, 1), (2, 2)), eligible)
        self.assertIn(topology.normalize_edge((2, 2), (3, 2)), eligible)

    def test_sample_rift_edges_only_selects_edges_with_plain_endpoint(self) -> None:
        galactic_map = generate.generate_map(42, 3)

        for start, goal in galactic_map.rift_edges:
            self.assertTrue(
                galactic_map.cells[start] == "." or galactic_map.cells[goal] == ".",
                msg=f"rift edge must touch plain space: {(start, goal)}",
            )

    def test_sample_rift_edges_raises_when_eligible_edges_are_insufficient(self) -> None:
        cells = filled_cells("N")
        cells[(1, 1)] = "."

        with self.assertRaisesRegex(ValueError, "eligible rift edges"):
            generate.sample_rift_edges(42, 0.10, cells)
