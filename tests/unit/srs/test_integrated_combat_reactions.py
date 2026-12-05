from __future__ import annotations

import unittest
from dataclasses import replace
from pathlib import Path

from galactic_exodus.srs.contracts import load_default_contracts
from galactic_exodus.srs.engine import apply_integrated_combat_command, has_clear_line_of_sight
from galactic_exodus.srs.log import COMBAT_TRANSITIONED
from galactic_exodus.srs.model import Direction, Position, SrsCombatPhase, SrsCommand, SrsTerrainType
from tests.support.srs_state import replace_cell_terrain
from tests.support.srs_combat import combat_state, enemy


class IntegratedCombatReactionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contracts = load_default_contracts(Path(__file__).resolve().parents[3])

    def apply(self, state, command):
        return apply_integrated_combat_command(state, command, contracts=self.contracts)

    def test_counter_kill_releases_cell_for_follower_and_clears_target(self):
        first = replace(enemy('first', Position(4, 2)), durability=1, drop_salvage=True)
        follower = enemy('follower', Position(4, 5))
        state = combat_state(first, follower, phase=SrsCombatPhase.ENEMY_ACTION,
                             visible=(first.position, follower.position))
        state = replace(state, combat_state=replace(state.combat_state, player_attack_target_id='first'))
        command = SrsCommand(command_type='COMBAT_STEP', enemy_reactions={'first': 'COUNTERATTACK'})
        result = self.apply(state, command)
        self.assertEqual(result.events[0].event_type, COMBAT_TRANSITIONED)
        first_action, second_action = result.events[0].payload['enemy_actions']
        self.assertEqual([first_action['enemy_id'], second_action['enemy_id']], ['first', 'follower'])
        self.assertTrue(first_action['reaction']['enemy_destroyed'])
        self.assertTrue(first_action['reaction']['salvage_drop']['spawned'])
        self.assertEqual(result.state.actual_map.cell_at(first.position).object_id,
                         'enemy-drop-salvage-first')
        self.assertNotIn('first', result.state.combat_state.enemies)
        self.assertIsNone(result.state.combat_state.player_attack_target_id)
        self.assertIn([4, 2], second_action['moved_path'])
        self.assertEqual(second_action['final_position'], [4, 2])
        self.assertFalse(second_action['attacked_player'])
        self.assertIsNone(second_action['reaction'])
        blocked = self.apply(state, SrsCommand(command_type='COMBAT_STEP'))
        blocked_follower = blocked.events[0].payload['enemy_actions'][1]
        self.assertNotIn([4, 2], blocked_follower['planned_path'])
        self.assertEqual(result.state.srs_turn, state.srs_turn)
        self.assertEqual(result.state.combat_state.combat_turn, 1)
        self.assertEqual(result.state.player_state, result.state.combat_state.player)

    def test_enemy_without_path_stays_and_does_not_attack(self):
        isolated = enemy('isolated', Position(0, 8))
        state = combat_state(isolated, phase=SrsCombatPhase.ENEMY_ACTION)
        for pos in (Position(0, 7), Position(1, 8)):
            state = replace_cell_terrain(state, pos, SrsTerrainType.ASTEROID)
        action = self.apply(state, SrsCommand(command_type='COMBAT_STEP')).events[0].payload['enemy_actions'][0]
        self.assertIsNone(action['target_attackable_position'])
        self.assertEqual(action['planned_path'], [])
        self.assertEqual(action['moved_path'], [])
        self.assertEqual(action['final_position'], [0, 8])
        self.assertEqual(action['movement_cost'], 0)
        self.assertFalse(action['attacked_player'])

    def test_ships_do_not_block_line_of_sight(self):
        front = enemy('front', Position(4, 1))
        behind = enemy('behind', Position(4, 2))
        state = combat_state(front, behind, phase=SrsCombatPhase.ENEMY_ACTION,
                             visible=(front.position, behind.position))
        self.assertTrue(has_clear_line_of_sight(state, attacker=behind.position, target=state.player_position))
        result = self.apply(state, SrsCommand(command_type='COMBAT_STEP'))
        actions = result.events[0].payload['enemy_actions']
        self.assertTrue(actions[1]['can_attack_before_move'])
        self.assertTrue(actions[1]['attacked_player'])
        self.assertEqual(actions[1]['reaction']['resolved_reaction'], 'DEFEND')

    def test_visible_counter_and_hidden_defend_with_energy_and_fallback(self):
        visible = enemy('visible', Position(4, 1))
        hidden = enemy('hidden', Position(5, 1))
        for energy, expected, damage, after_energy, visible_durability in (
            (1, 'COUNTERATTACK', 9, 1, 2),
            (0, 'DEFEND', 6, 1, 3),
        ):
            with self.subTest(energy=energy):
                state = combat_state(visible, hidden, phase=SrsCombatPhase.ENEMY_ACTION,
                                     visible=(visible.position,))
                player = replace(state.combat_state.player, energy=energy)
                state = replace(state, combat_state=replace(state.combat_state, player=player), srs_turn=7)
                command = SrsCommand(command_type='COMBAT_STEP', enemy_reactions={
                    'visible': 'COUNTERATTACK', 'hidden': 'COUNTERATTACK'})
                result = self.apply(state, command)
                self.assertEqual(len(result.events), 1)
                event = result.events[0]
                self.assertEqual((event.event_type, event.srs_turn), (COMBAT_TRANSITIONED, 7))
                first, second = event.payload['enemy_actions']
                self.assertEqual([first['enemy_id'], second['enemy_id']], ['visible', 'hidden'])
                self.assertEqual(first['reaction']['selected_reaction'], 'COUNTERATTACK')
                self.assertEqual(first['reaction']['resolved_reaction'], expected)
                self.assertEqual(first['reaction']['fallback_to_defend'], energy == 0)
                self.assertEqual(second['reaction']['selected_reaction'], 'DEFEND')
                self.assertEqual(second['reaction']['resolved_reaction'], 'DEFEND')
                self.assertEqual(second['reaction']['damage_to_player'], 3)
                self.assertEqual(result.state.combat_state.player.durability, player.durability - damage)
                self.assertEqual(result.state.combat_state.player.energy, after_energy)
                self.assertEqual(result.state.combat_state.enemies['visible'].durability, visible_durability)
                self.assertEqual(result.state.combat_state.enemies['hidden'].durability, hidden.durability)
                self.assertEqual(result.state.combat_state.combat_turn, 1)
                self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_MOVEMENT)
                self.assertEqual(result.state.srs_turn, 7)
                self.assertEqual(result.state.player_state, result.state.combat_state.player)
                self.assertEqual(event.payload['player_energy_before'], energy)
                self.assertEqual(event.payload['player_energy_after'], after_energy)

    def test_hidden_enemy_in_range_is_not_selected_after_move(self):
        hidden = enemy('hidden', Position(4, 4))
        visible = enemy('visible', Position(3, 2))
        state = combat_state(hidden, visible)
        result = self.apply(state, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))
        self.assertNotIn(hidden.position, result.state.known_state.discovered_cells)
        self.assertIn(visible.position, result.state.known_state.discovered_cells)
        self.assertEqual(result.state.combat_state.player_attack_target_id, 'visible')
        self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_ATTACK)
        self.assertEqual(result.state.combat_state.enemies, state.combat_state.enemies)


if __name__ == '__main__':
    unittest.main()
