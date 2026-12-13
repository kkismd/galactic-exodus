import copy
import io
import json
import unittest
from dataclasses import asdict, replace
from pathlib import Path
from unittest.mock import patch

from galactic_exodus.cli.main import CliSession, create_session, execute_command, main
from galactic_exodus.cli.parser import _clean_command_input, parse_integrated_command
from galactic_exodus.cli.render import render_integrated_response
from galactic_exodus.cli.srs_render import render_display_map
from galactic_exodus.cli.lrs_render import render_lrs_border_light_map
from galactic_exodus.game import commands, engine, sector
from galactic_exodus.game.model import GameEvent, IntegratedCommandResult, IntegratedGameState
from galactic_exodus.lrs.topology import normalize_edge
from tests.support.lrs_state import filled_cells, make_actual_map, make_state
from tests.support.game_state import assert_game_state, game_state_snapshot
from galactic_exodus.srs import contracts, engine as srs_engine, generate, model

BASELINE = Path(__file__).resolve().parents[3] / 'docs/evaluations/migration_baseline/integrated-observations.json'


class CliTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contracts = contracts.load_default_contracts()
        cls.records = json.loads(BASELINE.read_text(encoding='utf-8'))

    def test_parser_normalizes_and_distinguishes_invalid_commands(self):
        for text, kind, directions in [(' n ', 'MOVE', ('N',)), ('move n,e', 'MOVE', ('N', 'E')),
                                        ('exit x', 'EXIT', ('X',)), ('exit n e', 'UNKNOWN', ()),
                                        ('MOVE X', 'MOVE', ('X',)), ('q', 'QUIT', ()),
                                        ('interact', 'INTERACT', ())]:
            with self.subTest(text=text):
                command = parse_integrated_command(text)
                self.assertEqual((command.kind, command.directions), (kind, directions))
        for text, kind, directions, raw in ((' e ', 'MOVE', ('E',), 'E'),
                ('move e,e,n', 'MOVE', ('E', 'E', 'N'), 'MOVE E E N'),
                ('move e e n', 'MOVE', ('E', 'E', 'N'), 'MOVE E E N'),
                ('exit e', 'EXIT', ('E',), 'EXIT E'), ('quit', 'QUIT', (), 'QUIT'),
                ('foo', 'UNKNOWN', (), 'FOO')):
            command = parse_integrated_command(text)
            self.assertEqual((command.kind, command.directions, command.raw), (kind, directions, raw))
        self.assertEqual(_clean_command_input('EN\x7f'), 'E')
        self.assertEqual(_clean_command_input('\x00E\r\n'), 'E')
        for text in ('INTERACT object', 'I', 'USE', 'PICKUP', 'ACTIVATE'):
            self.assertEqual(parse_integrated_command(text).kind, 'UNKNOWN')
        self.assertEqual(_clean_command_input('MOX\bVE\x7fE\x01 N\t\n'), 'MOVE N')

    def test_cli_owned_commands_do_not_mutate_state_or_summary(self):
        session = create_session(42, contracts=self.contracts)
        original = engine.create_game(42, contracts=self.contracts)
        summary = session.last_event_summary
        for text in ('HELP', 'LOOK', 'STATUS', 'BOGUS', 'QUIT'):
            result = execute_command(session, parse_integrated_command(text))
            self.assertEqual(session.game, original)
            self.assertEqual(session.last_event_summary, summary)
            self.assertEqual(result.should_quit, text == 'QUIT')
            self.assertEqual(result.accepted, text != 'BOGUS')
            if text == 'HELP':
                self.assertTrue(all(part in result.summary_lines[0] for part in ('N/E/S/W', 'EXIT <dir>', 'INTERACT')))
            if text == 'BOGUS':
                self.assertEqual(result.summary_lines, ('COMMAND rejected: unknown command',))
                self.assertEqual(result.command_type, 'UNKNOWN')

    def test_fixed_game_observation_summaries(self):
        for index, kind in ((1, 'reject_exit'), (3, 'exit'), (4, 'no_object'),
                            (6, 'resource'), (8, 'station'), (10, 'failure'), (12, 'ship')):
            with self.subTest(case=kind):
                record = self.records[index]
                state = engine.create_game(42, contracts=self.contracts)
                if kind in ('reject_exit', 'exit', 'failure', 'ship'):
                    pos = model.Position(4, 4) if kind == 'reject_exit' else model.Position(8, 4)
                    state.srs_state = replace(state.srs_state, player_position=pos)
                if kind in ('failure', 'ship'):
                    state.srs_state = replace(state.srs_state, fuel=7, max_fuel=20,
                        player_state=replace(state.srs_state.player_state, energy=2))
                if kind in ('resource', 'station'):
                    symbol = 'R' if kind == 'resource' else 'B'
                    location = next(p for p, value in state.lrs_state.actual_map.cells.items() if value == symbol)
                    state.srs_state = sector.create_srs_for_sector(state.lrs_state, location, contracts=self.contracts)
                    obj = state.srs_state.objects['resource-cache-1' if kind == 'resource' else 'station-1']
                    pos = obj.position if kind == 'resource' else model.Position(obj.position.x - 1, obj.position.y)
                    state.srs_state = replace(state.srs_state, player_position=pos,
                                              fuel=3 if kind == 'resource' else 2, max_fuel=9)
                session = CliSession(state, self.contracts, record['before']['last_event_summary'])
                assert_game_state(self, session.game, record['before'])
                c = record['command']
                command = commands.IntegratedCommand(c['kind'], tuple(c['directions']), c['raw'])
                if kind == 'failure':
                    before = game_state_snapshot(session.game)
                    previous_summary = session.last_event_summary
                    with patch.object(generate, 'create_sector', side_effect=ValueError('generation failed')):
                        with self.assertRaisesRegex(ValueError, '^generation failed$'):
                            execute_command(session, command)
                    assert_game_state(self, session.game, record['after'])
                    self.assertEqual(game_state_snapshot(session.game), before)
                    self.assertEqual(session.last_event_summary, previous_summary)
                else:
                    result = execute_command(session, command)
                    actual = asdict(result)
                    actual['summary_lines'] = list(actual['summary_lines'])
                    self.assertEqual(actual, record['result'])
                    assert_game_state(self, session.game, record['after'])
                self.assertEqual(session.last_event_summary, record['after']['last_event_summary'])

    def test_rejections_and_empty_events(self):
        session = create_session(42, contracts=self.contracts)
        for kind, reason, expected in [('MOVE', 'INVALID_DIRECTION', 'MOVE  rejected: invalid direction'),
            ('EXIT', 'INVALID_DIRECTION', 'EXIT  rejected: invalid direction'),
            ('INTERACT', 'ENEMY_PRESENCE', 'INTERACT rejected: enemy presence'),
            ('EXIT', 'LRS_OUT_OF_BOUNDS', 'EXIT  rejected: E would leave LRS map'),
            ('EXIT', 'LRS_RIFT_BLOCKED', 'EXIT  rejected: E edge is blocked by RIFT'),
            ('EXIT', 'WARP_REJECTED', 'EXIT  rejected: no E warp point at SRS=(1,1)')]:
            with self.subTest(reason=reason):
                p = session.game.srs_state.player_position
                l = session.game.lrs_state.player_position
                result = IntegratedCommandResult(False, kind, reason, (), l, l, p, p)
                with patch.object(engine, 'apply_command', return_value=result):
                    actual = execute_command(session, commands.IntegratedCommand(kind, ('E',)))
                self.assertEqual(actual.summary_lines, (expected,))
                self.assertEqual(session.last_event_summary, expected)
        p = model.Position(4, 4)
        l = session.game.lrs_state.player_position
        response = IntegratedCommandResult(False, 'INTERACT', 'NO_OBJECT', (), l, l, p, p)
        with patch.object(engine, 'apply_command', return_value=response):
            result = execute_command(session, commands.IntegratedCommand('INTERACT'))
        self.assertIn('SRS=(5,5)', result.summary_lines[0])
        for kind in ('MOVE', 'INTERACT'):
            previous = session.last_event_summary
            p = session.game.srs_state.player_position
            l = session.game.lrs_state.player_position
            with patch.object(engine, 'apply_command', return_value=IntegratedCommandResult(False, kind, None, (), l, l, p, p)):
                self.assertEqual(execute_command(session, commands.IntegratedCommand(kind)).summary_lines, ())
            self.assertEqual(session.last_event_summary, previous)

    def topology_session(self, position):
        cells = filled_cells()
        cells.update({(4, 6): 'N', (2, 6): 'A', (6, 6): '@'})
        edges = tuple(normalize_edge(a, b) for a, b in (((4, 4), (4, 5)), ((6, 4), (6, 5))))
        actual = make_actual_map(cells=cells, base_position=(4, 4), resource_positions=((6, 4),), rift_edges=edges)
        lrs = make_state(actual_map=actual, player_position=position)
        srs = sector.create_srs_for_sector(lrs, position, contracts=self.contracts)
        return CliSession(IntegratedGameState(lrs, srs), self.contracts, 'before')

    def test_exit_formats_game_events_independently_of_state_and_coordinates(self):
        session = create_session(42, contracts=self.contracts)
        events = (GameEvent('EXIT_ACCEPTED', {'direction': 'W', 'source_srs_position': model.Position(7, 2)}),
                  GameEvent('LRS_MOVED', {'direction': 'W', 'from_position': (4, 2), 'to_position': (3, 2)}),
                  GameEvent('SRS_ENTERED', {'sector_type': 'NEBULA', 'position': model.Position(8, 4)}))
        p = session.game.srs_state.player_position
        l = session.game.lrs_state.player_position
        response = IntegratedCommandResult(True, 'EXIT', None, events, l, l, p, p)
        with patch.object(engine, 'apply_command', return_value=response):
            result = execute_command(session, commands.IntegratedCommand('EXIT', ('E',)))
        self.assertEqual(result.summary_lines, ('EXIT  W accepted from SRS=(8,3)',
            'LRS   moved W: LRS=(4,2) -> LRS=(3,2)', 'SRS   entered sector TYPE=NEBULA at SRS=(9,5)'))
        self.assertFalse(result.changed_lrs_position)
        self.assertFalse(result.changed_srs_position)
        self.assertEqual(session.last_event_summary, result.summary_lines[-1])

    def test_exit_rejection_messages_with_real_game(self):
        for direction in ('S', 'W'):
            session = create_session(42, contracts=self.contracts)
            before = game_state_snapshot(session.game)
            result = execute_command(session, parse_integrated_command('EXIT ' + direction))
            self.assertFalse(result.accepted)
            self.assertEqual(result.command_type, 'EXIT')
            self.assertIn('no ' + direction + ' warp point', result.summary_lines[0])
            self.assertFalse(result.changed_lrs_position)
            self.assertFalse(result.changed_srs_position)
            self.assertEqual(game_state_snapshot(session.game), before)
        session = self.topology_session((8, 8))
        session.game.srs_state = replace(session.game.srs_state, player_position=model.Position(8, 4))
        before = game_state_snapshot(session.game)
        result = execute_command(session, parse_integrated_command('EXIT E'))
        self.assertFalse(result.accepted)
        self.assertEqual(result.command_type, 'EXIT')
        self.assertIn('no E warp point', result.summary_lines[0])
        self.assertFalse(result.changed_lrs_position)
        self.assertFalse(result.changed_srs_position)
        self.assertEqual(game_state_snapshot(session.game), before)
        for bypass in (False, True):
            session = self.topology_session((4, 4))
            session.game.srs_state = replace(session.game.srs_state, player_position=model.Position(4, 8), fuel=7)
            if bypass:
                accepted = model.SrsCommandResult(session.game.srs_state, (model.SrsTurnEvent(0, 'WARP_EXIT_ACCEPTED', {}),))
                with patch.object(srs_engine, 'apply_srs_command', return_value=accepted):
                    result = execute_command(session, parse_integrated_command('EXIT N'))
            else:
                result = execute_command(session, parse_integrated_command('EXIT N'))
            self.assertFalse(result.accepted)
            self.assertIn('blocked by RIFT' if bypass else 'no N warp point', result.summary_lines[0])
        session = create_session(42, contracts=self.contracts)
        session.game.lrs_state.player_position = (8, 8)
        accepted_warp = model.SrsCommandResult(
            session.game.srs_state,
            (model.SrsTurnEvent(0, 'WARP_EXIT_ACCEPTED', {}),),
        )
        before = game_state_snapshot(session.game)
        with patch.object(srs_engine, 'apply_srs_command', return_value=accepted_warp), \
                patch.object(sector, 'create_srs_for_sector') as generate_sector:
            result = execute_command(session, parse_integrated_command('EXIT E'))
        self.assertFalse(result.accepted)
        self.assertEqual(result.command_type, 'EXIT')
        self.assertFalse(result.changed_lrs_position)
        self.assertFalse(result.changed_srs_position)
        self.assertIn('would leave LRS map', result.summary_lines[0])
        self.assertEqual(game_state_snapshot(session.game), before)
        generate_sector.assert_not_called()

    def test_invalid_direction_results_preserve_cli_positions(self):
        for raw, kind in (('MOVE X', 'MOVE'), ('EXIT X', 'EXIT')):
            with self.subTest(command=raw):
                session = create_session(42, contracts=self.contracts)
                lrs_before = session.game.lrs_state.player_position
                srs_before = session.game.srs_state.player_position
                result = execute_command(session, parse_integrated_command(raw))
                self.assertFalse(result.accepted)
                self.assertEqual(result.command_type, kind)
                self.assertFalse(result.changed_lrs_position)
                self.assertFalse(result.changed_srs_position)
                self.assertEqual(session.game.lrs_state.player_position, lrs_before)
                self.assertEqual(session.game.srs_state.player_position, srs_before)
                self.assertIn('invalid direction', result.summary_lines[0])

    def test_repeated_cli_moves_are_accepted_and_advance_only_srs(self):
        session = create_session(42, contracts=self.contracts)
        lrs_before = copy.deepcopy(session.game.lrs_state)
        srs_positions = [session.game.srs_state.player_position]
        results = []
        for _ in range(2):
            result = execute_command(session, parse_integrated_command('E'))
            results.append(result)
            srs_positions.append(session.game.srs_state.player_position)
        self.assertTrue(all(result.accepted for result in results))
        self.assertEqual(srs_positions, [model.Position(0, 0), model.Position(1, 0), model.Position(2, 0)])
        self.assertEqual(session.game.lrs_state, lrs_before)

    def test_enemy_interaction_rejection_projects_result_fields(self):
        session = create_session(42, contracts=self.contracts)
        state = session.game.srs_state
        enemy = model.SrsEnemyCombatState('enemy', model.SrsEnemyTier.TIER1, model.Position(0, 0), 1, 1, 1)
        session.game.srs_state = replace(state, combat_state=model.SrsCombatState(enemies={'enemy': enemy}))
        before = game_state_snapshot(session.game)
        result = execute_command(session, parse_integrated_command('INTERACT'))
        self.assertFalse(result.accepted)
        self.assertEqual(result.command_type, 'INTERACT')
        self.assertFalse(result.changed_lrs_position)
        self.assertFalse(result.changed_srs_position)
        self.assertEqual(game_state_snapshot(session.game), before)
        self.assertIn('enemy presence', result.summary_lines[0])

    def test_mixed_sector_entry_hides_unknown_rift(self):
        for source in ((3, 4), (5, 4), (3, 6)):
            session = self.topology_session(source)
            session.game.srs_state = replace(session.game.srs_state, player_position=model.Position(8, 4))
            result = execute_command(session, parse_integrated_command('EXIT E'))
            self.assertTrue(result.accepted)
            destination, sector_type, object_id = {
                (3, 4): ((4, 4), model.SectorType.BASE, 'station-1'),
                (5, 4): ((6, 4), model.SectorType.RESOURCE, 'resource-cache-1'),
                (3, 6): ((4, 6), model.SectorType.NEBULA, None),
            }[source]
            lrs = session.game.lrs_state
            srs = session.game.srs_state
            self.assertEqual(lrs.player_position, destination)
            if sector_type in (model.SectorType.BASE, model.SectorType.RESOURCE):
                north_edge = normalize_edge(destination, (destination[0], destination[1] + 1))
                self.assertIn(north_edge, lrs.actual_map.rift_edges)
                self.assertNotIn(north_edge, lrs.known_routes)
            self.assertEqual(srs.descriptor.sector_type, sector_type)
            self.assertEqual(srs.persistent_state.sector_type, sector_type)
            self.assertEqual(srs.player_position, model.Position(0, 4))
            self.assertIn(model.Direction.W, srs.descriptor.allowed_exit_edges)
            self.assertIn(model.Direction.W, srs.actual_map.cell_at(srs.player_position).warp_flags)
            if sector_type in (model.SectorType.BASE, model.SectorType.RESOURCE):
                self.assertIn(model.Direction.N, srs.descriptor.rift_blocked_edges)
            self.assertEqual(srs.known_state.discovered_cells, srs.persistent_state.discovered_cells)
            self.assertEqual(srs.known_state.visited_cells, frozenset({srs.player_position}))
            self.assertNotIn(model.Position(4, 8), srs.known_state.discovered_cells)
            self.assertEqual(srs.known_state.discovered_cells,
                             srs_engine.observation_area(srs.actual_map, center=srs.player_position, size=5))
            if object_id is not None:
                self.assertIn(object_id, srs.objects)
                self.assertEqual(srs.actual_map.cell_at(srs.objects[object_id].position).object_id, object_id)
            rendered = render_integrated_response(session, result)
            self.assertIn('SENSOR=5x5', rendered)
            self.assertNotIn('blocked by RIFT', rendered)
            lrs = session.game.lrs_state
            before = render_lrs_border_light_map(lrs)
            lrs.actual_map = replace(lrs.actual_map, rift_edges=())
            self.assertEqual(render_lrs_border_light_map(lrs), before)

    def test_consumed_candidate_rejection_contains_identity(self):
        session = self.topology_session((3, 4))
        state = session.game.srs_state
        center = model.Position(4, 4)
        objects = [model.SrsObjectState('cache', model.SrsObjectType.RESOURCE_CACHE, center, consumed=True),
                   model.SrsObjectState('station-west', model.SrsObjectType.STATION, model.Position(3, 4))]
        cells = [[replace(cell, object_id=None) for cell in row] for row in state.actual_map.cells]
        for obj in objects:
            cells[obj.position.y][obj.position.x] = replace(cells[obj.position.y][obj.position.x],
                terrain=model.SrsTerrainType.FLOOR, object_id=obj.object_id)
        actual = replace(state.actual_map, cells=tuple(tuple(row) for row in cells))
        known = replace(state.known_state, known_cells={p: actual.cell_at(p) for p in state.known_state.known_cells})
        persistent = replace(state.persistent_state, consumed_object_ids=frozenset({'cache'}),
                             activated_object_ids=frozenset(), celestial_body_positions={})
        session.game.srs_state = replace(state, actual_map=actual, known_state=known,
            persistent_state=persistent, objects={obj.object_id: obj for obj in objects}, player_position=center)
        before = game_state_snapshot(session.game)
        result = execute_command(session, parse_integrated_command('INTERACT'))
        self.assertFalse(result.accepted)
        self.assertEqual(result.command_type, 'INTERACT')
        self.assertIn('already consumed', result.summary_lines[0])
        self.assertIn('cache', result.summary_lines[0])
        self.assertEqual(game_state_snapshot(session.game), before)

    def test_generated_interactions_display_lifecycle(self):
        for position, kind in (((6, 4), model.SrsObjectType.RESOURCE_CACHE),
                               ((4, 4), model.SrsObjectType.STATION), ((3, 4), model.SrsObjectType.SALVAGE)):
            with self.subTest(kind=kind):
                session = self.topology_session(position)
                state = session.game.srs_state
                obj = next(o for o in state.objects.values() if o.object_type == kind)
                pos = obj.position
                if kind == model.SrsObjectType.STATION:
                    pos = next(p for p in (model.Position(obj.position.x + dx, obj.position.y + dy)
                        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))) if state.actual_map.contains(p)
                        and state.actual_map.cell_at(p).terrain == model.SrsTerrainType.FLOOR
                        and state.actual_map.cell_at(p).object_id is None)
                player = replace(state.player_state, durability=30, energy=2, photon_torpedo_ammo=1, salvage=4)
                state = srs_engine.reveal_observation(state, center=obj.position, contracts=self.contracts)
                session.game.srs_state = replace(state, player_position=pos, player_state=player, fuel=8, max_fuel=10,
                    combat_state=model.SrsCombatState(player=player))
                initial_player = player
                result = execute_command(session, parse_integrated_command('INTERACT'))
                self.assertTrue(result.accepted)
                self.assertIn(obj.object_id, result.summary_lines[0])
                if kind == model.SrsObjectType.STATION:
                    self.assertIn('activated reusable', result.summary_lines[-1])
                    current = session.game.srs_state
                    expected_player = replace(initial_player, durability=100, energy=6, photon_torpedo_ammo=6)
                    self.assertEqual(current.player_state, expected_player)
                    self.assertEqual(current.combat_state.player, expected_player)
                    self.assertTrue(current.objects[obj.object_id].activated)
                    self.assertIn(obj.object_id, current.persistent_state.activated_object_ids)
                    damaged = replace(current.player_state, durability=40, energy=1, photon_torpedo_ammo=2)
                    session.game.srs_state = replace(current, fuel=3, player_state=damaged,
                        combat_state=replace(current.combat_state, player=damaged))
                    again = execute_command(session, parse_integrated_command('INTERACT'))
                    self.assertTrue(again.accepted)
                    self.assertIn('activated reusable', again.summary_lines[-1])
                    restored = session.game.srs_state
                    self.assertEqual(restored.player_state, expected_player)
                    self.assertEqual(restored.combat_state.player, expected_player)
                    self.assertTrue(restored.objects[obj.object_id].activated)
                    self.assertIn(obj.object_id, restored.persistent_state.activated_object_ids)
                else:
                    if kind == model.SrsObjectType.RESOURCE_CACHE:
                        self.assertIn('fuel +2 -> 10', result.summary_lines[-1])
                    else:
                        self.assertIn('+1 inventory, 4 -> 5, choice=STORE_ONLY', result.summary_lines[-1])
                        rendered = render_integrated_response(session, result)
                        self.assertIn('LAST    SALVAGE acquired', rendered)
                        self.assertIn('SALVAGE=5', rendered)
                        current = session.game.srs_state
                        moved = next(p for p in (model.Position(obj.position.x + dx, obj.position.y + dy)
                            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))) if current.actual_map.contains(p)
                            and current.actual_map.cell_at(p).terrain == model.SrsTerrainType.FLOOR
                            and current.actual_map.cell_at(p).object_id is None)
                        cells = render_display_map(replace(current, player_position=moved)).splitlines()[8 - obj.position.y].split()
                        self.assertEqual(cells[obj.position.x + 1], 's')
                    again = execute_command(session, parse_integrated_command('INTERACT'))
                    self.assertFalse(again.accepted)
                    self.assertIn('already consumed', again.summary_lines[0])

    def test_salvage_display_and_enemy_drop_values(self):
        for tier, value in (('TIER3', 2), ('TIER4', 3)):
            session = self.topology_session((3, 4))
            state = session.game.srs_state
            obj = next(o for o in state.objects.values() if o.object_type == model.SrsObjectType.SALVAGE)
            obj = replace(obj, metadata={'reward_source': 'ENEMY_DROP', 'dropped_by_enemy_id': 'e',
                                         'dropped_by_enemy_tier': tier, 'salvage_value': value})
            objects = dict(state.objects)
            objects[obj.object_id] = obj
            player = replace(state.player_state, energy=1, salvage=4)
            session.game.srs_state = replace(state, objects=objects, player_position=obj.position, player_state=player)
            result = execute_command(session, parse_integrated_command('INTERACT'))
            self.assertTrue(result.accepted)
            self.assertIn(f'+{value} inventory, 4 -> {4 + value}, choice=STORE_ONLY', result.summary_lines[-1])
            rendered = render_integrated_response(session, result)
            self.assertIn('LAST    SALVAGE acquired', rendered)
            self.assertIn(f'SALVAGE={4 + value}', rendered)

    def test_resource_and_station_summary_and_last(self):
        for symbol in ('R', 'B'):
            with self.subTest(symbol=symbol):
                session = create_session(42, contracts=self.contracts)
                location = next(p for p, value in session.game.lrs_state.actual_map.cells.items() if value == symbol)
                state = sector.create_srs_for_sector(session.game.lrs_state, location, contracts=self.contracts)
                obj = state.objects['resource-cache-1' if symbol == 'R' else 'station-1']
                pos = obj.position if symbol == 'R' else model.Position(obj.position.x - 1, obj.position.y)
                session.game.srs_state = replace(state, player_position=pos, fuel=3 if symbol == 'R' else 2, max_fuel=9)
                result = execute_command(session, parse_integrated_command('INTERACT'))
                self.assertTrue(result.accepted)
                expected = 'CACHE acquired' if symbol == 'R' else 'BASE station activated'
                self.assertIn(expected, result.summary_lines[-1])
                self.assertIn('LAST    ' + expected, render_integrated_response(session, result))
                if symbol == 'R':
                    again = execute_command(session, parse_integrated_command('INTERACT'))
                    self.assertFalse(again.accepted)
                    self.assertIn('already consumed', again.summary_lines[0])
                    state = sector.create_srs_for_sector(session.game.lrs_state, location, contracts=self.contracts)
                    session.game.srs_state = replace(state, player_position=pos, fuel=10, max_fuel=10)
                    full = execute_command(session, parse_integrated_command('INTERACT'))
                    self.assertFalse(full.accepted)
                    self.assertIn('no effect', full.summary_lines[0])

    def test_consumed_resource_cache_display(self):
        session = create_session(42, contracts=self.contracts)
        location = next(p for p, value in session.game.lrs_state.actual_map.cells.items() if value == 'R')
        state = sector.create_srs_for_sector(session.game.lrs_state, location, contracts=self.contracts)
        position = state.objects['resource-cache-1'].position
        state = srs_engine.reveal_observation(state, center=position, contracts=self.contracts)
        session.game.srs_state = replace(state, player_position=position, fuel=3, max_fuel=9)
        self.assertTrue(execute_command(session, parse_integrated_command('INTERACT')).accepted)
        state = session.game.srs_state
        other = next(model.Position(x, y) for y in range(9) for x in range(9)
                     if model.Position(x, y) != position
                     and state.actual_map.cell_at(model.Position(x, y)).terrain == model.SrsTerrainType.FLOOR
                     and state.actual_map.cell_at(model.Position(x, y)).object_id is None)
        rows = render_display_map(replace(state, player_position=other)).splitlines()
        cells = rows[8 - position.y].split()
        self.assertEqual(cells[0], str(position.y + 1))
        self.assertEqual(cells[position.x + 1], 'r')

    def test_readme_describes_current_entry(self):
        readme = (BASELINE.parents[3] / 'README.md').read_text(encoding='utf-8')
        self.assertIn('python -m galactic_exodus --seed 42', readme)
        self.assertIn('`galactic-exodus`', readme)

    def test_move_input_and_summary(self):
        for text, expected in (('E', model.Position(1, 0)), ('MOVE E,E,N', model.Position(2, 1)),
                               ('MOVE E E N', model.Position(2, 1))):
            with self.subTest(text=text):
                session = create_session(42, contracts=self.contracts)
                result = execute_command(session, parse_integrated_command(text))
                self.assertTrue(result.accepted)
                self.assertEqual(result.command_type, 'MOVE')
                self.assertTrue(result.summary_lines[0].startswith('MOVE  accepted'))
                self.assertEqual(session.game.srs_state.player_position, expected)
                self.assertEqual(session.game.lrs_state.player_position, (1, 1))

    def test_last_hud_for_move_and_exit(self):
        session = create_session(42, contracts=self.contracts)
        move = execute_command(session, parse_integrated_command('E'))
        self.assertIn('LAST    MOVE  accepted', render_integrated_response(session, move))
        session.game.srs_state = replace(session.game.srs_state, player_position=model.Position(8, 4))
        result = execute_command(session, parse_integrated_command('EXIT E'))
        self.assertIn('LAST    SRS   entered sector TYPE=', render_integrated_response(session, result))

    def test_decode_error_exits_cleanly(self):
        class InvalidInput:
            def readline(self):
                raise UnicodeDecodeError('utf8', b'\xff', 0, 1, 'invalid')
        out, err = io.StringIO(), io.StringIO()
        self.assertEqual(main(['--seed', '42'], stdin=InvalidInput(), stdout=out, stderr=err), 0)
        self.assertEqual(err.getvalue(), 'input decode error; session ended\n')
        self.assertTrue(out.getvalue().endswith('COMMAND> '))
