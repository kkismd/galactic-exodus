from __future__ import annotations

import unittest
from dataclasses import replace

from galactic_exodus.srs.model import Direction, Position, SrsCell, SrsObjectType, SrsTerrainType
from galactic_exodus.cli.srs_render import render_known_map, render_row_for_internal_y
from tests.support.srs_state import make_state, place_object, reveal_positions, replace_cell_terrain


class SrsRenderTests(unittest.TestCase):
    def _row_for_internal_y(self, *, height: int, y: int) -> int:
        return render_row_for_internal_y(height=height, y=y)

    def _replace_cell(
        self,
        state,
        position: Position,
        *,
        terrain: SrsTerrainType | None = None,
        object_id: str | None = None,
        warp_flags: frozenset[Direction] | None = None,
    ):
        rows = [list(row) for row in state.actual_map.cells]
        current = state.actual_map.cell_at(position)
        rows[position.y][position.x] = SrsCell(
            terrain=current.terrain if terrain is None else terrain,
            object_id=current.object_id if object_id is None else object_id,
            actor_id=current.actor_id,
            warp_flags=current.warp_flags if warp_flags is None else warp_flags,
        )
        return replace(
            state,
            actual_map=replace(
                state.actual_map,
                cells=tuple(tuple(row) for row in rows),
            ),
        )

    def test_known_render_unknown_cells_are_question_marks(self) -> None:
        rendered = render_known_map(make_state())

        self.assertEqual(rendered.splitlines(), ["?" * 9] * 9)

    def test_known_render_does_not_leak_actual_terrain(self) -> None:
        state = replace_cell_terrain(make_state(), Position(4, 4), SrsTerrainType.NEBULA)

        rendered = render_known_map(state)

        self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=4)][4], "?")
        self.assertNotIn("~", rendered)

    def test_known_render_player_overrides_cell_symbol(self) -> None:
        state = reveal_positions(make_state(), [Position(4, 0)])

        rendered = render_known_map(state)

        self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=0)][4], "@")

    def test_known_render_object_symbols(self) -> None:
        state = reveal_positions(
            place_object(make_state(), Position(1, 1), SrsObjectType.STAR, "star-a"),
            [Position(1, 1), Position(2, 1), Position(3, 1), Position(4, 1)],
        )
        state = place_object(state, Position(2, 1), SrsObjectType.PLANET, "planet-a")
        state = place_object(state, Position(3, 1), SrsObjectType.STATION, "station-a")
        state = place_object(state, Position(4, 1), SrsObjectType.RESOURCE_CACHE, "resource-a")
        state = reveal_positions(state, [Position(1, 1), Position(2, 1), Position(3, 1), Position(4, 1)])

        rendered = render_known_map(state)

        row = rendered.splitlines()[self._row_for_internal_y(height=9, y=1)]
        self.assertEqual(row[1], "*")
        self.assertEqual(row[2], "o")
        self.assertEqual(row[3], "S")
        self.assertEqual(row[4], "R")

    def test_known_render_consumed_resource_cache_lowercase(self) -> None:
        state = place_object(make_state(), Position(2, 2), SrsObjectType.RESOURCE_CACHE, "resource-a")
        state = replace(
            state,
            objects={
                **state.objects,
                "resource-a": replace(state.objects["resource-a"], consumed=True),
            },
        )
        state = reveal_positions(state, [Position(2, 2)])

        rendered = render_known_map(state)

        self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=2)][2], "r")

    def test_known_render_consumed_salvage_lowercase(self) -> None:
        state = place_object(make_state(), Position(2, 2), SrsObjectType.SALVAGE, "salvage-a")
        state = replace(
            state,
            objects={
                **state.objects,
                "salvage-a": replace(state.objects["salvage-a"], consumed=True),
            },
        )
        state = reveal_positions(state, [Position(2, 2)])

        rendered = render_known_map(state)

        self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=2)][2], "s")

    def test_known_render_warp_symbols(self) -> None:
        state = self._replace_cell(make_state(), Position(1, 1), warp_flags=frozenset({Direction.N, Direction.E}))
        state = reveal_positions(state, [Position(1, 1)])

        rendered = render_known_map(state)

        self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=1)][1], "+")

    def test_render_top_row_is_internal_north_row(self) -> None:
        state = reveal_positions(make_state(), [Position(3, 8)])

        rendered = render_known_map(state)
        lines = rendered.splitlines()

        self.assertEqual(lines[0][3], "^")
        self.assertEqual(lines[8][3], "?")

    def test_render_bottom_row_is_internal_south_row(self) -> None:
        state = reveal_positions(make_state(), [Position(4, 0)])

        rendered = render_known_map(state)
        lines = rendered.splitlines()

        self.assertEqual(lines[0][4], "?")
        self.assertEqual(lines[8][4], "@")

    def test_known_render_row_widths_are_stable(self) -> None:
        state = reveal_positions(make_state(), [Position(x, y) for y in range(9) for x in range(9)])

        rendered = render_known_map(state)

        self.assertEqual([len(row) for row in rendered.splitlines()], [9] * 9)
