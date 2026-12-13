"""Compare the migrated game against the fixed #74 typed observations."""
from __future__ import annotations

import json
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from galactic_exodus.game import commands, engine, sector
from galactic_exodus.srs import contracts, engine as srs_engine, generate, model
from tests.support.game_state import assert_game_state, cv

BASELINE = Path(__file__).resolve().parents[2] / 'docs/evaluations/migration_baseline/integrated-observations.json'


class IntegratedBaselineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = json.loads(BASELINE.read_text(encoding='utf-8'))[:13]
        cls.contracts = contracts.load_default_contracts()

    def compare_state(self, state, recorded):
        # last_event_summary belongs to the future CLI, not the migrated game.
        assert_game_state(self, state, recorded)

    def compare_result(self, result, old, before, after):
        for field in ('accepted', 'command_type', 'changed_lrs_position', 'changed_srs_position'):
            self.assertEqual(getattr(result, field), old[field], field)
        self.assertEqual(cv(result.lrs_before), before['lrs_state']['player_position'])
        self.assertEqual(cv(result.lrs_after), after['lrs_state']['player_position'])
        self.assertEqual(cv(result.srs_before), before['srs_state']['player_position'])
        self.assertEqual(cv(result.srs_after), after['srs_state']['player_position'])

    def test_fixed_integrated_observations(self):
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
                self.compare_state(state, record['before'])
                command = commands.IntegratedCommand(record['command']['kind'], tuple(record['command']['directions']), record['command']['raw'])
                observed = []
                original = srs_engine.apply_srs_command
                def capture(*args, **kwargs):
                    result = original(*args, **kwargs)
                    observed.extend(result.events)
                    return result
                with patch.object(srs_engine, 'apply_srs_command', side_effect=capture):
                    if kind == 'failure':
                        with patch.object(generate, 'create_sector', side_effect=ValueError('generation failed')):
                            with self.assertRaisesRegex(ValueError, '^generation failed$'):
                                engine.apply_command(state, command, contracts=self.contracts)
                    else:
                        result = engine.apply_command(state, command, contracts=self.contracts)
                self.compare_state(state, record['after'])
                if kind != 'no_object':
                    self.assertEqual(cv(observed), self.records[index - 1]['events'])
                if kind != 'failure':
                    self.compare_result(result, record['result'], record['before'], record['after'])
                    expected_reason = {'reject_exit': 'WARP_REJECTED', 'no_object': 'NO_OBJECT'}.get(kind)
                    self.assertEqual(result.reason, expected_reason)
                    if kind == 'no_object':
                        self.assertEqual(len(result.events), 1)
                        self.assertEqual(result.events[0].kind, 'COMMAND_REJECTED')
                        self.assertEqual(result.events[0].payload, {'command_type': 'INTERACT', 'reason': 'NO_OBJECT', 'position': model.Position(0, 0)})
                    if kind in ('resource', 'station', 'reject_exit'):
                        self.assertEqual(cv(result.events), cv(observed))
                    if kind in ('exit', 'ship'):
                        self.assertEqual([event.kind for event in result.events], ['EXIT_ACCEPTED', 'LRS_MOVED', 'SRS_ENTERED'])
                        self.assertEqual(cv(result.events[0].payload), cv({'direction': 'E', 'source_srs_position': model.Position(8, 4)}))
                        self.assertEqual(cv(result.events[1].payload), cv({'direction': 'E', 'from_position': (1, 1), 'to_position': (2, 1)}))
                        self.assertEqual(cv(result.events[2].payload), cv({'sector_type': state.srs_state.descriptor.sector_type.value, 'position': model.Position(0, 4)}))
