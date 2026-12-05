from dataclasses import replace
from tests.support.srs_state import make_state
from galactic_exodus.srs.model import SrsCombatState, SrsCombatPhase, SrsEnemyTier, create_enemy_combat_state

def combat_state(*enemies, phase=SrsCombatPhase.PLAYER_MOVEMENT, visible=(), player=None):
    state = make_state(fuel=5, max_fuel=9)
    combat = SrsCombatState(enemies={e.enemy_id: e for e in enemies}, phase=phase)
    if player is not None:
        combat = replace(combat, player=player)
    return replace(state, combat_state=combat, known_state=replace(
        state.known_state, discovered_cells=frozenset(visible)))


def enemy(name, position, tier=SrsEnemyTier.TIER1):
    return create_enemy_combat_state(enemy_id=name, tier=tier, position=position)
