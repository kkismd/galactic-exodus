import unittest
from galactic_exodus.srs.contracts import load_default_contracts
from galactic_exodus.srs.engine import apply_srs_command
from galactic_exodus.srs.model import Direction, SrsCommand
from tests.support.srs_state import make_state


class SrsRejectionSequenceTests(unittest.TestCase):
    def test_rejection_then_warp_preserves_event_order(self):
        state = make_state()
        contracts = load_default_contracts()
        rejected = apply_srs_command(state, SrsCommand(command_type='WARP_EXIT', exit_direction=Direction.N), contracts=contracts)
        accepted = apply_srs_command(rejected.state, SrsCommand(command_type='WARP_EXIT', exit_direction=Direction.S), contracts=contracts)
        self.assertEqual(rejected.state, state)
        self.assertEqual(accepted.state.srs_turn, 1)
        self.assertEqual([event.event_type for event in (*rejected.events, *accepted.events)], ['WARP_EXIT_REJECTED', 'WARP_EXIT_ACCEPTED'])
        self.assertEqual(rejected.events[0].payload['outcome'], 'REJECTED_NO_WARP_FLAG')
        self.assertEqual(accepted.events[0].payload['outcome'], 'ACCEPTED')
        self.assertEqual([rejected.events[0].srs_turn, accepted.events[0].srs_turn], [0, 1])
