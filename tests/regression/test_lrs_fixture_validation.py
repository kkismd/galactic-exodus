from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tools.lrs_reference_contract import ReferenceFixtureError, validate_reference_fixtures

FIXTURE_PATH = Path(__file__).resolve().parents[1] / 'fixtures/lrs/phase1_reference.json'


class LrsFixtureValidationTests(unittest.TestCase):
    def assert_invalid(self, payload: dict, message: str) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'fixtures.json'
            path.write_text(json.dumps(payload), encoding='utf-8')
            with self.assertRaisesRegex(ReferenceFixtureError, message):
                validate_reference_fixtures(path)

    def test_duplicate_fixture_name_is_rejected(self) -> None:
        payload = json.loads(FIXTURE_PATH.read_text(encoding='utf-8'))
        payload['fixtures'][1]['name'] = payload['fixtures'][0]['name']
        self.assert_invalid(payload, 'duplicate fixture name')

    def test_unsorted_rift_edge_is_rejected(self) -> None:
        payload = json.loads(FIXTURE_PATH.read_text(encoding='utf-8'))
        payload['fixtures'][0]['initial_actual_map']['rift_edges'] = [
            {'from': {'x': 2, 'y': 1}, 'to': {'x': 1, 'y': 1}}
        ]
        self.assert_invalid(payload, 'lexicographically sorted')
