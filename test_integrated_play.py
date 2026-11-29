from __future__ import annotations

import io
import copy
from unittest.mock import patch
from dataclasses import replace
from pathlib import Path
import subprocess
import unittest
from typing import TextIO

import engine as lrs_engine
import integrated_play
from test_support import REPOSITORY_ROOT
from test_engine import filled_cells, make_actual_map, make_state as make_lrs_state
from srs.render import render_display_map
from srs import model as srs_model
from srs import engine as srs_engine
from srs import generate as srs_generate


class IntegratedPlayCliTests(unittest.TestCase):
    def run_cli(self, argv: list[str], stdin_text: str | TextIO) -> tuple[int, str, str]:
        stdout = io.StringIO()
        stderr = io.StringIO()
        stdin = io.StringIO(stdin_text) if isinstance(stdin_text, str) else stdin_text
        exit_code = integrated_play.main(
            argv,
            stdin=stdin,
            stdout=stdout,
            stderr=stderr,
        )
        return exit_code, stdout.getvalue(), stderr.getvalue()

    def test_script_entrypoint_starts_with_seed_42(self) -> None:
        result = subprocess.run(
            ["python", "integrated_play.py", "--seed", "42"],
            cwd=REPOSITORY_ROOT,
            input="Q\n",
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertIn("RESULT\n", result.stdout)
        self.assertIn("GAME  started seed=42", result.stdout)
        self.assertIn("LRS\n", result.stdout)
        self.assertIn("SRS\n", result.stdout)
        self.assertIn("HUD\n", result.stdout)
        self.assertTrue(result.stdout.endswith("COMMAND> "))

    def test_missing_seed_prints_help_without_starting_game(self) -> None:
        exit_code, stdout, stderr = self.run_cli([], "")

        self.assertEqual(exit_code, 0)
        self.assertEqual(stdout, "")
        self.assertIn("--seed", stderr)

    def test_invalid_seed_exits_with_argparse_error(self) -> None:
        exit_code, stdout, stderr = self.run_cli(["--seed", "oops"], "")

        self.assertEqual(exit_code, 2)
        self.assertEqual(stdout, "")
        self.assertIn("invalid int value", stderr)

    def test_parser_normalizes_commands(self) -> None:
        self.assertEqual(
            integrated_play.parse_integrated_command(" e "),
            integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_MOVE, directions=("E",), raw="E"),
        )
        self.assertEqual(
            integrated_play.parse_integrated_command("move e,e,n"),
            integrated_play.IntegratedCommand(
                kind=integrated_play.COMMAND_MOVE,
                directions=("E", "E", "N"),
                raw="MOVE E E N",
            ),
        )
        self.assertEqual(
            integrated_play.parse_integrated_command("move e e n"),
            integrated_play.IntegratedCommand(
                kind=integrated_play.COMMAND_MOVE,
                directions=("E", "E", "N"),
                raw="MOVE E E N",
            ),
        )
        self.assertEqual(
            integrated_play.parse_integrated_command("exit e"),
            integrated_play.IntegratedCommand(
                kind=integrated_play.COMMAND_EXIT,
                directions=("E",),
                raw="EXIT E",
            ),
        )
        self.assertEqual(
            integrated_play.parse_integrated_command("exit x"),
            integrated_play.IntegratedCommand(
                kind=integrated_play.COMMAND_EXIT,
                directions=("X",),
                raw="EXIT X",
            ),
        )
        self.assertEqual(
            integrated_play.parse_integrated_command("quit"),
            integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_QUIT, raw="QUIT"),
        )
        self.assertEqual(
            integrated_play.parse_integrated_command("foo"),
            integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_UNKNOWN, raw="FOO"),
        )

    def test_clean_command_input_removes_backspace_del_and_control_chars(self) -> None:
        self.assertEqual(integrated_play._clean_command_input("EN\x7f"), "E")
        self.assertEqual(integrated_play._clean_command_input("\x00E\r\n"), "E")

    def test_readline_unicode_decode_error_ends_session_without_traceback(self) -> None:
        class DecodeErrorStdin:
            def readline(self) -> str:
                raise UnicodeDecodeError("utf-8", b"\x80", 0, 1, "invalid continuation byte")

        exit_code, stdout, stderr = self.run_cli(["--seed", "42"], DecodeErrorStdin())

        self.assertEqual(exit_code, 0)
        self.assertIn("RESULT\n", stdout)
        self.assertIn("GAME  started seed=42", stdout)
        self.assertIn("LRS\n", stdout)
        self.assertIn("SRS\n", stdout)
        self.assertIn("HUD\n", stdout)
        self.assertTrue(stdout.endswith("COMMAND> "))
        self.assertEqual(stderr, "input decode error; session ended\n")

    def test_create_integrated_game_creates_lrs_and_srs(self) -> None:
        state = integrated_play.create_integrated_game(42)

        self.assertIsNotNone(state.lrs_state)
        self.assertIsNotNone(state.srs_state)
        self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 0))
        self.assertEqual(state.last_event_summary, "GAME  started seed=42")

    def test_create_integrated_game_discovers_lower_left_sensor_window(self) -> None:
        state = integrated_play.create_integrated_game(42)

        discovered = state.srs_state.known_state.discovered_cells

        self.assertEqual(
            discovered,
            frozenset(
                {
                    srs_model.Position(0, 0),
                    srs_model.Position(1, 0),
                    srs_model.Position(2, 0),
                    srs_model.Position(0, 1),
                    srs_model.Position(1, 1),
                    srs_model.Position(2, 1),
                    srs_model.Position(0, 2),
                    srs_model.Position(1, 2),
                    srs_model.Position(2, 2),
                }
            ),
        )

    def test_look_does_not_change_state(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position
        old_srs = state.srs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_LOOK),
        )

        self.assertTrue(result.accepted)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, old_srs)

    def test_status_does_not_change_state(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position
        old_srs = state.srs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_STATUS),
        )

        self.assertTrue(result.accepted)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, old_srs)

    def test_help_does_not_change_state_and_lists_future_commands(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position
        old_srs = state.srs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_HELP),
        )

        self.assertTrue(result.accepted)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, old_srs)
        self.assertIn("N/E/S/W", result.summary_lines[0])
        self.assertIn("EXIT <dir>", result.summary_lines[0])

    def test_unknown_command_rejected_without_crash(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position
        old_srs = state.srs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_UNKNOWN, raw="FOO"),
        )

        self.assertFalse(result.accepted)
        self.assertEqual(result.command_type, integrated_play.COMMAND_UNKNOWN)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, old_srs)
        self.assertIn("COMMAND rejected: unknown command", result.summary_lines[0])

    def test_direction_command_moves_only_srs(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position
        old_srs = state.srs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("E"),
        )

        self.assertTrue(result.accepted)
        self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)
        self.assertFalse(result.changed_lrs_position)
        self.assertTrue(result.changed_srs_position)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, srs_model.Position(old_srs.x + 1, old_srs.y))
        self.assertTrue(result.summary_lines[0].startswith("MOVE  accepted"))

    def test_repeated_direction_commands_never_move_lrs(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position

        first = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("E"),
        )
        second = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("E"),
        )

        self.assertTrue(first.accepted)
        self.assertTrue(second.accepted)
        self.assertEqual(state.lrs_state.player_position, old_lrs)

    def test_move_route_comma_syntax_moves_only_srs(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("MOVE E,E,N"),
        )

        self.assertTrue(result.accepted)
        self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, srs_model.Position(2, 1))
        self.assertTrue(result.summary_lines[0].startswith("MOVE  accepted"))

    def test_move_route_whitespace_syntax_moves_only_srs(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("MOVE E E N"),
        )

        self.assertTrue(result.accepted)
        self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, srs_model.Position(2, 1))
        self.assertTrue(result.summary_lines[0].startswith("MOVE  accepted"))

    def test_move_invalid_direction_rejected_without_changing_positions(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position
        old_srs = state.srs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("MOVE X"),
        )

        self.assertFalse(result.accepted)
        self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)
        self.assertFalse(result.changed_lrs_position)
        self.assertFalse(result.changed_srs_position)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, old_srs)
        self.assertIn("invalid direction", result.summary_lines[0])

    def test_hud_last_updates_after_move(self) -> None:
        state = integrated_play.create_integrated_game(42)

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("E"),
        )
        rendered = integrated_play.render_integrated_response(state, result)

        self.assertIn("LAST    MOVE  accepted", rendered)

    def test_exit_rejected_without_matching_warp_flag(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position
        state.srs_state = self._replace_srs_position(state.srs_state, srs_model.Position(4, 4))

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("EXIT E"),
        )

        self.assertFalse(result.accepted)
        self.assertEqual(result.command_type, integrated_play.COMMAND_EXIT)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, srs_model.Position(4, 4))
        self.assertIn("no E warp point", result.summary_lines[0])

    def test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west(self) -> None:
        state = integrated_play.create_integrated_game(42)
        state.lrs_state.player_position = (1, 1)
        state.srs_state = self._replace_srs_position(state.srs_state, srs_model.Position(8, 4))

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("EXIT E"),
        )

        self.assertTrue(result.accepted)
        self.assertTrue(result.changed_lrs_position)
        self.assertTrue(result.changed_srs_position)
        self.assertEqual(state.lrs_state.player_position, (2, 1))
        self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 4))
        self.assertIn("EXIT  E accepted from SRS=(9,5)", result.summary_lines[0])
        self.assertIn("LRS   moved E: LRS=(1,1) -> LRS=(2,1)", result.summary_lines[1])
        self.assertIn("SRS   entered sector TYPE=", result.summary_lines[2])
        self.assertIn("at SRS=(1,5)", result.summary_lines[2])

    def test_exit_out_of_bounds_rejected_by_source_warp_contract(self) -> None:
        state = self._topology_fixture((8, 8))
        state.srs_state = replace(state.srs_state, player_position=srs_model.Position(8, 4))
        with patch.object(srs_generate, "create_sector") as generate:
            result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("EXIT E"))
        self.assertFalse(result.accepted)
        self.assertIn("no E warp point", result.summary_lines[0])
        self.assertIn(srs_model.Direction.E, state.srs_state.descriptor.board_edge_directions)
        generate.assert_not_called()

    def test_exit_bounds_defense_rejects_even_if_warp_engine_accepts(self) -> None:
        state = self._topology_fixture((8, 8))
        accepted = srs_model.SrsCommandResult(state=state.srs_state, events=(
            srs_model.SrsTurnEvent(srs_turn=0, event_type=srs_engine.WARP_EXIT_ACCEPTED, payload={}),
        ))
        with patch.object(srs_engine, "apply_srs_command", return_value=accepted), patch.object(srs_generate, "create_sector") as generate:
            result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("EXIT E"))
        self.assertFalse(result.accepted)
        self.assertIn("would leave LRS map", result.summary_lines[0])
        generate.assert_not_called()

    def test_known_routes_do_not_override_actual_open_edge(self) -> None:
        state = integrated_play.create_integrated_game(42)
        edge = lrs_engine.simulate.normalize_edge((1, 1), (2, 1))
        self.assertNotIn(edge, state.lrs_state.actual_map.rift_edges)
        state.lrs_state.known_routes[edge] = lrs_engine.ROUTE_RIFT
        state.srs_state = self._replace_srs_position(state.srs_state, srs_model.Position(8, 4))
        result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("EXIT E"))
        self.assertTrue(result.accepted)

    def test_exit_invalid_direction_rejected_without_changing_positions(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position
        old_srs = state.srs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("EXIT X"),
        )

        self.assertFalse(result.accepted)
        self.assertEqual(result.command_type, integrated_play.COMMAND_EXIT)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, old_srs)
        self.assertIn("invalid direction", result.summary_lines[0])

    def test_hud_last_updates_after_exit(self) -> None:
        state = integrated_play.create_integrated_game(42)
        state.lrs_state.player_position = (1, 1)
        state.srs_state = self._replace_srs_position(state.srs_state, srs_model.Position(8, 4))

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("EXIT E"),
        )
        rendered = integrated_play.render_integrated_response(state, result)

        self.assertIn("LAST    SRS   entered sector TYPE=", rendered)

    def test_initial_board_edges_have_no_warp_flags(self) -> None:
        state = integrated_play.create_integrated_game(42).srs_state
        self.assertEqual(state.descriptor.board_edge_directions, frozenset({srs_model.Direction.S, srs_model.Direction.W}))
        self.assertFalse(state.actual_map.cell_at(srs_model.Position(0, 0)).warp_flags)

    def test_exit_from_non_center_edge_warp_is_accepted(self) -> None:
        state = integrated_play.create_integrated_game(42)
        state.lrs_state.player_position = (1, 1)
        state.srs_state = self._replace_srs_position(state.srs_state, srs_model.Position(8, 0))

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("EXIT E"),
        )

        self.assertTrue(result.accepted)
        self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 4))
        self.assertEqual(state.lrs_state.player_position, (2, 1))

    def test_exit_south_from_initial_position_is_rejected_by_lrs_bounds(self) -> None:
        state = integrated_play.create_integrated_game(42)

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("EXIT S"),
        )

        self.assertFalse(result.accepted)
        self.assertEqual(state.lrs_state.player_position, (1, 1))
        self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 0))
        self.assertIn("no S warp point", result.summary_lines[0])

    def test_exit_west_from_initial_position_is_rejected_by_lrs_bounds(self) -> None:
        state = integrated_play.create_integrated_game(42)

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("EXIT W"),
        )

        self.assertFalse(result.accepted)
        self.assertEqual(state.lrs_state.player_position, (1, 1))
        self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 0))
        self.assertIn("no W warp point", result.summary_lines[0])

    def test_resource_sector_places_resource_cache(self) -> None:
        state = integrated_play.create_integrated_game(42)
        state.srs_state = self._fixture_sector(state, "R")

        cache_cell = state.srs_state.actual_map.cell_at(state.srs_state.objects["resource-cache-1"].position)

        self.assertEqual(cache_cell.object_id, "resource-cache-1")
        self.assertEqual(
            state.srs_state.objects["resource-cache-1"].object_type,
            srs_model.SrsObjectType.RESOURCE_CACHE,
        )

    def test_base_sector_places_station(self) -> None:
        state = integrated_play.create_integrated_game(42)
        state.srs_state = self._fixture_sector(state, "B")

        station_cell = state.srs_state.actual_map.cell_at(state.srs_state.objects["station-1"].position)

        self.assertEqual(station_cell.object_id, "station-1")
        self.assertEqual(
            state.srs_state.objects["station-1"].object_type,
            srs_model.SrsObjectType.STATION,
        )

    def test_interact_rejected_without_object_or_position_change(self) -> None:
        state = integrated_play.create_integrated_game(42)
        old_lrs = state.lrs_state.player_position
        old_srs = state.srs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("INTERACT"),
        )

        self.assertFalse(result.accepted)
        self.assertEqual(result.command_type, integrated_play.COMMAND_INTERACT)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, old_srs)
        self.assertIn("no object", result.summary_lines[0])

    def test_interact_parser_and_help(self) -> None:
        self.assertEqual(integrated_play.parse_integrated_command(" interact ").kind, integrated_play.COMMAND_INTERACT)
        for text in ("INTERACT object", "I", "USE", "PICKUP", "ACTIVATE"):
            with self.subTest(text=text):
                self.assertEqual(integrated_play.parse_integrated_command(text).kind, integrated_play.COMMAND_UNKNOWN)
        state = integrated_play.create_integrated_game(42)
        result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("HELP"))
        self.assertIn("INTERACT", result.summary_lines[0])

    def test_interact_enemy_presence_rejects_before_target_search(self) -> None:
        state = self._topology_fixture((6, 4))
        enemy = srs_model.SrsEnemyCombatState("e", srs_model.SrsEnemyTier.TIER1, srs_model.Position(0, 0), 1, 1, 1)
        state.srs_state = replace(state.srs_state, combat_state=srs_model.SrsCombatState(enemies={"e": enemy}))
        before_srs, before_lrs = state.srs_state, copy.deepcopy(state.lrs_state)
        with patch.object(integrated_play, "_find_interaction_target_object_id") as find, patch.object(srs_engine, "apply_srs_command") as apply:
            result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("INTERACT"))
        find.assert_not_called()
        apply.assert_not_called()
        self.assertFalse(result.accepted)
        self.assertIn("enemy presence", result.summary_lines[0])
        self.assertEqual(state.srs_state, before_srs)
        self.assertEqual(state.lrs_state, before_lrs)

    def test_generated_objects_interaction_lifecycle(self) -> None:
        for position, object_type in (((6, 4), srs_model.SrsObjectType.RESOURCE_CACHE), ((4, 4), srs_model.SrsObjectType.STATION), ((3, 4), srs_model.SrsObjectType.SALVAGE)):
            with self.subTest(object_type=object_type):
                state = self._topology_fixture(position)
                obj = next(o for o in state.srs_state.objects.values() if o.object_type == object_type)
                if object_type == srs_model.SrsObjectType.STATION:
                    player_pos = next(p for p in (srs_model.Position(obj.position.x + dx, obj.position.y + dy) for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))) if state.srs_state.actual_map.contains(p) and state.srs_state.actual_map.cell_at(p).terrain == srs_model.SrsTerrainType.FLOOR and state.srs_state.actual_map.cell_at(p).object_id is None)
                else:
                    player_pos = obj.position
                player = replace(state.srs_state.player_state, durability=30, energy=2, photon_torpedo_ammo=1, salvage=4)
                state.srs_state = replace(state.srs_state, player_position=player_pos, player_state=player, fuel=8, max_fuel=10, combat_state=srs_model.SrsCombatState(player=player))
                state.srs_state = self._replace_srs_visibility(state.srs_state, obj.position)
                before_lrs = copy.deepcopy(state.lrs_state)
                with patch.object(srs_engine, "apply_srs_command", wraps=srs_engine.apply_srs_command) as apply:
                    result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("INTERACT"))
                command = apply.call_args.args[1]
                self.assertEqual(command.target_object_id, obj.object_id)
                self.assertIsNone(command.salvage_choice)
                self.assertIsNone(command.base_upgrade_choice)
                self.assertTrue(result.accepted)
                self.assertEqual(state.lrs_state, before_lrs)
                self.assertEqual(state.srs_state.player_position, player_pos)
                self.assertEqual(state.srs_state.srs_turn, 1)
                self.assertEqual(state.srs_state.combat_state.player, state.srs_state.player_state)
                self.assertIn(obj.object_id, result.summary_lines[0])
                if object_type == srs_model.SrsObjectType.STATION:
                    self.assertEqual(state.srs_state.fuel, 10)
                    self.assertEqual(state.srs_state.player_state.durability, 100)
                    self.assertEqual(state.srs_state.player_state.energy, 6)
                    self.assertEqual(state.srs_state.player_state.photon_torpedo_ammo, 6)
                    self.assertEqual(state.srs_state.player_state.salvage, 4)
                    self.assertEqual(state.srs_state.player_state, replace(player, durability=100, energy=6, photon_torpedo_ammo=6))
                    self.assertIn(obj.object_id, state.srs_state.persistent_state.activated_object_ids)
                    self.assertTrue(state.srs_state.objects[obj.object_id].activated)
                    self.assertIn("activated reusable", result.summary_lines[-1])
                else:
                    self.assertIn(obj.object_id, state.srs_state.persistent_state.consumed_object_ids)
                    self.assertTrue(state.srs_state.objects[obj.object_id].consumed)
                    if object_type == srs_model.SrsObjectType.SALVAGE:
                        self.assertEqual(state.srs_state.player_state.salvage, 5)
                        self.assertEqual(state.srs_state.player_state.energy, 2)
                        self.assertEqual(state.srs_state.player_state.durability, 30)
                        self.assertEqual(state.srs_state.player_state.photon_torpedo_ammo, 1)
                        self.assertIn("+1 inventory, 4 -> 5, choice=STORE_ONLY", result.summary_lines[-1])
                        rendered = integrated_play.render_integrated_response(state, result)
                        self.assertIn("LAST    SALVAGE acquired", rendered)
                        self.assertIn("SALVAGE=5", rendered)
                        moved = next(p for p in (srs_model.Position(obj.position.x + dx, obj.position.y + dy) for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))) if state.srs_state.actual_map.contains(p) and state.srs_state.actual_map.cell_at(p).terrain == srs_model.SrsTerrainType.FLOOR and state.srs_state.actual_map.cell_at(p).object_id is None)
                        shown = render_display_map(replace(state.srs_state, player_position=moved)).splitlines()[8 - obj.position.y].split()
                        self.assertEqual(shown[obj.position.x + 1], "s")
                    else:
                        self.assertIn("fuel +2 -> 10", result.summary_lines[-1])
                if object_type == srs_model.SrsObjectType.STATION:
                    damaged = replace(state.srs_state.player_state, durability=40, energy=1, photon_torpedo_ammo=2)
                    state.srs_state = replace(state.srs_state, fuel=3, player_state=damaged, combat_state=replace(state.srs_state.combat_state, player=damaged))
                before_again = state.srs_state
                again = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("INTERACT"))
                self.assertEqual(again.accepted, object_type == srs_model.SrsObjectType.STATION)
                if object_type == srs_model.SrsObjectType.STATION:
                    self.assertEqual(state.srs_state.srs_turn, 2)
                    self.assertEqual((state.srs_state.fuel, state.srs_state.player_state.durability, state.srs_state.player_state.energy, state.srs_state.player_state.photon_torpedo_ammo, state.srs_state.player_state.salvage), (10, 100, 6, 6, 4))
                    self.assertEqual(state.srs_state.player_state, state.srs_state.combat_state.player)
                    self.assertEqual(state.srs_state.player_state, replace(player, durability=100, energy=6, photon_torpedo_ammo=6))
                    self.assertTrue(state.srs_state.objects[obj.object_id].activated)
                    self.assertIn(obj.object_id, state.srs_state.persistent_state.activated_object_ids)
                    self.assertIn("activated reusable", again.summary_lines[-1])
                else:
                    self.assertEqual(state.srs_state, before_again)
                    self.assertIn("already consumed", again.summary_lines[0])

    def test_interact_candidate_order_and_consumed_no_fallback(self) -> None:
        state = self._topology_fixture((3, 4))
        center = srs_model.Position(4, 4)
        objects = [
            srs_model.SrsObjectState("station-east", srs_model.SrsObjectType.STATION, srs_model.Position(5, 4)),
            srs_model.SrsObjectState("station-west", srs_model.SrsObjectType.STATION, srs_model.Position(3, 4)),
            srs_model.SrsObjectState("station-south", srs_model.SrsObjectType.STATION, srs_model.Position(4, 3)),
            srs_model.SrsObjectState("cache", srs_model.SrsObjectType.RESOURCE_CACHE, center, consumed=True),
        ]
        state.srs_state = self._with_test_objects(state.srs_state, objects, center)
        self.assertEqual(integrated_play._find_interaction_target_object_id(state.srs_state), "cache")
        before = state.srs_state
        result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("INTERACT"))
        self.assertFalse(result.accepted)
        self.assertIn("already consumed", result.summary_lines[0])
        self.assertIn("cache", result.summary_lines[0])
        self.assertEqual(state.srs_state, before)
        for ordered in (objects[:3], list(reversed(objects[:3]))):
            sector = self._with_test_objects(state.srs_state, ordered, center)
            self.assertEqual(integrated_play._find_interaction_target_object_id(sector), "station-south")
        for ordered in (objects[:2], list(reversed(objects[:2]))):
            sector = self._with_test_objects(state.srs_state, ordered, center)
            self.assertEqual(integrated_play._find_interaction_target_object_id(sector), "station-west")

    def test_interact_rejects_out_of_range_and_full_cache(self) -> None:
        state = self._topology_fixture((6, 4))
        cache = next(o for o in state.srs_state.objects.values() if o.object_type == srs_model.SrsObjectType.RESOURCE_CACHE)
        state.srs_state = replace(state.srs_state, player_position=cache.position, fuel=10, max_fuel=10)
        before = state.srs_state
        result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("INTERACT"))
        self.assertFalse(result.accepted)
        self.assertIn("no effect", result.summary_lines[0])
        self.assertEqual(state.srs_state, before)
        state.srs_state = self._with_test_objects(state.srs_state, [srs_model.SrsObjectState("diagonal", srs_model.SrsObjectType.STATION, srs_model.Position(5, 5))], srs_model.Position(4, 4))
        with patch.object(srs_engine, "apply_srs_command") as apply:
            result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("INTERACT"))
        apply.assert_not_called()
        self.assertFalse(result.accepted)
        self.assertIn("SRS=(5,5)", result.summary_lines[0])

    def test_non_targets_and_distant_pickups_are_excluded(self) -> None:
        center = srs_model.Position(4, 4)
        for object_type, position in ((srs_model.SrsObjectType.STAR, srs_model.Position(3, 4)), (srs_model.SrsObjectType.PLANET, srs_model.Position(3, 4)), (srs_model.SrsObjectType.RESOURCE_CACHE, srs_model.Position(5, 4)), (srs_model.SrsObjectType.SALVAGE, srs_model.Position(4, 5)), (srs_model.SrsObjectType.STATION, srs_model.Position(5, 5))):
            with self.subTest(object_type=object_type):
                state = self._topology_fixture((3, 4))
                obj = srs_model.SrsObjectState("target", object_type, position)
                state.srs_state = self._with_test_objects(state.srs_state, [obj], center)
                self.assertIsNone(integrated_play._find_interaction_target_object_id(state.srs_state))
                with patch.object(srs_engine, "apply_srs_command") as apply:
                    result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("INTERACT"))
                self.assertFalse(result.accepted)
                apply.assert_not_called()

    def test_enemy_drop_salvage_uses_payload_value(self) -> None:
        for tier, value in (("TIER3", 2), ("TIER4", 3)):
            with self.subTest(tier=tier):
                state = self._topology_fixture((3, 4))
                original = next(o for o in state.srs_state.objects.values() if o.object_type == srs_model.SrsObjectType.SALVAGE)
                drop = replace(original, metadata={"reward_source": "ENEMY_DROP", "dropped_by_enemy_id": "e", "dropped_by_enemy_tier": tier, "salvage_value": value})
                state.srs_state = self._with_test_objects(state.srs_state, [drop], drop.position)
                player = replace(state.srs_state.player_state, energy=1, salvage=4)
                state.srs_state = replace(state.srs_state, player_state=player)
                result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("INTERACT"))
                self.assertTrue(result.accepted)
                self.assertEqual(state.srs_state.player_state.salvage, 4 + value)
                self.assertEqual(state.srs_state.player_state.energy, 1)
                self.assertIn(f"+{value} inventory, 4 -> {4 + value}, choice=STORE_ONLY", result.summary_lines[-1])

    def test_resource_cache_interact_accepted_without_changing_lrs(self) -> None:
        state = integrated_play.create_integrated_game(42)
        state.srs_state = self._fixture_sector(state, "R")
        state.srs_state = replace(
            state.srs_state,
            player_position=state.srs_state.objects["resource-cache-1"].position,
            fuel=3,
            max_fuel=9,
        )
        old_lrs = state.lrs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("INTERACT"),
        )
        rendered = integrated_play.render_integrated_response(state, result)

        self.assertTrue(result.accepted)
        self.assertEqual(result.command_type, integrated_play.COMMAND_INTERACT)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertIn("resource-cache-1", state.srs_state.persistent_state.consumed_object_ids)
        self.assertTrue(state.srs_state.objects["resource-cache-1"].consumed)
        self.assertTrue(any("CACHE acquired" in line for line in result.summary_lines))
        self.assertIn("LAST    CACHE acquired", rendered)

    def test_station_interact_accepted_without_changing_lrs(self) -> None:
        state = integrated_play.create_integrated_game(42)
        state.srs_state = self._fixture_sector(state, "B")
        state.srs_state = replace(
            state.srs_state,
            player_position=srs_model.Position(state.srs_state.objects["station-1"].position.x - 1, state.srs_state.objects["station-1"].position.y),
            fuel=2,
            max_fuel=9,
        )
        old_lrs = state.lrs_state.player_position
        old_srs = state.srs_state.player_position

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("INTERACT"),
        )
        rendered = integrated_play.render_integrated_response(state, result)

        self.assertTrue(result.accepted)
        self.assertEqual(state.lrs_state.player_position, old_lrs)
        self.assertEqual(state.srs_state.player_position, old_srs)
        self.assertIn("station-1", state.srs_state.persistent_state.activated_object_ids)
        self.assertTrue(state.srs_state.objects["station-1"].activated)
        self.assertTrue(any("BASE station activated" in line for line in result.summary_lines))
        self.assertIn("LAST    BASE station activated", rendered)

    def test_repeated_resource_cache_interact_is_rejected_after_consumption(self) -> None:
        state = integrated_play.create_integrated_game(42)
        state.srs_state = self._fixture_sector(state, "R")
        state.srs_state = replace(
            state.srs_state,
            player_position=state.srs_state.objects["resource-cache-1"].position,
            fuel=3,
            max_fuel=9,
        )

        first = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("INTERACT"),
        )
        second = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("INTERACT"),
        )

        self.assertTrue(first.accepted)
        self.assertFalse(second.accepted)
        self.assertIn("already consumed", second.summary_lines[0])

    def test_consumed_resource_cache_symbol_is_visible_after_player_moves_off_cell(self) -> None:
        state = integrated_play.create_integrated_game(42)
        state.srs_state = self._fixture_sector(state, "R")
        state.srs_state = replace(
            self._replace_srs_visibility(state.srs_state, state.srs_state.objects["resource-cache-1"].position),
            player_position=state.srs_state.objects["resource-cache-1"].position,
            fuel=3,
            max_fuel=9,
        )

        result = integrated_play.execute_integrated_command(
            state,
            integrated_play.parse_integrated_command("INTERACT"),
        )
        cache_position = state.srs_state.objects["resource-cache-1"].position
        other = next(srs_model.Position(x, y) for y in range(9) for x in range(9)
                     if srs_model.Position(x, y) != cache_position
                     and state.srs_state.actual_map.cell_at(srs_model.Position(x, y)).terrain == srs_model.SrsTerrainType.FLOOR
                     and state.srs_state.actual_map.cell_at(srs_model.Position(x, y)).object_id is None)
        state.srs_state = self._replace_srs_position(state.srs_state, other)
        rows = render_display_map(state.srs_state).splitlines()
        cells = rows[8 - cache_position.y].split()
        self.assertEqual(cells[0], str(cache_position.y + 1))
        self.assertEqual(cells[cache_position.x + 1], "r")

    def test_response_section_order(self) -> None:
        state = integrated_play.create_integrated_game(42)
        result = integrated_play.IntegratedCommandResult(
            accepted=True,
            command_type="INIT",
            summary_lines=("GAME  started seed=42",),
        )

        rendered = integrated_play.render_integrated_response(state, result)

        result_index = rendered.find("RESULT\n")
        lrs_index = rendered.find("\nLRS\n")
        srs_index = rendered.find("\nSRS\n")
        hud_index = rendered.find("\nHUD\n")
        self.assertTrue(result_index < lrs_index < srs_index < hud_index)

    def test_readme_mentions_integrated_cli(self) -> None:
        readme = (REPOSITORY_ROOT / "README.md").read_text(encoding="utf-8")

        self.assertIn("integrated_play.py", readme)
        self.assertIn("python integrated_play.py --seed 42", readme)

    def test_initial_display_snapshot_contains_expected_sections_in_order(self) -> None:
        _, stdout, _ = self.run_cli(["--seed", "42"], "Q\n")

        expected_fragments = [
            "RESULT\n",
            "GAME  started seed=42",
            "LRS\n",
            "  +---+---+---+---+---+---+---+---+\n",
            "SRS\n",
            " 9  ",
            "HUD\n",
            "SECTOR",
            "COMMAND> ",
        ]
        current_index = -1
        for fragment in expected_fragments:
            next_index = stdout.find(fragment, current_index + 1)
            self.assertNotEqual(next_index, -1, fragment)
            self.assertGreater(next_index, current_index, fragment)
            current_index = next_index

        self.assertIn(" 1  @ . . ? ? ? ? ? ?", stdout)
        self.assertIn("SECTOR  LRS=(1,1)  TYPE=NORMAL  SRS=(1,1)  SENSOR=5x5", stdout)

    def test_descriptors_follow_actual_topology_and_are_symmetric(self) -> None:
        state = integrated_play.create_integrated_game(42).lrs_state
        for position, symbol in state.actual_map.cells.items():
            descriptor = integrated_play._sector_descriptor(state, position)
            for name, direction in integrated_play._DIRECTION_ENUM.items():
                neighbor = integrated_play._exit_destination(position, name)
                if not lrs_engine.is_inside_board(neighbor):
                    self.assertIn(direction, descriptor.board_edge_directions)
                else:
                    edge = integrated_play._normalize_lrs_edge(position, neighbor)
                    opposite = integrated_play._DIRECTION_ENUM[integrated_play._opposite_direction(name)]
                    other = integrated_play._sector_descriptor(state, neighbor)
                    if edge in state.actual_map.rift_edges:
                        self.assertIn(direction, descriptor.rift_blocked_edges)
                        self.assertIn(opposite, other.rift_blocked_edges)
                    else:
                        self.assertIn(direction, descriptor.allowed_exit_edges)
                        self.assertIn(opposite, other.allowed_exit_edges)
            if symbol == ".":
                self.assertEqual(descriptor.sector_type, srs_model.SectorType.RIFT if descriptor.rift_blocked_edges else srs_model.SectorType.NORMAL)
        position = next(p for p in state.actual_map.cells if integrated_play._sector_descriptor(state, p).board_edge_directions)
        descriptor = integrated_play._sector_descriptor(state, position, "S")
        self.assertEqual(descriptor.spawn_position, srs_generate.EDGE_POSITIONS[srs_model.Direction.S])
        self.assertEqual(descriptor.allowed_exit_edges, integrated_play._sector_descriptor(state, position).allowed_exit_edges)

    def test_generation_observation_reproducibility_and_initial_fuel(self) -> None:
        state = integrated_play.create_integrated_game(42)
        first = state.srs_state
        second = integrated_play._create_srs_for_sector(state.lrs_state, state.lrs_state.player_position)
        self.assertEqual(first.actual_map, second.actual_map)
        self.assertEqual(first.objects, second.objects)
        self.assertEqual((first.fuel, first.max_fuel), (16, 16))
        self.assertEqual(first.known_state.visited_cells, frozenset({first.player_position}))
        self.assertEqual(first.known_state.discovered_cells, first.persistent_state.discovered_cells)
        self.assertEqual(set(first.known_state.known_cells), set(first.known_state.discovered_cells))

    def test_exit_preserves_ship_state_and_generation_failure_is_atomic(self) -> None:
        state = integrated_play.create_integrated_game(42)
        state.srs_state = replace(state.srs_state, player_position=srs_model.Position(8, 4), fuel=7, max_fuel=20,
                                  player_state=replace(state.srs_state.player_state, energy=2))
        before_lrs = copy.deepcopy(state.lrs_state)
        before_srs = state.srs_state
        before_summary = state.last_event_summary
        with patch.object(srs_generate, "create_sector", side_effect=ValueError("generation failed")):
            with self.assertRaisesRegex(ValueError, "generation failed"):
                integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("EXIT E"))
        self.assertEqual(state.lrs_state, before_lrs)
        self.assertIs(state.srs_state, before_srs)
        self.assertEqual(state.last_event_summary, before_summary)
        result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("EXIT E"))
        self.assertTrue(result.accepted)
        self.assertEqual((state.srs_state.fuel, state.srs_state.max_fuel), (7, 20))
        self.assertEqual(state.srs_state.player_state, before_srs.player_state)
        self.assertEqual(state.srs_state.srs_turn, 0)
        self.assertIsNone(state.srs_state.combat_state)

    def test_actual_rift_rejected_despite_unknown_or_open_route(self) -> None:
        edge = lrs_engine.simulate.normalize_edge((4, 4), (4, 5))
        for known in (None, lrs_engine.ROUTE_OPEN):
            for bypass_warp in (False, True):
                with self.subTest(known=known, bypass_warp=bypass_warp):
                    state = self._topology_fixture((4, 4))
                    if known is not None:
                        state.lrs_state.known_routes[edge] = known
                    state.srs_state = replace(state.srs_state, player_position=srs_model.Position(4, 8), fuel=7)
                    before_lrs = copy.deepcopy(state.lrs_state)
                    before_srs = state.srs_state
                    accepted = srs_model.SrsCommandResult(state=before_srs, events=(
                        srs_model.SrsTurnEvent(srs_turn=0, event_type=srs_engine.WARP_EXIT_ACCEPTED, payload={}),
                    ))
                    with patch.object(srs_generate, "create_sector") as generate:
                        if bypass_warp:
                            with patch.object(srs_engine, "apply_srs_command", return_value=accepted):
                                result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("EXIT N"))
                        else:
                            result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("EXIT N"))
                    self.assertFalse(result.accepted)
                    self.assertEqual(state.lrs_state, before_lrs)
                    self.assertIs(state.srs_state, before_srs)
                    generate.assert_not_called()
                    self.assertIn("blocked by RIFT" if bypass_warp else "no N warp point", result.summary_lines[0])

    def test_all_symbols_keep_profiles_with_rift_edges(self) -> None:
        mapping = {"S": srs_model.SectorType.NORMAL, "H": srs_model.SectorType.NORMAL,
                   "B": srs_model.SectorType.BASE, "R": srs_model.SectorType.RESOURCE,
                   "N": srs_model.SectorType.NEBULA, "A": srs_model.SectorType.ASTEROID,
                   "@": srs_model.SectorType.GRAVITY, ".": srs_model.SectorType.RIFT}
        for symbol, expected in mapping.items():
            with self.subTest(symbol=symbol):
                state = self._topology_fixture((3, 3)).lrs_state
                pos = next(p for p, cell in state.actual_map.cells.items() if cell == symbol)
                neighbor = next(integrated_play._exit_destination(pos, d) for d in "NESW"
                                if lrs_engine.is_inside_board(integrated_play._exit_destination(pos, d))
                                and state.actual_map.cells[integrated_play._exit_destination(pos, d)] == ".")
                state.actual_map = replace(state.actual_map, rift_edges=(integrated_play._normalize_lrs_edge(pos, neighbor),))
                descriptor = integrated_play._sector_descriptor(state, pos)
                self.assertEqual(descriptor.sector_type, expected)
                self.assertTrue(descriptor.rift_blocked_edges)
                ingress = next(iter(descriptor.allowed_exit_edges))
                generated = integrated_play._create_srs_for_sector(state, pos, ingress.value)
                self.assertEqual(generated.descriptor.sector_type, descriptor.sector_type)
                self.assertEqual(generated.descriptor.rift_blocked_edges, descriptor.rift_blocked_edges)
        state = self._topology_fixture((3, 3)).lrs_state
        self.assertEqual(integrated_play._sector_descriptor(state, (3, 3)).sector_type, srs_model.SectorType.NORMAL)

    def test_mixed_profile_entry_observation_and_hidden_rift(self) -> None:
        for source, dest, expected, object_id in (((3, 4), (4, 4), srs_model.SectorType.BASE, "station-1"),
                                                   ((5, 4), (6, 4), srs_model.SectorType.RESOURCE, "resource-cache-1"),
                                                   ((3, 6), (4, 6), srs_model.SectorType.NEBULA, None)):
            with self.subTest(destination=dest):
                state = self._topology_fixture(source)
                state.srs_state = replace(state.srs_state, player_position=srs_model.Position(8, 4))
                result = integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("EXIT E"))
                self.assertTrue(result.accepted)
                srs = state.srs_state
                self.assertEqual(state.lrs_state.player_position, dest)
                self.assertEqual(srs.descriptor.sector_type, expected)
                self.assertEqual(srs.player_position, srs_generate.EDGE_POSITIONS[srs_model.Direction.W])
                self.assertIn(srs_model.Direction.W, srs.descriptor.allowed_exit_edges)
                self.assertIn(srs_model.Direction.W, srs.actual_map.cell_at(srs.player_position).warp_flags)
                if object_id:
                    self.assertIn(object_id, srs.objects)
                self.assertEqual(srs.known_state.discovered_cells, srs_engine.observation_area(srs.actual_map, center=srs.player_position, size=5))
                self.assertEqual(srs.known_state.discovered_cells, srs.persistent_state.discovered_cells)
                self.assertEqual(srs.known_state.visited_cells, frozenset({srs.player_position}))
                self.assertIn("SENSOR=5x5", integrated_play.render_integrated_response(state, result))
                if object_id:
                    self.assertIn(srs_model.Direction.N, srs.descriptor.rift_blocked_edges)
                    edge = integrated_play._normalize_lrs_edge(dest, (dest[0], dest[1] + 1))
                    self.assertNotIn(edge, state.lrs_state.known_routes)
                    self.assertNotIn(srs_model.Position(4, 8), srs.known_state.discovered_cells)
                    rendered = integrated_play.render_integrated_response(state, result)
                    self.assertNotIn("blocked by RIFT", rendered)
                    from display import render_lrs_border_light_map
                    lrs_before = render_lrs_border_light_map(state.lrs_state)
                    state.lrs_state.actual_map = replace(state.lrs_state.actual_map, rift_edges=())
                    self.assertEqual(render_lrs_border_light_map(state.lrs_state), lrs_before)

    def test_observation_failure_does_not_commit_transition(self) -> None:
        state = self._topology_fixture((3, 4))
        state.srs_state = replace(state.srs_state, player_position=srs_model.Position(8, 4))
        before_lrs, before_srs, before_summary = copy.deepcopy(state.lrs_state), state.srs_state, state.last_event_summary
        with patch.object(srs_engine, "reveal_observation", side_effect=ValueError("observation failed")):
            with self.assertRaisesRegex(ValueError, "observation failed"):
                integrated_play.execute_integrated_command(state, integrated_play.parse_integrated_command("EXIT E"))
        self.assertEqual(state.lrs_state, before_lrs)
        self.assertIs(state.srs_state, before_srs)
        self.assertEqual(state.last_event_summary, before_summary)

    def _topology_fixture(self, position):
        cells = filled_cells()
        cells.update({(4, 6): "N", (2, 6): "A", (6, 6): "@"})
        edges = tuple(integrated_play._normalize_lrs_edge(a, b) for a, b in
                      (((4, 4), (4, 5)), ((6, 4), (6, 5))))
        actual = make_actual_map(cells=cells, base_position=(4, 4), resource_positions=((6, 4),), rift_edges=edges)
        lrs = make_lrs_state(actual_map=actual, player_position=position)
        srs = integrated_play._create_srs_for_sector(lrs, position)
        return integrated_play.IntegratedGameState(lrs_state=lrs, srs_state=srs, last_event_summary="before")

    def _replace_srs_position(
        self,
        state: srs_model.SrsGameState,
        position: srs_model.Position,
    ) -> srs_model.SrsGameState:
        return replace(state, player_position=position)

    def _replace_srs_visibility(self, state, center):
        return srs_engine.reveal_observation(state, center=center, contracts=integrated_play.SRS_CONTRACTS)

    def _fixture_sector(self, state, symbol):
        position = next(p for p, value in state.lrs_state.actual_map.cells.items() if value == symbol)
        return integrated_play._create_srs_for_sector(state.lrs_state, position)

    def _with_test_objects(self, sector, objects, player_position):
        cells = [[replace(cell, object_id=None) for cell in row] for row in sector.actual_map.cells]
        for obj in objects:
            cells[obj.position.y][obj.position.x] = replace(cells[obj.position.y][obj.position.x], terrain=srs_model.SrsTerrainType.FLOOR, object_id=obj.object_id)
        actual_map = replace(sector.actual_map, cells=tuple(tuple(row) for row in cells))
        known = replace(sector.known_state, known_cells={p: actual_map.cell_at(p) for p in sector.known_state.known_cells})
        persistent = replace(sector.persistent_state,
            celestial_body_positions={obj.object_id: obj.position for obj in objects if obj.object_type in (srs_model.SrsObjectType.STAR, srs_model.SrsObjectType.PLANET)},
            consumed_object_ids=frozenset(obj.object_id for obj in objects if obj.consumed),
            activated_object_ids=frozenset(obj.object_id for obj in objects if obj.activated))
        return replace(sector, actual_map=actual_map, known_state=known, persistent_state=persistent, objects={obj.object_id: obj for obj in objects}, player_position=player_position)
