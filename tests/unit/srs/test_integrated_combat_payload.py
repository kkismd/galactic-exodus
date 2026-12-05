from __future__ import annotations

import unittest
from dataclasses import replace
from pathlib import Path

from galactic_exodus.srs.contracts import load_default_contracts
from galactic_exodus.srs.engine import apply_integrated_combat_command
from galactic_exodus.srs.log import COMBAT_REJECTED, COMBAT_TRANSITIONED, MOVE_ACCEPTED, MOVE_REJECTED, OBSERVATION_UPDATED
from galactic_exodus.srs.model import Direction, Position, SrsCombatPhase, SrsCommand, SrsTerrainType
from tests.support.srs_state import replace_cell_terrain
from tests.support.srs_combat import combat_state, enemy


class IntegratedPayloadTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contracts = load_default_contracts(Path(__file__).resolve().parents[3])

    def apply(self, state, command, *, contracts=None, **kwargs):
        return apply_integrated_combat_command(state, command, contracts=contracts or self.contracts, **kwargs)

    def assert_rejection(self, state, command, outcome, *, event_type=COMBAT_REJECTED, contracts=None, **kwargs):
        result = self.apply(state, command, contracts=contracts, **kwargs)
        self.assertEqual(result.state, state)
        self.assertEqual(len(result.events), 1)
        event = result.events[0]
        self.assertEqual(event.event_type, event_type)
        self.assertEqual(event.srs_turn, state.srs_turn)
        self.assertEqual(event.payload['command_type'], command.command_type)
        self.assertEqual(event.payload['outcome'], outcome)
        if event_type == COMBAT_REJECTED:
            self.assertEqual(event.payload['phase'], state.combat_state.phase.value)
        return event

    def test_phase_and_payload_allowlists(self):
        target = enemy('target', Position(4, 2))
        movement = combat_state(target, visible=(target.position,))
        attack = replace(movement, combat_state=replace(movement.combat_state, phase=SrsCombatPhase.PLAYER_ATTACK))
        action = replace(movement, combat_state=replace(movement.combat_state, phase=SrsCombatPhase.ENEMY_ACTION))
        cases = (
            (movement, SrsCommand(command_type='COMBAT_STEP', player_attack_action='ATTACK', player_attack_weapon='PHASER'), 'REJECTED_PHASE_MISMATCH', {'target_enemy_id': 'target'}),
            (attack, SrsCommand(command_type='WAIT'), 'REJECTED_PHASE_MISMATCH', {}),
            (action, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)), 'REJECTED_PHASE_MISMATCH', {}),
            (attack, SrsCommand(command_type='COMBAT_STEP'), 'REJECTED_INVALID_PAYLOAD', {}),
            (attack, SrsCommand(command_type='COMBAT_STEP', player_attack_action='SKIP', enemy_reactions={'target': 'DEFEND'}), 'REJECTED_INVALID_PAYLOAD', {}),
            (attack, SrsCommand(command_type='COMBAT_STEP', player_attack_action='ATTACK', player_attack_weapon='PHASER', enemy_reactions={'target': 'DEFEND'}), 'REJECTED_INVALID_PAYLOAD', {'target_enemy_id': 'target'}),
            (action, SrsCommand(command_type='COMBAT_STEP', player_attack_action='SKIP'), 'REJECTED_INVALID_PAYLOAD', {}),
            (action, SrsCommand(command_type='COMBAT_STEP', salvage_choice='STORE_ONLY'), 'REJECTED_INVALID_PAYLOAD', {}),
            (action, SrsCommand(command_type='COMBAT_STEP', target=Position(0, 0)), 'REJECTED_INVALID_PAYLOAD', {}),
            (action, SrsCommand(command_type='COMBAT_STEP', route=(Direction.N,)), 'REJECTED_INVALID_PAYLOAD', {}),
            (action, SrsCommand(command_type='COMBAT_STEP', enemy_reactions={'destroyed': 'COUNTERATTACK'}), 'REJECTED_INVALID_PAYLOAD', {}),
            (attack, SrsCommand(command_type='COMBAT_STEP', player_attack_action='ATTACK', player_attack_weapon='PHASER'), 'REJECTED_INVALID_PAYLOAD', {'target_enemy_id': 'destroyed'}),
            (attack, SrsCommand(command_type='COMBAT_STEP', player_attack_action='SKIP'), 'REJECTED_INVALID_PAYLOAD', {'target_enemy_id': 'target'}),
        )
        for state, command, outcome, kwargs in cases:
            with self.subTest(phase=state.combat_state.phase, command=command, kwargs=kwargs):
                self.assert_rejection(state, command, outcome, **kwargs)
        overlap = enemy('overlap', target.position)
        self.assert_rejection(combat_state(target, overlap), SrsCommand(command_type='WAIT'), 'REJECTED_DUPLICATE_OCCUPANCY')

    def test_explicit_skip_succeeds_without_resource_changes(self):
        target = enemy('target', Position(4, 2))
        state = combat_state(target, phase=SrsCombatPhase.PLAYER_ATTACK, visible=(target.position,))
        result = self.apply(state, SrsCommand(command_type='COMBAT_STEP', player_attack_action='SKIP'))
        self.assertEqual([e.event_type for e in result.events], [COMBAT_TRANSITIONED])
        self.assertEqual(result.events[0].payload['player_action']['selected_action'], 'SKIP')
        self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)
        self.assertEqual(result.state.combat_state.player, state.combat_state.player)
        self.assertEqual(result.state.srs_turn, state.srs_turn)

    def test_attack_resolver_rejections_restore_old_target_and_resources(self):
        old = enemy('old', Position(3, 0))
        chosen = enemy('chosen', Position(4, 3))
        initial = combat_state(old, chosen, phase=SrsCombatPhase.PLAYER_ATTACK, visible=(old.position, chosen.position))
        initial = replace(initial, combat_state=replace(initial.combat_state, player_attack_target_id='old'))
        cases = [
            (initial, 'PHASER', 'REJECTED_TARGET_NOT_ATTACKABLE'),
            (replace_cell_terrain(initial, Position(4, 1), SrsTerrainType.ASTEROID), 'PHOTON_TORPEDO', 'REJECTED_TARGET_NOT_ATTACKABLE'),
        ]
        near = enemy('chosen', Position(4, 2))
        base = combat_state(old, near, phase=SrsCombatPhase.PLAYER_ATTACK, visible=(old.position, near.position))
        base = replace(base, combat_state=replace(base.combat_state, player_attack_target_id='old'))
        for weapon, attr, outcome in [('PHASER', 'energy', 'REJECTED_INSUFFICIENT_PHASER_ENERGY'), ('PHOTON_TORPEDO', 'photon_torpedo_ammo', 'REJECTED_INSUFFICIENT_TORPEDO_AMMO')]:
            player = replace(base.combat_state.player, **{attr: 0})
            cases.append((replace(base, combat_state=replace(base.combat_state, player=player)), weapon, outcome))
        for state, weapon, outcome in cases:
            with self.subTest(weapon=weapon, outcome=outcome):
                command = SrsCommand(command_type='COMBAT_STEP', player_attack_action='ATTACK', player_attack_weapon=weapon)
                self.assert_rejection(state, command, outcome, target_enemy_id='chosen')
                self.assertEqual(state.combat_state.player_attack_target_id, 'old')

    def test_move_resolver_rejection_keeps_turn_only_payload(self):
        target = enemy('target', Position(6, 6))
        state = combat_state(target)
        command = SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,))
        variants = (
            (replace(self.contracts.movement, movement_cost_budget_raw=0), 'REJECTED_ZERO_STEP'),
            (replace(self.contracts.movement, directions=(Direction.E,)), 'REJECTED_UNKNOWN_COMMAND'),
        )
        for movement, outcome in variants:
            with self.subTest(outcome=outcome):
                event = self.assert_rejection(state, command, outcome, event_type=MOVE_REJECTED,
                                              contracts=replace(self.contracts, movement=movement))
                self.assertEqual(event.payload['cost_mode'], 'TURN_ONLY')
                self.assertEqual(event.payload['fuel_delta'], 0)
                self.assertEqual(event.payload['fuel_before'], state.fuel)
                self.assertEqual(event.payload['fuel_after'], state.fuel)
                self.assertEqual(event.payload['entered_cells'], [])
                self.assertEqual(event.payload['movement_raw_cost'], 0)

    def test_move_observes_and_selects_new_enemy_with_budget_prefix(self):
        target = enemy('target', Position(5, 3))
        state = combat_state(target)
        state = replace_cell_terrain(state, Position(4, 1), SrsTerrainType.DEBRIS)
        command = SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,) * 4)
        result = self.apply(state, command)
        self.assertEqual([e.event_type for e in result.events], [MOVE_ACCEPTED, OBSERVATION_UPDATED, OBSERVATION_UPDATED, OBSERVATION_UPDATED, COMBAT_TRANSITIONED])
        self.assertTrue(all(e.srs_turn == state.srs_turn + 1 for e in result.events))
        movement, transition = result.events[0].payload, result.events[-1].payload
        self.assertEqual(movement['outcome'], 'BUDGET_EXHAUSTED')
        self.assertEqual(movement['movement_raw_cost'], 40)
        self.assertEqual(movement['entered_cells'], [[4, 1], [4, 2], [4, 3]])
        self.assertEqual(movement['cost_mode'], 'TURN_ONLY')
        self.assertEqual(result.state.player_position, Position(4, 3))
        self.assertNotIn(target.position, state.known_state.discovered_cells)
        self.assertIn(target.position, result.state.known_state.discovered_cells)
        self.assertEqual(result.state.known_state.known_cells[target.position], result.state.actual_map.cell_at(target.position))
        self.assertEqual(result.state.persistent_state.discovered_cells, result.state.known_state.discovered_cells)
        self.assertEqual(result.state.known_state.visited_cells, frozenset({Position(4, 1), Position(4, 2), Position(4, 3)}))
        self.assertEqual(result.state.combat_state.player_attack_target_id, 'target')
        self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_ATTACK)
        self.assertEqual(result.state.combat_state.player, state.combat_state.player)
        self.assertEqual(result.state.fuel, state.fuel)
        self.assertTrue(transition['target_available'])
        self.assertTrue(transition['target_attackable'])
        self.assertEqual(transition['phase_to'], 'PLAYER_ATTACK')
        self.assertEqual(transition['player_energy_before'], transition['player_energy_after'])
        self.assertEqual(transition['player_torpedo_ammo_before'], transition['player_torpedo_ammo_after'])

    def test_resource_exhaustion_clears_target_in_transition_before_values(self):
        target = enemy('target', Position(4, 2))
        state = combat_state(target, visible=(target.position,))
        player = replace(state.combat_state.player, energy=0, photon_torpedo_ammo=0)
        state = replace(state, combat_state=replace(state.combat_state, player=player, player_attack_target_id='target'))
        result = self.apply(state, SrsCommand(command_type='WAIT'))
        payload = result.events[-1].payload
        self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)
        self.assertIsNone(result.state.combat_state.player_attack_target_id)
        self.assertTrue(payload['enemy_presence'])
        self.assertFalse(payload['target_available'])
        self.assertFalse(payload['target_attackable'])
        self.assertEqual(payload['phase_to'], 'ENEMY_ACTION')
        self.assertEqual(payload['player_energy_before'], 0)
        self.assertEqual(payload['player_energy_after'], 0)
        self.assertEqual(payload['player_torpedo_ammo_before'], 0)
        self.assertEqual(payload['player_torpedo_ammo_after'], 0)


if __name__ == '__main__':
    unittest.main()
