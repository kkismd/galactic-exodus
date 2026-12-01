from __future__ import annotations

import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from srs.contracts import load_default_contracts
from srs.engine import (
    SrsCombatError,
    apply_srs_command,
    apply_integrated_combat_command,
    finish_integrated_combat_movement,
    visible_combat_enemy_ids,
)
from srs.log import COMBAT_REJECTED, COMBAT_TRANSITIONED, STOPPED_BEFORE_IMPASSABLE, WAIT_ACCEPTED
from srs.model import (
    Direction, Position, SrsCombatPhase, SrsCombatState, SrsCommand,
    SrsCommandResult, SrsEnemyTier, SrsTerrainType, SrsTurnEvent, SrsWeaponType, create_enemy_combat_state,
)
from srs.test_engine_movement import make_state, replace_cell_terrain


def combat_state(*enemies, phase=SrsCombatPhase.PLAYER_MOVEMENT, visible=(), player=None):
    state = make_state(fuel=5, max_fuel=9)
    combat = SrsCombatState(enemies={e.enemy_id: e for e in enemies}, phase=phase)
    if player is not None:
        combat = replace(combat, player=player)
    return replace(state, combat_state=combat, known_state=replace(
        state.known_state, discovered_cells=frozenset(visible)))


def enemy(name, position, tier=SrsEnemyTier.TIER1):
    return create_enemy_combat_state(enemy_id=name, tier=tier, position=position)


class IntegratedCombatTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contracts = load_default_contracts(Path(__file__).resolve().parents[1])

    def apply(self, state, command, **kwargs):
        return apply_integrated_combat_command(state, command, contracts=self.contracts, **kwargs)

    def assert_rejected(self, state, command, **kwargs):
        result = self.apply(state, command, **kwargs)
        self.assertEqual(result.state, state)
        self.assertEqual([event.event_type for event in result.events], [COMBAT_REJECTED])
        self.assertIn('outcome', result.events[0].payload)

    def test_visible_ids_are_sorted_by_tier_then_insertion_and_require_discovery(self):
        one = enemy('one', Position(4, 2), SrsEnemyTier.TIER2)
        two = enemy('two', Position(5, 1))
        three = enemy('three', Position(3, 1))
        hidden = enemy('hidden', Position(5, 2))
        state = combat_state(one, two, three, hidden, visible=(one.position, two.position, three.position))
        self.assertEqual(visible_combat_enemy_ids(state), ('two', 'three', 'one'))
        self.assertEqual(visible_combat_enemy_ids(replace(state, combat_state=None)), ())
        self.assertEqual(visible_combat_enemy_ids(combat_state()), ())

    def test_wait_selects_first_usable_visible_enemy_and_does_not_fire(self):
        far = enemy('far', Position(4, 5))
        close = enemy('close', Position(4, 2))
        state = combat_state(far, close, visible=(far.position, close.position))
        result = self.apply(state, SrsCommand(command_type='WAIT'))
        self.assertEqual([e.event_type for e in result.events], [WAIT_ACCEPTED, COMBAT_TRANSITIONED])
        self.assertEqual(result.state.srs_turn, state.srs_turn + 1)
        self.assertEqual(result.state.player_position, state.player_position)
        self.assertEqual(result.state.fuel, state.fuel)
        self.assertEqual(result.state.combat_state.player, state.combat_state.player)
        self.assertEqual(result.state.combat_state.enemies, state.combat_state.enemies)
        self.assertEqual(result.state.combat_state.player_attack_target_id, 'close')
        self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_ATTACK)
        self.assertTrue(all(e.srs_turn == result.state.srs_turn for e in result.events))
        self.assertEqual(result.events[-1].payload['command_type'], 'COMBAT_STEP')

    def test_resource_and_los_determine_phase_without_spending_resources(self):
        target = enemy('target', Position(4, 2))
        initial = combat_state(target, visible=(target.position,))
        for energy, ammo, expected in ((0, 0, SrsCombatPhase.ENEMY_ACTION),
                                        (1, 0, SrsCombatPhase.PLAYER_ATTACK),
                                        (0, 1, SrsCombatPhase.PLAYER_ATTACK)):
            with self.subTest(energy=energy, ammo=ammo):
                player = replace(initial.combat_state.player, energy=energy, photon_torpedo_ammo=ammo)
                state = replace(initial, combat_state=replace(initial.combat_state, player=player))
                result = self.apply(state, SrsCommand(command_type='WAIT'))
                self.assertEqual(result.state.combat_state.phase, expected)
                self.assertEqual(result.state.combat_state.player, player)
        blocked = replace_cell_terrain(initial, Position(4, 1), SrsTerrainType.ASTEROID)
        result = self.apply(blocked, SrsCommand(command_type='WAIT'))
        self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)
        self.assertIsNone(result.state.combat_state.player_attack_target_id)

    def test_nondefault_weapon_costs_and_range_control_automatic_selection(self):
        target = enemy('target', Position(4, 3))
        state = combat_state(target, visible=(target.position,))
        combat = state.combat_state
        profiles = dict(combat.weapon_profiles)
        profiles[SrsWeaponType.PHOTON_TORPEDO] = replace(
            profiles[SrsWeaponType.PHOTON_TORPEDO], range=3, ammo_cost=2)
        profiles[SrsWeaponType.PHASER] = replace(
            profiles[SrsWeaponType.PHASER], range=3, energy_cost=3)
        for energy, ammo, expected in ((2, 1, SrsCombatPhase.ENEMY_ACTION),
                                        (3, 1, SrsCombatPhase.PLAYER_ATTACK),
                                        (2, 2, SrsCombatPhase.PLAYER_ATTACK)):
            with self.subTest(energy=energy, ammo=ammo):
                player = replace(combat.player, energy=energy, photon_torpedo_ammo=ammo)
                current = replace(state, combat_state=replace(combat, player=player, weapon_profiles=profiles))
                result = self.apply(current, SrsCommand(command_type='WAIT'))
                self.assertEqual(result.state.combat_state.phase, expected)
                self.assertEqual(result.state.combat_state.player, player)

    def test_move_stops_before_enemy_at_first_or_later_step(self):
        for target_pos, expected_pos in ((Position(4, 1), Position(4, 0)),
                                         (Position(4, 2), Position(4, 1))):
            with self.subTest(target_pos=target_pos):
                target = enemy('target', target_pos)
                state = combat_state(target, visible=(target_pos,))
                result = self.apply(state, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N, Direction.N, Direction.N)))
                self.assertEqual(result.events[0].event_type, STOPPED_BEFORE_IMPASSABLE)
                self.assertEqual(result.state.player_position, expected_pos)
                self.assertEqual(result.state.srs_turn, 1)
                self.assertEqual(result.state.fuel, state.fuel)
                self.assertEqual(result.events[-1].event_type, COMBAT_TRANSITIONED)
                self.assertEqual(result.events[0].payload['blocked_position'], [target_pos.x, target_pos.y])

    def test_phase_advance_failure_rolls_back_movement_and_observation(self):
        target = enemy('target', Position(5, 2))
        state = combat_state(target, visible=(target.position,))
        failure = SrsCommandResult(state=state, events=(SrsTurnEvent(
            srs_turn=state.srs_turn + 1, event_type=COMBAT_REJECTED,
            payload={'outcome': 'REJECTED_INJECTED'}),))
        with patch('srs.engine.finish_integrated_combat_movement', return_value=failure):
            result = self.apply(state, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))
        self.assertEqual(result.state, state)
        self.assertEqual([e.event_type for e in result.events], [COMBAT_REJECTED])
        self.assertEqual(result.events[0].payload['command_type'], 'COMBAT_STEP')
        self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_INJECTED')
        self.assertEqual(result.events[0].srs_turn, state.srs_turn)

    def test_phase_advance_domain_errors_reject_move_wait_and_handoff(self):
        target = enemy('target', Position(4, 2))
        state = combat_state(target, visible=(target.position,))
        for function in ('is_attackable_position', '_player_target_is_attackable', '_next_combat_phase'):
            for operation in ('move', 'wait', 'handoff'):
                with self.subTest(function=function, operation=operation):
                    with patch('srs.engine.' + function, side_effect=SrsCombatError('injected')):
                        if operation == 'handoff':
                            result = finish_integrated_combat_movement(state, contracts=self.contracts)
                        else:
                            command = (SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,))
                                       if operation == 'move' else SrsCommand(command_type='WAIT'))
                            result = self.apply(state, command)
                    self.assertIs(result.state, state)
                    self.assertEqual(len(result.events), 1)
                    event = result.events[0]
                    self.assertEqual(event.event_type, COMBAT_REJECTED)
                    self.assertEqual(event.srs_turn, state.srs_turn)
                    self.assertEqual(event.payload['command_type'], 'COMBAT_STEP')
                    self.assertEqual(event.payload['phase'], 'PLAYER_MOVEMENT')
                    self.assertEqual(event.payload['outcome'], 'REJECTED_PHASE_ADVANCE_FAILED')

    def test_phase_advance_domain_error_on_combat_step_keeps_legacy_behavior(self):
        target = enemy('target', Position(4, 2))
        for phase in (SrsCombatPhase.PLAYER_ATTACK, SrsCombatPhase.ENEMY_ACTION):
            state = combat_state(target, phase=phase, visible=(target.position,))
            command = SrsCommand(command_type='COMBAT_STEP', **(
                {'player_attack_action': 'SKIP'} if phase is SrsCombatPhase.PLAYER_ATTACK else {}))
            for function in ('_player_target_is_attackable', '_next_combat_phase'):
                with self.subTest(phase=phase, function=function):
                    with patch('srs.engine.' + function, side_effect=SrsCombatError('injected')):
                        result = self.apply(state, command)
                        with self.assertRaises(SrsCombatError):
                            apply_srs_command(state, command, contracts=self.contracts)
                    self.assertIs(result.state, state)
                    self.assertEqual(len(result.events), 1)
                    self.assertEqual(result.events[0].event_type, COMBAT_REJECTED)
                    self.assertEqual(result.events[0].srs_turn, state.srs_turn)
                    self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_PHASE_ADVANCE_FAILED')

    def test_handoff_advances_only_once_without_movement_or_turn(self):
        target = enemy('target', Position(4, 2))
        state = combat_state(target, visible=(target.position,))
        result = finish_integrated_combat_movement(state, contracts=self.contracts)
        self.assertEqual(result.state.srs_turn, state.srs_turn)
        self.assertEqual(result.state.player_position, state.player_position)
        self.assertEqual(result.state.fuel, state.fuel)
        self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_ATTACK)
        again = finish_integrated_combat_movement(result.state, contracts=self.contracts)
        self.assertEqual(again.state, result.state)
        self.assertEqual([e.event_type for e in again.events], [COMBAT_REJECTED])

    def test_invalid_input_is_rejected_atomically(self):
        target = enemy('target', Position(4, 2))
        state = combat_state(target, visible=(target.position,))
        for command, kwargs in (
            (SrsCommand(command_type='MOVE_TO', target=Position(4, 1)), {}),
            (SrsCommand(command_type='BOGUS'), {}),
            (SrsCommand(command_type='COMBAT_STEP'), {}),
            (SrsCommand(command_type='WAIT', route=(Direction.N,)), {}),
            (SrsCommand(command_type='WAIT'), {'target_enemy_id': 'target'}),
        ):
            with self.subTest(command=command, kwargs=kwargs):
                self.assert_rejected(state, command, **kwargs)
        self.assert_rejected(replace(state, combat_state=None), SrsCommand(command_type='WAIT'))
        self.assert_rejected(combat_state(), SrsCommand(command_type='WAIT'))
        dead = replace(state.combat_state.player, durability=0)
        self.assert_rejected(replace(state, combat_state=replace(state.combat_state, player=dead)), SrsCommand(command_type='WAIT'))
        overlap = enemy('overlap', state.player_position)
        self.assert_rejected(combat_state(overlap), SrsCommand(command_type='WAIT'))

    def test_attack_requires_explicit_visible_target_and_rejection_preserves_old_target(self):
        first = enemy('first', Position(4, 1))
        second = enemy('second', Position(4, 2))
        state = combat_state(first, second, phase=SrsCombatPhase.PLAYER_ATTACK, visible=(first.position,))
        state = replace(state, combat_state=replace(state.combat_state, player_attack_target_id='first'))
        attack = SrsCommand(command_type='COMBAT_STEP', player_attack_action='ATTACK', player_attack_weapon='PHASER')
        self.assert_rejected(state, attack)
        self.assert_rejected(state, attack, target_enemy_id='second')
        self.assert_rejected(state, SrsCommand(command_type='COMBAT_STEP'))
        result = self.apply(state, attack, target_enemy_id='first')
        self.assertEqual(result.events[0].event_type, COMBAT_TRANSITIONED)
        self.assertEqual(result.state.combat_state.enemies['first'].durability, first.durability - 1)
        self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)

    def test_enemy_paths_avoid_current_occupancy_and_are_deterministic(self):
        first = enemy('first', Position(0, 7))
        second = enemy('second', Position(1, 7))
        state = combat_state(first, second, phase=SrsCombatPhase.ENEMY_ACTION,
                             visible=(first.position, second.position))
        command = SrsCommand(command_type='COMBAT_STEP')
        result = self.apply(state, command)
        repeated = self.apply(state, command)
        self.assertEqual(result, repeated)
        positions = {e.enemy_id: e.position for e in (first, second)}
        actions = result.events[0].payload['enemy_actions']
        self.assertEqual([a['enemy_id'] for a in actions], ['first', 'second'])
        for action in actions:
            occupied = {p for enemy_id, p in positions.items() if enemy_id != action['enemy_id']}
            path = [Position(*p) for p in action['planned_path']]
            self.assertFalse(set(path) & occupied)
            self.assertNotIn(state.player_position, path)
            positions[action['enemy_id']] = Position(*action['final_position'])
            self.assertEqual(len(set(positions.values())), len(positions))
            if action['moved_path']:
                self.assertFalse(action['attacked_player'])

    def test_enemy_destination_conflict_and_vacated_cell(self):
        first = enemy('first', Position(0, 3))
        second = enemy('second', Position(1, 3))
        command = SrsCommand(command_type='COMBAT_STEP')
        alone = self.apply(combat_state(second, phase=SrsCombatPhase.ENEMY_ACTION), command)
        together = self.apply(combat_state(first, second, phase=SrsCombatPhase.ENEMY_ACTION), command)
        single_action = alone.events[0].payload['enemy_actions'][0]
        first_action, second_action = together.events[0].payload['enemy_actions']
        self.assertEqual(first_action['final_position'], single_action['final_position'])
        self.assertNotEqual(second_action['final_position'], first_action['final_position'])
        self.assertNotIn(first_action['final_position'], second_action['planned_path'])

        follower = enemy('second', Position(0, 4))
        together = self.apply(combat_state(first, follower, phase=SrsCombatPhase.ENEMY_ACTION), command)
        first_action, second_action = together.events[0].payload['enemy_actions']
        self.assertNotEqual(first_action['start_position'], first_action['final_position'])
        self.assertIn(first_action['start_position'], second_action['moved_path'])

    def test_explicit_target_switch_is_reflected_in_before_payload(self):
        old = enemy('old', Position(4, 5))
        chosen = enemy('chosen', Position(4, 1))
        state = combat_state(old, chosen, phase=SrsCombatPhase.PLAYER_ATTACK,
                             visible=(old.position, chosen.position))
        state = replace(state, combat_state=replace(state.combat_state, player_attack_target_id='old'))
        result = self.apply(state, SrsCommand(command_type='COMBAT_STEP',
                            player_attack_action='ATTACK', player_attack_weapon='PHOTON_TORPEDO'),
                            target_enemy_id='chosen')
        payload = result.events[0].payload
        self.assertEqual(payload['command_type'], 'COMBAT_STEP')
        self.assertTrue(payload['target_available'])
        self.assertTrue(payload['target_attackable'])
        self.assertTrue(payload['enemy_presence'])
        self.assertEqual(payload['player_action']['target_enemy_id'], 'chosen')
        self.assertTrue(payload['player_action']['target_destroyed'])
        self.assertEqual(payload['player_torpedo_ammo_before'], 6)
        self.assertEqual(payload['player_torpedo_ammo_after'], 5)
        self.assertIsNone(result.state.combat_state.player_attack_target_id)
        self.assertEqual(state.combat_state.player_attack_target_id, 'old')

    def test_hidden_counter_is_forced_to_defend_and_unknown_id_is_rejected(self):
        target = enemy('target', Position(4, 1))
        state = combat_state(target, phase=SrsCombatPhase.ENEMY_ACTION)
        self.assert_rejected(state, SrsCommand(command_type='COMBAT_STEP', enemy_reactions={'unknown': 'COUNTERATTACK'}))
        result = self.apply(state, SrsCommand(command_type='COMBAT_STEP', enemy_reactions={'target': 'COUNTERATTACK'}))
        action = result.events[0].payload['enemy_actions'][0]
        self.assertEqual(action['reaction']['selected_reaction'], 'DEFEND')
        self.assertIn('target', result.state.combat_state.enemies)


if __name__ == '__main__':
    unittest.main()
