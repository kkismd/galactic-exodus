from __future__ import annotations

import json
import tempfile
from importlib.resources import files
import unittest
from pathlib import Path

from galactic_exodus.srs.contracts import (
    SrsContractError,
    load_default_contracts,
    load_initial_values,
    load_srs_elements,
    load_srs_generation,
    load_srs_movement,
)
from galactic_exodus.srs.model import Direction, ObservationMode




class SrsContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self._temp_dir = tempfile.TemporaryDirectory()
        self.temp_dir = Path(self._temp_dir.name)
        self.addCleanup(self._temp_dir.cleanup)
        self.srs_dir = self.temp_dir / "srs"
        self.srs_dir.mkdir()
        for resource in files("galactic_exodus.data").iterdir():
            if resource.name.startswith("phase2_") and resource.name.endswith(".json"):
                (self.srs_dir / resource.name).write_bytes(resource.read_bytes())

    def write_json(self, filename: str, payload: object) -> Path:
        path = self.temp_dir / filename
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def test_load_movement_contract_accepts_repository_file(self) -> None:
        contract = load_srs_movement(self.srs_dir / "phase2_srs_movement.json")
        self.assertEqual(contract.directions, (Direction.N, Direction.E, Direction.S, Direction.W))

    def test_load_initial_values_accepts_local_movement(self) -> None:
        contract = load_initial_values(self.srs_dir / "phase2_initial_values.json")
        self.assertIs(contract.baseline_observation_mode, ObservationMode.LOCAL_MOVEMENT)

    def test_load_default_contracts_cross_checks_baseline(self) -> None:
        contracts = load_default_contracts()
        self.assertEqual(contracts.initial_values.baseline_cost_mode, contracts.movement.baseline_cost_mode)
        self.assertEqual(
            contracts.initial_values.movement_points_per_turn * 10,
            contracts.movement.movement_cost_budget_raw,
        )

    def test_explicit_root_loads_copied_resources_and_rejects_mismatch(self) -> None:
        self.assertEqual(load_default_contracts(self.temp_dir), load_default_contracts())
        path = self.srs_dir / "phase2_srs_movement.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload["baseline"]["cost_mode"] = "SHARED_FUEL"
        path.write_text(json.dumps(payload), encoding="utf-8")
        with self.assertRaises(SrsContractError):
            load_default_contracts(self.temp_dir)

    def test_rejects_legacy_local_3x3_in_movement_contract(self) -> None:
        payload = json.loads((self.srs_dir / "phase2_srs_movement.json").read_text(encoding="utf-8"))
        payload["observation"]["LOCAL_3X3"] = {"default_size": 3}
        with self.assertRaisesRegex(SrsContractError, "LOCAL_3X3 is legacy"):
            load_srs_movement(self.write_json("legacy-movement.json", payload))

    def test_rejects_legacy_local_3x3_in_initial_values(self) -> None:
        payload = json.loads((self.srs_dir / "phase2_initial_values.json").read_text(encoding="utf-8"))
        payload["baseline"]["observation_mode"] = "LOCAL_3X3"
        with self.assertRaisesRegex(SrsContractError, "LOCAL_3X3 is legacy"):
            load_initial_values(self.write_json("legacy-initial.json", payload))

    def test_load_srs_elements_keeps_raw_payload(self) -> None:
        contract = load_srs_elements(self.srs_dir / "phase2_srs_elements.json")
        self.assertEqual(contract.schema_version, 1)
        self.assertEqual(contract.raw["baseline_map_size"], [9, 9])

    def test_load_srs_generation_reads_map_sizes(self) -> None:
        contract = load_srs_generation(self.srs_dir / "phase2_srs_generation.json")
        self.assertEqual(contract.map_sizes, ((9, 9), (11, 11)))
        self.assertEqual(contract.generation_schema_version, 2)

    def test_generation_v1_and_mismatched_baseline_are_rejected(self) -> None:
        generation = json.loads((self.srs_dir / "phase2_srs_generation.json").read_text(encoding="utf-8"))
        generation["generation_schema_version"] = 1
        with self.assertRaisesRegex(SrsContractError, "generation_schema_version"):
            load_srs_generation(self.write_json("old-generation.json", generation))
        initial = json.loads((self.srs_dir / "phase2_initial_values.json").read_text(encoding="utf-8"))
        initial["baseline"]["generation_schema_version"] = 1
        with self.assertRaisesRegex(SrsContractError, "baseline.generation_schema_version"):
            load_initial_values(self.write_json("old-baseline.json", initial))

    def test_missing_contract_file_raises_contract_error(self) -> None:
        with self.assertRaisesRegex(SrsContractError, "missing contract file"):
            load_srs_generation(self.temp_dir / "missing.json")

    def test_invalid_json_raises_contract_error(self) -> None:
        path = self.temp_dir / "invalid.json"
        path.write_text("{not-json}", encoding="utf-8")
        with self.assertRaisesRegex(SrsContractError, "invalid JSON"):
            load_srs_elements(path)


    def test_generation_rejects_invalid_map_sizes(self) -> None:
        original = json.loads((self.srs_dir / "phase2_srs_generation.json").read_text(encoding="utf-8"))
        for invalid in ([], [[9, 9]], [[9, 9], [10, 10]], "9x9", None):
            with self.subTest(map_sizes=invalid):
                payload = dict(original, map_sizes=invalid)
                with self.assertRaisesRegex(SrsContractError, "map_sizes"):
                    load_srs_generation(self.write_json("generation.json", payload))

    def test_movement_rejects_schema_and_baseline_mismatches(self) -> None:
        original = json.loads((self.srs_dir / "phase2_srs_movement.json").read_text(encoding="utf-8"))
        import copy
        for section, key, invalid in (
            (None, "movement_schema_version", 2),
            (None, "directions", ["N", "E", "S", "W", "NE"]),
            ("baseline", "cost_mode", "SHARED_FUEL"),
            ("baseline", "movement_rule", "OTHER"),
            ("cost_units", "movement_cost_budget_raw", 41),
        ):
            with self.subTest(section=section, key=key):
                payload = copy.deepcopy(original)
                (payload if section is None else payload[section])[key] = invalid
                with self.assertRaises(SrsContractError):
                    load_srs_movement(self.write_json("movement.json", payload))


if __name__ == "__main__":
    unittest.main()
