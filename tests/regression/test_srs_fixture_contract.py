import unittest
from copy import deepcopy
from pathlib import Path

from galactic_exodus.srs.contracts import load_default_contracts
from tools.srs.run_fixture import FIXTURES_DIR, SrsFixtureError, load_fixture, run_fixture, run_fixture_data


class SrsFixtureContractTests(unittest.TestCase):
    def test_missing_fixture_path_fails(self):
        with self.assertRaises(SrsFixtureError):
            load_fixture(FIXTURES_DIR / 'no-such-fixture.json')

    def test_unknown_expect_field_matches_baseline(self):
        payload = deepcopy(load_fixture(FIXTURES_DIR / 'nebula_observation_3x3_9x9.json'))
        payload['expect']['discovered_count'] = 999
        result = run_fixture_data(payload, contracts=load_default_contracts())
        self.assertEqual(len(result.final_state.known_state.discovered_cells), 9)

    def test_nebula_discovered_count_in_final_state_and_summary(self):
        result = run_fixture(FIXTURES_DIR / 'nebula_observation_3x3_9x9.json')
        self.assertEqual(len(result.final_state.known_state.discovered_cells), 9)
        self.assertEqual(result.summary['discovered_count'], 9)

    def test_cost_modes_fuel_delta_against_fixture(self):
        payload = deepcopy(load_fixture(FIXTURES_DIR / 'move_route_basic_9x9.json'))
        payload['initial'] = {'fuel': 5, 'max_fuel': 9}
        payload.pop('expect')
        contracts = load_default_contracts()
        results = {}
        for mode in ('TURN_ONLY', 'SHARED_FUEL'):
            payload['cost_mode'] = mode
            results[mode] = run_fixture_data(payload, contracts=contracts)
        self.assertEqual(results['TURN_ONLY'].final_state.fuel, 5)
        self.assertEqual(results['SHARED_FUEL'].final_state.fuel, 4)
        self.assertEqual(results['TURN_ONLY'].log.events[0].payload['fuel_delta'], 0)
        self.assertEqual(results['SHARED_FUEL'].log.events[0].payload['fuel_delta'], -1)
