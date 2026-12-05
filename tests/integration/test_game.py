import copy
from dataclasses import replace
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from galactic_exodus.game import engine, sector
from galactic_exodus.game.commands import IntegratedCommand
from galactic_exodus.lrs import model as lrs_model
from galactic_exodus.srs import engine as srs_engine, generate as srs_generate, log as srs_log
from galactic_exodus.srs.contracts import load_default_contracts
from galactic_exodus.srs.model import (
    Direction, Position, SrsCombatState, SrsCommandResult, SrsEnemyCombatState,
    SrsEnemyTier, SrsObjectState, SrsObjectType, SrsTerrainType, SrsTurnEvent,
)
from tests.unit.lrs.test_engine import filled_cells, make_actual_map, make_state


class IntegratedGameTests(unittest.TestCase):
    def setUp(self):
        self.contracts = load_default_contracts()
        self.state = engine.create_game(42, contracts=self.contracts)

    def apply(self, kind, *directions):
        return engine.apply_command(self.state, IntegratedCommand(kind, directions), contracts=self.contracts)

    def test_move_route_moves_only_srs_and_invalid_direction_is_atomic(self):
        result = self.apply("MOVE", "E", "E", "N")
        self.assertTrue(result.accepted)
        self.assertIsNone(result.reason)
        self.assertFalse(result.changed_lrs_position)
        self.assertTrue(result.changed_srs_position)
        self.assertEqual(result.srs_after, Position(2, 1))
        self.assertTrue(result.events)
        before = self.state.srs_state
        rejected = self.apply("MOVE", "X")
        self.assertFalse(rejected.accepted)
        self.assertEqual(rejected.reason, "INVALID_DIRECTION")
        self.assertIs(self.state.srs_state, before)

    def test_empty_and_rejected_srs_events_are_preserved(self):
        for events, reason in (((), None), ((SrsTurnEvent(0, srs_log.MOVE_REJECTED, {"outcome": "BLOCKED"}),), "BLOCKED")):
            with self.subTest(reason=reason):
                response = SrsCommandResult(self.state.srs_state, events)
                with patch.object(srs_engine, "apply_srs_command", return_value=response):
                    result = self.apply("MOVE", "E")
                self.assertFalse(result.accepted)
                self.assertEqual(result.reason, reason)
                self.assertEqual(result.events, events)

    def test_move_partial_route_retains_all_srs_events(self):
        result = self.apply("MOVE", "E", "E", "S")
        self.assertTrue(result.accepted)
        self.assertEqual(result.srs_after, Position(2, 0))
        self.assertEqual(result.events[0].event_type, srs_log.STOPPED_BEFORE_IMPASSABLE)
        self.assertEqual(result.events[0].payload["entered_cells"], [[1, 0], [2, 0]])
        self.assertEqual(result.events[0].payload["blocked_position"], [2, -1])
        self.assertEqual([event.event_type for event in result.events[1:]],
                         [srs_log.OBSERVATION_UPDATED, srs_log.OBSERVATION_UPDATED])

    def test_repeated_moves_never_change_lrs(self):
        before = copy.deepcopy(self.state.lrs_state)
        for direction in ("E", "N", "W", "S"):
            result = self.apply("MOVE", direction)
            self.assertFalse(result.changed_lrs_position)
            self.assertEqual(self.state.lrs_state, before)

    def test_interact_rejects_enemy_before_target_search(self):
        enemy = SrsEnemyCombatState("e", SrsEnemyTier.TIER1, Position(0, 0), 1, 1, 1)
        self.state.srs_state = replace(self.state.srs_state, combat_state=SrsCombatState(enemies={"e": enemy}))
        with patch.object(engine, "_target") as target, patch.object(srs_engine, "apply_srs_command") as apply:
            result = self.apply("INTERACT")
        self.assertEqual(result.reason, "ENEMY_PRESENCE")
        target.assert_not_called()
        apply.assert_not_called()

    def test_resource_interaction_consumes_once_and_keeps_lrs_position(self):
        position = next(p for p, value in self.state.lrs_state.actual_map.cells.items() if value == "R")
        srs = sector.create_srs_for_sector(self.state.lrs_state, position, contracts=self.contracts)
        cache = next(obj for obj in srs.objects.values() if obj.object_type == SrsObjectType.RESOURCE_CACHE)
        self.state.srs_state = replace(srs, player_position=cache.position, fuel=3, max_fuel=9)
        first = self.apply("INTERACT")
        self.assertTrue(first.accepted)
        self.assertEqual(first.events[0].event_type, srs_log.INTERACT_ACCEPTED)
        self.assertFalse(first.changed_lrs_position)
        self.assertTrue(self.state.srs_state.objects[cache.object_id].consumed)
        self.assertIn(cache.object_id, self.state.srs_state.persistent_state.consumed_object_ids)
        second = self.apply("INTERACT")
        self.assertFalse(second.accepted)
        self.assertEqual(second.events[0].event_type, srs_log.INTERACT_REJECTED)

    def test_station_interaction_activates_without_movement(self):
        position = self.state.lrs_state.actual_map.base_position
        srs = sector.create_srs_for_sector(self.state.lrs_state, position, contracts=self.contracts)
        station = next(obj for obj in srs.objects.values() if obj.object_type == SrsObjectType.STATION)
        self.state.srs_state = replace(srs, player_position=Position(station.position.x - 1, station.position.y), fuel=2, max_fuel=9)
        result = self.apply("INTERACT")
        self.assertTrue(result.accepted)
        self.assertFalse(result.changed_lrs_position)
        self.assertFalse(result.changed_srs_position)
        self.assertIn(station.object_id, self.state.srs_state.persistent_state.activated_object_ids)
        self.assertTrue(self.state.srs_state.objects[station.object_id].activated)

    def test_full_resource_cache_rejects_without_consuming(self):
        position = next(p for p, value in self.state.lrs_state.actual_map.cells.items() if value == "R")
        srs = sector.create_srs_for_sector(self.state.lrs_state, position, contracts=self.contracts)
        cache = next(obj for obj in srs.objects.values() if obj.object_type == SrsObjectType.RESOURCE_CACHE)
        self.state.srs_state = replace(srs, player_position=cache.position, fuel=10, max_fuel=10)
        before = self.state.srs_state
        result = self.apply("INTERACT")
        self.assertFalse(result.accepted)
        self.assertEqual(result.events[0].event_type, srs_log.INTERACT_REJECTED)
        self.assertEqual(self.state.srs_state, before)

    def test_generated_objects_lifecycle_and_default_choices(self):
        actual = make_actual_map(cells=filled_cells(), base_position=(4, 4), resource_positions=((6, 4),))
        for position, kind in (((6, 4), SrsObjectType.RESOURCE_CACHE),
                               ((4, 4), SrsObjectType.STATION), ((3, 4), SrsObjectType.SALVAGE)):
            with self.subTest(kind=kind):
                lrs = make_state(actual_map=actual, player_position=position)
                srs = sector.create_srs_for_sector(lrs, position, contracts=self.contracts)
                obj = next(o for o in srs.objects.values() if o.object_type == kind)
                if kind == SrsObjectType.STATION:
                    player_pos = next(p for p in (Position(obj.position.x + dx, obj.position.y + dy)
                                                  for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)))
                                      if srs.actual_map.contains(p) and srs.actual_map.cell_at(p).terrain == SrsTerrainType.FLOOR
                                      and srs.actual_map.cell_at(p).object_id is None)
                else:
                    player_pos = obj.position
                player = replace(srs.player_state, durability=30, energy=2, photon_torpedo_ammo=1, salvage=4)
                srs = replace(srs, player_position=player_pos, player_state=player, fuel=8, max_fuel=10,
                              combat_state=SrsCombatState(player=player))
                self.state.lrs_state, self.state.srs_state = lrs, srs
                before_lrs = copy.deepcopy(lrs)
                with patch.object(srs_engine, "apply_srs_command", wraps=srs_engine.apply_srs_command) as apply:
                    result = self.apply("INTERACT")
                command = apply.call_args.args[1]
                self.assertEqual(command.target_object_id, obj.object_id)
                self.assertIsNone(command.salvage_choice)
                self.assertIsNone(command.base_upgrade_choice)
                self.assertTrue(result.accepted)
                self.assertEqual(self.state.lrs_state, before_lrs)
                current = self.state.srs_state
                self.assertEqual((current.player_position, current.srs_turn), (player_pos, 1))
                self.assertEqual(current.combat_state.player, current.player_state)
                if kind == SrsObjectType.STATION:
                    self.assertEqual((current.fuel, current.player_state.durability, current.player_state.energy,
                                      current.player_state.photon_torpedo_ammo, current.player_state.salvage), (10, 100, 6, 6, 4))
                    self.assertIn(obj.object_id, current.persistent_state.activated_object_ids)
                    damaged = replace(current.player_state, durability=40, energy=1, photon_torpedo_ammo=2)
                    self.state.srs_state = replace(current, fuel=3, player_state=damaged,
                                                   combat_state=replace(current.combat_state, player=damaged))
                else:
                    self.assertIn(obj.object_id, current.persistent_state.consumed_object_ids)
                    self.assertTrue(current.objects[obj.object_id].consumed)
                    if kind == SrsObjectType.SALVAGE:
                        self.assertEqual((current.player_state.salvage, current.player_state.energy,
                                          current.player_state.durability, current.player_state.photon_torpedo_ammo), (5, 2, 30, 1))
                    else:
                        self.assertEqual(current.fuel, 10)
                before_again = self.state.srs_state
                again = self.apply("INTERACT")
                self.assertEqual(again.accepted, kind == SrsObjectType.STATION)
                if kind == SrsObjectType.STATION:
                    current = self.state.srs_state
                    self.assertEqual((current.srs_turn, current.fuel, current.player_state.durability,
                                      current.player_state.energy, current.player_state.photon_torpedo_ammo,
                                      current.player_state.salvage), (2, 10, 100, 6, 6, 4))
                    self.assertEqual(current.player_state, current.combat_state.player)
                else:
                    self.assertEqual(self.state.srs_state, before_again)

    def test_interact_selects_consumed_same_cell_before_stations_without_fallback(self):
        center = Position(4, 4)
        objects = {
            "cache": SrsObjectState("cache", SrsObjectType.RESOURCE_CACHE, center, consumed=True),
            "station": SrsObjectState("station", SrsObjectType.STATION, Position(3, 4)),
        }
        old = self.state.srs_state
        cells = [[replace(cell, object_id=None) for cell in row] for row in old.actual_map.cells]
        for obj in objects.values():
            cells[obj.position.y][obj.position.x] = replace(cells[obj.position.y][obj.position.x], object_id=obj.object_id)
        actual = replace(old.actual_map, cells=tuple(tuple(row) for row in cells))
        known = replace(old.known_state, known_cells={p: actual.cell_at(p) for p in old.known_state.known_cells})
        persistent = replace(old.persistent_state, celestial_body_positions={}, consumed_object_ids=frozenset({"cache"}))
        self.state.srs_state = replace(old, actual_map=actual, known_state=known, persistent_state=persistent, player_position=center, objects=objects)
        event = SrsTurnEvent(0, srs_log.INTERACT_REJECTED, {"outcome": "ALREADY_CONSUMED"})
        with patch.object(srs_engine, "apply_srs_command", return_value=SrsCommandResult(self.state.srs_state, (event,))) as apply:
            result = self.apply("INTERACT")
        self.assertFalse(result.accepted)
        self.assertEqual(result.reason, "ALREADY_CONSUMED")
        self.assertEqual(result.events, (event,))
        self.assertEqual(apply.call_args.args[1].target_object_id, "cache")
        self.assertEqual(apply.call_count, 1)

    def test_target_selection_order_and_range(self):
        center = Position(4, 4)
        def obj(name, kind, x, y):
            return SrsObjectState(name, kind, Position(x, y))
        stations = [obj("east", SrsObjectType.STATION, 5, 4),
                    obj("west", SrsObjectType.STATION, 3, 4),
                    obj("south", SrsObjectType.STATION, 4, 3)]
        def target(objects):
            state = SimpleNamespace(player_position=center, objects={o.object_id: o for o in objects})
            return engine._target(state, self.contracts)
        self.assertEqual(target(stations), "south")
        self.assertEqual(target(list(reversed(stations))), "south")
        self.assertEqual(target(stations[:2]), "west")
        self.assertEqual(target([obj("z", SrsObjectType.RESOURCE_CACHE, 4, 4),
                                 obj("a", SrsObjectType.SALVAGE, 4, 4)]), "a")
        for kind, pos in ((SrsObjectType.STAR, (3, 4)), (SrsObjectType.PLANET, (3, 4)),
                          (SrsObjectType.RESOURCE_CACHE, (5, 4)), (SrsObjectType.SALVAGE, (4, 5)),
                          (SrsObjectType.STATION, (5, 5))):
            with self.subTest(kind=kind, pos=pos):
                self.assertIsNone(target([obj("out", kind, *pos)]))

    def test_no_target_rejects_without_calling_srs(self):
        with patch.object(engine, "_target", return_value=None), patch.object(srs_engine, "apply_srs_command") as apply:
            result = self.apply("INTERACT")
        self.assertEqual(result.reason, "NO_OBJECT")
        self.assertEqual(result.events[0].payload["position"], self.state.srs_state.player_position)
        apply.assert_not_called()

    def test_exit_success_event_order_and_ship_state(self):
        self.state.srs_state = replace(self.state.srs_state, player_position=Position(8, 4), fuel=7, max_fuel=20,
                                       player_state=replace(self.state.srs_state.player_state, energy=2))
        before = self.state.srs_state
        result = self.apply("EXIT", "E")
        self.assertTrue(result.accepted)
        self.assertEqual([event.kind for event in result.events], ["EXIT_ACCEPTED", "LRS_MOVED", "SRS_ENTERED"])
        self.assertEqual(result.events[0].payload, {"direction": "E", "source_srs_position": Position(8, 4)})
        self.assertEqual(result.events[1].payload, {"direction": "E", "from_position": (1, 1), "to_position": (2, 1)})
        self.assertEqual(result.events[2].payload["position"], Position(0, 4))
        self.assertEqual((self.state.srs_state.fuel, self.state.srs_state.max_fuel), (7, 20))
        self.assertEqual(self.state.srs_state.player_state, before.player_state)
        self.assertEqual(self.state.lrs_state.remaining_fuel, 16)

    def test_exit_invalid_direction_and_empty_warp_events(self):
        before_lrs = copy.deepcopy(self.state.lrs_state)
        before_srs = self.state.srs_state
        with patch.object(srs_engine, "apply_srs_command") as apply:
            invalid = self.apply("EXIT", "X")
        apply.assert_not_called()
        self.assertEqual(invalid.reason, "INVALID_DIRECTION")
        self.assertEqual(invalid.events[0].payload, {"command_type": "EXIT", "reason": "INVALID_DIRECTION"})
        with patch.object(srs_engine, "apply_srs_command", return_value=SrsCommandResult(self.state.srs_state, ())):
            empty = self.apply("EXIT", "E")
        self.assertEqual(empty.reason, "WARP_REJECTED")
        self.assertEqual(empty.events[0].payload, {"command_type": "EXIT", "reason": "WARP_REJECTED", "direction": "E", "position": before_srs.player_position})
        self.assertEqual(self.state.lrs_state, before_lrs)
        self.assertIs(self.state.srs_state, before_srs)

    def test_exit_non_center_edge_uses_actual_open_route(self):
        edge = ((1, 1), (2, 1))
        self.assertNotIn(edge, self.state.lrs_state.actual_map.rift_edges)
        self.state.lrs_state.known_routes[edge] = lrs_model.ROUTE_RIFT
        self.state.srs_state = replace(self.state.srs_state, player_position=Position(8, 0))
        result = self.apply("EXIT", "E")
        self.assertTrue(result.accepted)
        self.assertEqual(result.lrs_after, (2, 1))
        self.assertEqual(result.srs_after, Position(0, 4))
        self.assertEqual(self.state.lrs_state.known_routes[edge], lrs_model.ROUTE_OPEN)

    def test_initial_board_boundaries_reject_exit_before_generation(self):
        for direction, position in (("S", Position(4, 0)), ("W", Position(0, 4))):
            with self.subTest(direction=direction):
                self.state.srs_state = replace(self.state.srs_state, player_position=position)
                before = self.state.srs_state
                with patch.object(sector, "create_srs_for_sector") as generate:
                    result = self.apply("EXIT", direction)
                self.assertFalse(result.accepted)
                self.assertEqual(result.reason, "WARP_REJECTED")
                self.assertIs(self.state.srs_state, before)
                generate.assert_not_called()

    def test_initial_corner_rejects_south_and_west(self):
        before_lrs = copy.deepcopy(self.state.lrs_state)
        before_srs = self.state.srs_state
        for direction in ("S", "W"):
            result = self.apply("EXIT", direction)
            self.assertEqual(result.reason, "WARP_REJECTED")
            self.assertEqual(self.state.lrs_state, before_lrs)
            self.assertIs(self.state.srs_state, before_srs)

    def test_east_board_edge_rejects_warp_before_generation(self):
        self.state.lrs_state.player_position = (8, 8)
        srs = sector.create_srs_for_sector(self.state.lrs_state, (8, 8), contracts=self.contracts)
        self.state.srs_state = replace(srs, player_position=Position(8, 4))
        self.assertIn(Direction.E, srs.descriptor.board_edge_directions)
        with patch.object(srs_generate, "create_sector") as generate:
            result = self.apply("EXIT", "E")
        self.assertFalse(result.accepted)
        self.assertEqual(result.reason, "WARP_REJECTED")
        generate.assert_not_called()

    def test_actual_rift_rejects_unknown_and_open_known_route(self):
        edge = ((1, 1), (2, 1))
        self.state.lrs_state.actual_map = replace(self.state.lrs_state.actual_map, rift_edges=(edge,))
        for known in (None, lrs_model.ROUTE_OPEN):
            for bypass in (False, True):
                with self.subTest(known=known, bypass=bypass):
                    self.state.lrs_state.known_routes.pop(edge, None)
                    if known is not None:
                        self.state.lrs_state.known_routes[edge] = known
                    srs = sector.create_srs_for_sector(self.state.lrs_state, (1, 1), contracts=self.contracts)
                    self.state.srs_state = replace(srs, player_position=Position(8, 4), fuel=7)
                    before_lrs, before_srs = copy.deepcopy(self.state.lrs_state), self.state.srs_state
                    accepted = SrsCommandResult(before_srs, (SrsTurnEvent(0, srs_log.WARP_EXIT_ACCEPTED, {}),))
                    with patch.object(sector, "create_srs_for_sector") as generate:
                        if bypass:
                            with patch.object(srs_engine, "apply_srs_command", return_value=accepted):
                                result = self.apply("EXIT", "E")
                        else:
                            result = self.apply("EXIT", "E")
                    self.assertFalse(result.accepted)
                    self.assertEqual(result.reason, "LRS_RIFT_BLOCKED" if bypass else "WARP_REJECTED")
                    self.assertEqual(self.state.lrs_state, before_lrs)
                    self.assertIs(self.state.srs_state, before_srs)
                    generate.assert_not_called()

    def test_exit_warp_rejection_and_generation_failures_preserve_state(self):
        self.state.srs_state = replace(self.state.srs_state, player_position=Position(4, 4))
        result = self.apply("EXIT", "E")
        self.assertFalse(result.accepted)
        self.assertEqual(result.reason, "WARP_REJECTED")
        self.assertEqual(result.events[0].event_type, srs_log.WARP_EXIT_REJECTED)
        self.state.srs_state = replace(self.state.srs_state, player_position=Position(8, 4))
        before_lrs, before_srs = copy.deepcopy(self.state.lrs_state), self.state.srs_state
        for target in ((srs_generate, "create_sector"), (srs_engine, "reveal_observation")):
            with self.subTest(target=target[1]), patch.object(*target, side_effect=ValueError("failure")):
                with self.assertRaisesRegex(ValueError, "failure"):
                    self.apply("EXIT", "E")
            self.assertEqual(self.state.lrs_state, before_lrs)
            self.assertIs(self.state.srs_state, before_srs)

    def test_exit_defends_bounds_and_actual_rift_after_accepted_warp(self):
        accepted = SrsCommandResult(self.state.srs_state, (SrsTurnEvent(0, srs_log.WARP_EXIT_ACCEPTED, {}),))
        self.state.lrs_state.player_position = (8, 8)
        with patch.object(srs_engine, "apply_srs_command", return_value=accepted), patch.object(sector, "create_srs_for_sector") as generate:
            self.assertEqual(self.apply("EXIT", "E").reason, "LRS_OUT_OF_BOUNDS")
            generate.assert_not_called()
        self.state.lrs_state.player_position = (1, 1)
        self.state.lrs_state.actual_map = replace(self.state.lrs_state.actual_map, rift_edges=(((1, 1), (2, 1)),))
        self.state.lrs_state.known_routes[((1, 1), (2, 1))] = lrs_model.ROUTE_OPEN
        with patch.object(srs_engine, "apply_srs_command", return_value=accepted), patch.object(sector, "create_srs_for_sector") as generate:
            self.assertEqual(self.apply("EXIT", "E").reason, "LRS_RIFT_BLOCKED")
            generate.assert_not_called()
