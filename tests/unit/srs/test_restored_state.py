import unittest
from dataclasses import replace

from galactic_exodus.srs.contracts import load_default_contracts
from galactic_exodus.srs.engine import restore_srs_state, snapshot_srs_state
from galactic_exodus.srs.generate import create_sector
from galactic_exodus.srs.model import Position, SectorType, SrsObjectType
from tests.support.srs_state import make_state, reveal_positions


class RestoredStateTests(unittest.TestCase):
    def test_known_and_persistent_state_round_trip(self):
        for sector_type, object_type, field, attribute in (
            (SectorType.RESOURCE, SrsObjectType.RESOURCE_CACHE, 'consumed_object_ids', 'consumed'),
            (SectorType.BASE, SrsObjectType.STATION, 'activated_object_ids', 'activated'),
        ):
            with self.subTest(sector_type=sector_type):
                descriptor = make_state(sector_type=sector_type).descriptor
                original = create_sector(descriptor, contracts=load_default_contracts())
                object_id = next(key for key, obj in original.objects.items() if obj.object_type is object_type)
                original = reveal_positions(original, [Position(4, 0), Position(4, 1)])
                original = replace(original, fuel=5, max_fuel=9, srs_turn=3,
                    known_state=replace(original.known_state, visited_cells=frozenset({Position(4, 1)})),
                    persistent_state=replace(original.persistent_state, **{field: frozenset({object_id})}))
                persistent = snapshot_srs_state(original)
                restored = restore_srs_state(descriptor=descriptor, actual_map=original.actual_map,
                    persistent=persistent, player_position=original.player_position, objects=original.objects)
                self.assertEqual(restored.known_state.discovered_cells, original.known_state.discovered_cells)
                self.assertEqual(restored.known_state.visited_cells, frozenset())
                self.assertTrue(getattr(restored.objects[object_id], attribute))
                self.assertEqual((restored.fuel, restored.max_fuel, restored.srs_turn), (0, 0, 0))
