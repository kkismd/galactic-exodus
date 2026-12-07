from galactic_exodus.cli.hud import CompactHudContext, render_compact_hud
from galactic_exodus.cli.lrs_render import render_lrs_border_light_map
from galactic_exodus.cli.srs_render import render_display_map


def render_integrated_response(session, result) -> str:
    state = session.game
    return "\n".join([
        "RESULT", *result.summary_lines, "", "LRS", render_lrs_border_light_map(state.lrs_state),
        "", "SRS", render_display_map(state.srs_state), "", "HUD",
        render_compact_hud(CompactHudContext(lrs_state=state.lrs_state, srs_state=state.srs_state,
                                          last_event_summary=session.last_event_summary, cost_mode="TURN_ONLY",
                                          contracts=session.contracts)),
    ]) + "\n"
