"""Tests for the explicit sector exit contract (#9)."""
from itertools import product
import unittest

from galactic_exodus.srs.model import (
    Direction,
    Position,
    SectorType,
    SrsModelError,
    validate_sector_exit_directions,
    validate_sector_spawn_geometry,
)


class SectorExitContractTests(unittest.TestCase):
    def test_all_direction_partitions(self) -> None:
        # Each direction belongs to exactly one of three groups.
        for assignments in product(range(3), repeat=len(Direction)):
            groups = tuple(
                frozenset(d for d, a in zip(Direction, assignments) if a == i)
                for i in range(3)
            )
            allowed, board, rift = groups
            for sector_type in SectorType:
                with self.subTest(assignments=assignments, sector_type=sector_type):
                    kwargs = dict(
                        sector_type=sector_type,
                        allowed_exit_edges=allowed,
                        board_edge_directions=board,
                        rift_blocked_edges=rift,
                    )
                    if sector_type is not SectorType.RIFT or rift:
                        validate_sector_exit_directions(**kwargs)
                    else:
                        with self.assertRaises(SrsModelError):
                            validate_sector_exit_directions(**kwargs)

    def test_every_pair_of_groups_rejects_overlap(self) -> None:
        for i, j in ((0, 1), (0, 2), (1, 2)):
            groups = [frozenset(), frozenset(), frozenset()]
            groups[i] = frozenset(Direction)
            groups[j] = frozenset({Direction.N})
            with self.subTest(groups=groups):
                with self.assertRaisesRegex(SrsModelError, "mutually exclusive"):
                    validate_sector_exit_directions(
                        sector_type=SectorType.RIFT,
                        allowed_exit_edges=groups[0],
                        board_edge_directions=groups[1],
                        rift_blocked_edges=groups[2],
                    )

    def test_missing_direction_rejected(self) -> None:
        with self.assertRaisesRegex(SrsModelError, "cover all directions"):
            validate_sector_exit_directions(
                sector_type=SectorType.NORMAL,
                allowed_exit_edges=frozenset({Direction.N, Direction.E}),
                board_edge_directions=frozenset({Direction.S}),
                rift_blocked_edges=frozenset(),
            )

    def test_raw_string_rejected_at_model_boundary(self) -> None:
        with self.assertRaisesRegex(SrsModelError, "Direction values"):
            validate_sector_exit_directions(
                sector_type=SectorType.NORMAL,
                allowed_exit_edges=frozenset({"N", Direction.E, Direction.S, Direction.W}),
                board_edge_directions=frozenset(),
                rift_blocked_edges=frozenset(),
            )

    def test_start_at_board_corner_and_interior_are_valid(self) -> None:
        validate_sector_exit_directions(
            sector_type=SectorType.NORMAL,
            allowed_exit_edges=frozenset({Direction.N, Direction.E}),
            board_edge_directions=frozenset({Direction.S, Direction.W}),
            rift_blocked_edges=frozenset(),
        )
        for position in (Position(0, 0), Position(4, 4), Position(4, 0)):
            with self.subTest(position=position):
                validate_sector_spawn_geometry(
                    spawn_position=position, width=9, height=9,
                    rift_blocked_edges=frozenset(),
                )

    def test_spawn_on_rift_edge_including_corner_rejected(self) -> None:
        edge_positions = {
            Direction.N: (Position(4, 8), Position(0, 8)),
            Direction.E: (Position(8, 4), Position(8, 8)),
            Direction.S: (Position(4, 0), Position(8, 0)),
            Direction.W: (Position(0, 4), Position(0, 0)),
        }
        for direction, positions in edge_positions.items():
            for position in positions:
                with self.subTest(direction=direction, position=position):
                    with self.assertRaisesRegex(SrsModelError, "RIFT_BARRIER"):
                        validate_sector_spawn_geometry(
                            spawn_position=position, width=9, height=9,
                            rift_blocked_edges=frozenset({direction}),
                        )
        validate_sector_spawn_geometry(
            spawn_position=Position(4, 0), width=9, height=9,
            rift_blocked_edges=frozenset({Direction.N}),
        )

    def test_out_of_bounds_spawn_rejected(self) -> None:
        for position in (Position(-1, 4), Position(9, 4), Position(4, -1), Position(4, 9)):
            with self.subTest(position=position):
                with self.assertRaisesRegex(SrsModelError, "within the map"):
                    validate_sector_spawn_geometry(
                        spawn_position=position, width=9, height=9,
                        rift_blocked_edges=frozenset(),
                    )


if __name__ == "__main__":
    unittest.main()
