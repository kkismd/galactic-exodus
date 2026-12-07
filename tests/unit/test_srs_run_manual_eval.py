from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout
from dataclasses import replace
from pathlib import Path

from galactic_exodus.srs.model import Direction, Position, SrsObjectType, SrsTerrainType
from tools.srs.run_fixture import run_fixture
from tools.srs.run_manual_eval import (
    _compact_hud_text,
    _event_summary_lines,
    _print_case,
    _player_cell_text,
    _render_known_map_spaced_for_manual_eval,
)
from galactic_exodus.cli.srs_render import render_row_for_internal_y
from tests.support.srs_state import make_state, place_object, reveal_positions, replace_cell_terrain


class SrsRunManualEvalTests(unittest.TestCase):
    def _row_for_internal_y(self, *, height: int, y: int) -> int:
        return render_row_for_internal_y(height=height, y=y)

    def _summary_lines_for_fixture(self, fixture_name: str) -> list[str]:
        result = run_fixture(Path(__file__).resolve().parents[1] / "fixtures" / "srs" / fixture_name)
        return _event_summary_lines(result)

    def test_manual_eval_render_keeps_player_on_floor_cell(self) -> None:
        state = replace(make_state(), player_position=Position(4, 1))
        state = reveal_positions(state, [Position(x, 1) for x in range(9)])

        rendered = _render_known_map_spaced_for_manual_eval(state)

        self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=1)], " 2  < . . . @ . . . >")
        self.assertEqual(rendered.splitlines()[9], "")
        self.assertEqual(rendered.splitlines()[10], "    1 2 3 4 5 6 7 8 9")

    def test_manual_eval_render_shows_player_beside_warp_symbol(self) -> None:
        state = reveal_positions(make_state(), [Position(4, 0)])

        rendered = _render_known_map_spaced_for_manual_eval(state)

        self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=0)], " 1  ? ? ? ? v@? ? ? ?")

    def test_manual_eval_render_shows_player_beside_salvage_symbol(self) -> None:
        state = place_object(make_state(), Position(4, 2), SrsObjectType.SALVAGE, "salvage-a")
        state = replace(state, player_position=Position(4, 2))
        state = replace(
            state,
            objects={
                **state.objects,
                "salvage-a": replace(state.objects["salvage-a"], consumed=True),
            },
        )
        state = reveal_positions(state, [Position(4, 2)])

        rendered = _render_known_map_spaced_for_manual_eval(state)

        self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=2)], " 3  ? ? ? ? s@? ? ? ?")

    def test_manual_eval_render_uses_left_space_at_right_edge(self) -> None:
        state = reveal_positions(make_state(entry_edge=Direction.E), [Position(8, 4)])

        rendered = _render_known_map_spaced_for_manual_eval(state)

        self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=4)], " 5  ? ? ? ? ? ? ? ?@>")

    def test_player_cell_text_includes_object_and_warp_details(self) -> None:
        state = place_object(make_state(), Position(4, 0), SrsObjectType.SALVAGE, "salvage-a")
        state = replace(
            state,
            objects={
                **state.objects,
                "salvage-a": replace(state.objects["salvage-a"], consumed=True),
            },
        )
        state = replace_cell_terrain(state, Position(4, 0), SrsTerrainType.RIFT_BARRIER)
        state = reveal_positions(state, [Position(4, 0)])

        text = _player_cell_text(state)

        self.assertEqual(
            text,
            "- position=(5,1), terrain=RIFT_BARRIER, warp=S, object=SALVAGE, consumed=true, activated=false",
        )

    def test_event_summary_positions_use_display_coordinates(self) -> None:
        lines = self._summary_lines_for_fixture("move_to_known_9x9.json")

        self.assertIn("turn 1: MOVE  accepted route=N,N to SRS=(5,3)", lines)
        self.assertIn("turn 1: SCAN  5x5 update: +0 known cells, total=81", lines)

    def test_event_summary_resource_cache_includes_fuel_and_consumed_state(self) -> None:
        lines = self._summary_lines_for_fixture("resource_cache_single_9x9.json")

        self.assertEqual(
            lines[-2:],
            [
                "turn 1: INTERACT accepted: RESOURCE_CACHE resource-cache-1 at SRS=(3,7)",
                "turn 1: CACHE acquired: fuel +3 -> 5",
            ],
        )

    def test_manual_eval_resource_cache_fixture_keeps_target_area_visible(self) -> None:
        result = run_fixture(Path(__file__).resolve().parents[1] / "fixtures" / "srs" / "resource_cache_single_9x9.json")

        self.assertEqual(
            _player_cell_text(result.final_state),
            "- position=(3,7), terrain=FLOOR, object=RESOURCE_CACHE, consumed=true, activated=false",
        )
        self.assertEqual(
            _render_known_map_spaced_for_manual_eval(result.final_state).splitlines()[self._row_for_internal_y(height=9, y=6)],
            " 7  ? . r@. ? ? ? ? ?",
        )

    def test_event_summary_station_includes_refuel_and_activation(self) -> None:
        lines = self._summary_lines_for_fixture("station_refuel_9x9.json")

        self.assertEqual(
            lines[-2:],
            [
                "turn 1: INTERACT accepted: STATION station-1 at SRS=(6,4)",
                "turn 1: BASE station activated reusable: fuel 2 -> 9, durability 91 -> 100, energy 2 -> 6, ammo 1 -> 6",
            ],
        )

    def test_event_summary_salvage_reports_reward_and_consumed(self) -> None:
        lines = self._summary_lines_for_fixture("salvage_placeholder_9x9.json")

        self.assertEqual(
            lines[-2:],
            [
                "turn 1: INTERACT accepted: SALVAGE salvage-1 at SRS=(8,6)",
                "turn 1: SALVAGE acquired: +1 inventory, 0 -> 1, choice=STORE_ONLY",
            ],
        )

    def test_event_summary_revisit_resource_reject_mentions_consumed_object(self) -> None:
        lines = self._summary_lines_for_fixture("revisit_resource_consumed_9x9.json")

        self.assertIn(
            "turn 0: INTERACT  rejected: already consumed (RESOURCE_CACHE resource-cache-1)",
            lines,
        )

    def test_manual_eval_revisit_resource_fixture_shows_consumed_player_cell(self) -> None:
        result = run_fixture(Path(__file__).resolve().parents[1] / "fixtures" / "srs" / "revisit_resource_consumed_9x9.json")

        self.assertEqual(
            _player_cell_text(result.final_state),
            "- position=(3,7), terrain=FLOOR, object=RESOURCE_CACHE, consumed=true, activated=false",
        )

    def test_compact_hud_uses_display_coordinates_without_internal_debug(self) -> None:
        result = run_fixture(Path(__file__).resolve().parents[1] / "fixtures" / "srs" / "resource_cache_single_9x9.json")

        rendered = _compact_hud_text(result)

        self.assertIn("SRS=(3,7)", rendered)
        self.assertIn("COST=TURN_ONLY", rendered)
        self.assertNotIn("internal=", rendered)
        self.assertNotIn("Position(", rendered)

    def test_print_case_includes_compact_hud_section_and_keeps_existing_sections(self) -> None:
        result = run_fixture(Path(__file__).resolve().parents[1] / "fixtures" / "srs" / "resource_cache_single_9x9.json")

        stdout = io.StringIO()
        with redirect_stdout(stdout):
            _print_case(result)
        rendered = stdout.getvalue()

        self.assertIn("event summary:\n", rendered)
        self.assertIn("player cell:\n", rendered)
        self.assertIn("known map:\n", rendered)
        self.assertIn("compact hud:\n", rendered)

    def test_manual_eval_output_snapshot_sections_and_key_lines(self) -> None:
        result = run_fixture(Path(__file__).resolve().parents[1] / "fixtures" / "srs" / "resource_cache_single_9x9.json")

        stdout = io.StringIO()
        with redirect_stdout(stdout):
            _print_case(result)
        rendered = stdout.getvalue()

        event_index = rendered.index("event summary:\n")
        player_index = rendered.index("player cell:\n")
        map_index = rendered.index("known map:\n")
        hud_index = rendered.index("compact hud:\n")

        self.assertLess(event_index, player_index)
        self.assertLess(player_index, map_index)
        self.assertLess(map_index, hud_index)
        self.assertIn("turn 1: INTERACT accepted: RESOURCE_CACHE resource-cache-1 at SRS=(3,7)", rendered)
        self.assertIn("turn 1: CACHE acquired: fuel +3 -> 5", rendered)
        self.assertIn(
            "- position=(3,7), terrain=FLOOR, object=RESOURCE_CACHE, consumed=true, activated=false",
            rendered,
        )
        self.assertIn("SECTOR  LRS=-      TYPE=RESOURCE  SRS=(3,7)  SENSOR=5x5", rendered)
        self.assertIn("LAST    CACHE acquired: fuel +3 -> 5", rendered)
        self.assertNotIn("internal=", rendered)
        self.assertNotIn("Position(", rendered)


