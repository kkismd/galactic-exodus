import unittest
from dataclasses import replace

from galactic_exodus.game import engine, sector
from galactic_exodus.game.commands import IntegratedCommand
from galactic_exodus.lrs import topology
from galactic_exodus.srs import engine as srs_engine
from galactic_exodus.srs.contracts import load_default_contracts
from galactic_exodus.srs.model import Direction, Position, SectorType, SrsObjectType


class MixedSectorTests(unittest.TestCase):
    def setUp(self):
        self.contracts = load_default_contracts()
        self.state = engine.create_game(42, contracts=self.contracts)

    def test_mixed_profile_entry_observation_and_objects(self):
        lrs = self.state.lrs_state
        destination = (4, 4)
        for symbol, profile, object_id, object_type in (
            ("B", SectorType.BASE, "station-1", SrsObjectType.STATION),
            ("R", SectorType.RESOURCE, "resource-cache-1", SrsObjectType.RESOURCE_CACHE),
            ("N", SectorType.NEBULA, None, None),
        ):
            with self.subTest(symbol=symbol):
                cells = dict(lrs.actual_map.cells)
                cells[destination] = symbol
                edge = topology.normalize_edge(destination, (4, 5))
                lrs.actual_map = replace(lrs.actual_map, cells=cells, rift_edges=(edge,))
                self.assertNotIn(edge, lrs.known_routes)
                srs = sector.create_srs_for_sector(lrs, destination, "W", contracts=self.contracts)
                self.assertEqual(srs.descriptor.sector_type, profile)
                self.assertEqual(srs.player_position, Position(0, 4))
                self.assertIn(Direction.W, srs.descriptor.allowed_exit_edges)
                self.assertIn(Direction.W, srs.actual_map.cell_at(srs.player_position).warp_flags)
                self.assertIn(Direction.N, srs.descriptor.rift_blocked_edges)
                self.assertNotIn(Position(4, 8), srs.known_state.discovered_cells)
                self.assertEqual(srs.known_state.discovered_cells,
                                 srs_engine.observation_area(srs.actual_map, center=srs.player_position, size=5))
                self.assertEqual(srs.known_state.discovered_cells, srs.persistent_state.discovered_cells)
                self.assertEqual(srs.known_state.visited_cells, frozenset({srs.player_position}))
                if object_id:
                    obj = srs.objects[object_id]
                    self.assertEqual(obj.object_type, object_type)
                    self.assertEqual(srs.actual_map.cell_at(obj.position).object_id, object_id)

    def test_enemy_drop_salvage_value_is_used_by_integrated_interact(self):
        original = next(obj for obj in self.state.srs_state.objects.values()
                        if obj.object_type == SrsObjectType.SALVAGE)
        for tier, value in (("TIER3", 2), ("TIER4", 3)):
            with self.subTest(tier=tier):
                srs = self.state.srs_state
                drop = replace(original, metadata={"reward_source": "ENEMY_DROP", "dropped_by_enemy_id": "e",
                                                  "dropped_by_enemy_tier": tier, "salvage_value": value})
                objects = dict(srs.objects)
                objects[drop.object_id] = drop
                self.state.srs_state = replace(srs, objects=objects, player_position=drop.position,
                    player_state=replace(srs.player_state, energy=1, salvage=4))
                result = engine.apply_command(self.state, IntegratedCommand("INTERACT"), contracts=self.contracts)
                self.assertTrue(result.accepted)
                self.assertEqual(self.state.srs_state.player_state.salvage, 4 + value)
                self.assertEqual(self.state.srs_state.player_state.energy, 1)
                self.state = engine.create_game(42, contracts=self.contracts)
