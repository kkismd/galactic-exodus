from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from typing import Sequence, TextIO

try:
    import readline  # noqa: F401
except ImportError:  # pragma: no cover
    pass

from galactic_exodus.cli.parser import CommandInputInterrupted, _read_command_line, parse_integrated_command
from galactic_exodus.cli.render import render_integrated_response
from galactic_exodus.cli.srs_event_format import format_srs_event_summary_lines
from galactic_exodus.game import engine
from galactic_exodus.game.commands import IntegratedCommand
from galactic_exodus.game.model import IntegratedGameState
from galactic_exodus.srs.contracts import SrsContracts, load_default_contracts


@dataclass(slots=True)
class CliSession:
    game: IntegratedGameState
    contracts: SrsContracts
    last_event_summary: str | None


@dataclass(frozen=True, slots=True)
class CliResult:
    accepted: bool
    command_type: str
    summary_lines: tuple[str, ...]
    changed_lrs_position: bool = False
    changed_srs_position: bool = False
    should_quit: bool = False


def create_session(seed: int, *, contracts: SrsContracts) -> CliSession:
    game = engine.create_game(seed, contracts=contracts)
    return CliSession(game, contracts, f"GAME  started seed={game.lrs_state.effective_seed}")


def _srs_position(position) -> str:
    return f"({position.x + 1},{position.y + 1})"


def _lrs_position(position) -> str:
    return f"({position[0]},{position[1]})"


def execute_command(session: CliSession, command: IntegratedCommand) -> CliResult:
    simple = {
        "HELP": "HELP  commands: N/E/S/W, MOVE <route>, INTERACT, EXIT <dir>, LOOK, STATUS, Q",
        "LOOK": "LOOK  current tactical response",
        "STATUS": "STATUS current ship status",
        "QUIT": "QUIT  session ended",
    }
    if command.kind in simple:
        return CliResult(True, command.kind, (simple[command.kind],), should_quit=command.kind == "QUIT")
    if command.kind not in {"MOVE", "INTERACT", "EXIT"}:
        return CliResult(False, "UNKNOWN", ("COMMAND rejected: unknown command",))
    result = engine.apply_command(session.game, command, contracts=session.contracts)
    direction = command.directions[0] if command.directions else ""
    reason = result.reason
    if reason == "INVALID_DIRECTION":
        lines = (f"{command.kind}  rejected: invalid direction",)
    elif reason == "ENEMY_PRESENCE":
        lines = ("INTERACT rejected: enemy presence",)
    elif reason == "NO_OBJECT":
        lines = (f"INTERACT rejected: no object at SRS={_srs_position(result.srs_before)}",)
    elif reason == "WARP_REJECTED":
        lines = (f"EXIT  rejected: no {direction} warp point at SRS={_srs_position(result.srs_before)}",)
    elif reason == "LRS_OUT_OF_BOUNDS":
        lines = (f"EXIT  rejected: {direction} would leave LRS map",)
    elif reason == "LRS_RIFT_BLOCKED":
        lines = (f"EXIT  rejected: {direction} edge is blocked by RIFT",)
    elif command.kind == "EXIT" and result.accepted:
        exit_event, move_event, enter_event = result.events
        exit_payload, move_payload, enter_payload = exit_event.payload, move_event.payload, enter_event.payload
        lines = (
            f"EXIT  {exit_payload['direction']} accepted from SRS={_srs_position(exit_payload['source_srs_position'])}",
            f"LRS   moved {move_payload['direction']}: LRS={_lrs_position(move_payload['from_position'])} -> LRS={_lrs_position(move_payload['to_position'])}",
            f"SRS   entered sector TYPE={enter_payload['sector_type']} at SRS={_srs_position(enter_payload['position'])}",
        )
    else:
        lines = tuple(line for event in result.events for line in format_srs_event_summary_lines(event))
    if lines:
        session.last_event_summary = lines[0] if command.kind == "MOVE" else lines[-1]
    return CliResult(result.accepted, result.command_type, lines, result.changed_lrs_position, result.changed_srs_position)


class CliArgumentParser(argparse.ArgumentParser):
    def __init__(self, *, stderr: TextIO, **kwargs: object) -> None:
        super().__init__(**kwargs)
        self.stderr = stderr

    def _print_message(self, message: str | None, file: TextIO | None = None) -> None:
        super()._print_message(message, self.stderr)


def build_parser(stderr: TextIO) -> argparse.ArgumentParser:
    parser = CliArgumentParser(stderr=stderr, description="Play the Galactic Exodus integrated command-response prototype.")
    parser.add_argument("--seed", type=int, help="Requested seed.")
    return parser


def parse_args(argv: Sequence[str], stderr: TextIO) -> argparse.Namespace:
    parser = build_parser(stderr)
    if not any(argument == "--seed" or argument.startswith("--seed=") for argument in argv):
        parser.print_help(stderr)
        raise SystemExit(0)
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None, *, stdin: TextIO | None = None, stdout: TextIO | None = None, stderr: TextIO | None = None) -> int:
    effective_argv = list(sys.argv[1:] if argv is None else argv)
    effective_stdin = sys.stdin if stdin is None else stdin
    effective_stdout = sys.stdout if stdout is None else stdout
    effective_stderr = sys.stderr if stderr is None else stderr
    try:
        args = parse_args(effective_argv, effective_stderr)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 1
    contracts = load_default_contracts()
    session = create_session(args.seed, contracts=contracts)
    initial = CliResult(True, "INIT", (session.last_event_summary or f"GAME  started seed={args.seed}",))
    effective_stdout.write(render_integrated_response(session, initial))
    while True:
        effective_stdout.write("COMMAND> ")
        effective_stdout.flush()
        try:
            line = _read_command_line(effective_stdin)
        except CommandInputInterrupted:
            effective_stderr.write("input decode error; session ended\n")
            break
        if line is None:
            break
        result = execute_command(session, parse_integrated_command(line))
        if result.should_quit:
            break
        effective_stdout.write(render_integrated_response(session, result))
    return 0