class SrsManualEvalWorkflowTests(unittest.TestCase):
    def test_fixture_names_and_explicit_paths(self) -> None:
        from tools.srs.run_fixture import FIXTURES_DIR
        from tools.srs.run_manual_eval import DEFAULT_FIXTURES, _fixture_paths

        paths = _fixture_paths((DEFAULT_FIXTURES[0], "custom/example.json"))
        self.assertEqual(paths, (FIXTURES_DIR / DEFAULT_FIXTURES[0], Path("custom/example.json")))
        self.assertTrue(all(path.is_file() for path in _fixture_paths(DEFAULT_FIXTURES)))

    def test_interrupted_session_resumes_and_restart_overwrites(self) -> None:
        import tempfile
        from unittest.mock import patch
        from tools.srs.run_manual_eval import _fixture_paths, run_manual_eval

        paths = _fixture_paths(("move_route_basic_9x9.json", "move_to_known_9x9.json"))
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "evaluation.md"
            # Record the first case, then interrupt at the second case's prompt.
            with patch("builtins.input", side_effect=["", "", "", "", "", "", EOFError]), redirect_stdout(io.StringIO()):
                run_manual_eval(paths, output_path=output)
            text = output.read_text(encoding="utf-8")
            self.assertIn("## move_route_basic_9x9\n", text)
            self.assertNotIn("## move_to_known_9x9\n", text)
            with patch("builtins.input", side_effect=["", "", "", "", "", ""]), redirect_stdout(io.StringIO()):
                run_manual_eval(paths, output_path=output)
            text = output.read_text(encoding="utf-8")
            self.assertEqual(text.count("## move_route_basic_9x9\n"), 1)
            self.assertEqual(text.count("## move_to_known_9x9\n"), 1)
            with patch("builtins.input", side_effect=EOFError), redirect_stdout(io.StringIO()):
                run_manual_eval(paths, output_path=output, restart=True)
            self.assertNotIn("## move_route_basic_9x9\n", output.read_text(encoding="utf-8"))
