import re
from typing import TextIO

from galactic_exodus.game.commands import IntegratedCommand

COMMAND_HELP = "HELP"
COMMAND_LOOK = "LOOK"
COMMAND_STATUS = "STATUS"
COMMAND_QUIT = "QUIT"
COMMAND_MOVE = "MOVE"
COMMAND_INTERACT = "INTERACT"
COMMAND_EXIT = "EXIT"
COMMAND_UNKNOWN = "UNKNOWN"
_COMMAND_DIRECTIONS = frozenset({"N", "E", "S", "W"})

class CommandInputInterrupted(Exception):
    """Raised when command input cannot be decoded safely."""


def parse_integrated_command(raw: str) -> IntegratedCommand:
    normalized = _normalize_command_text(raw)
    if normalized == "HELP":
        return IntegratedCommand(kind=COMMAND_HELP, raw=normalized)
    if normalized == "LOOK":
        return IntegratedCommand(kind=COMMAND_LOOK, raw=normalized)
    if normalized == "STATUS":
        return IntegratedCommand(kind=COMMAND_STATUS, raw=normalized)
    if normalized in {"Q", "QUIT"}:
        return IntegratedCommand(kind=COMMAND_QUIT, raw=normalized)
    if normalized == "INTERACT":
        return IntegratedCommand(kind=COMMAND_INTERACT, raw=normalized)

    tokens = normalized.split()
    if len(tokens) == 1 and tokens[0] in _COMMAND_DIRECTIONS:
        return IntegratedCommand(kind=COMMAND_MOVE, directions=(tokens[0],), raw=normalized)
    if tokens and tokens[0] == "MOVE" and tokens[1:]:
        return IntegratedCommand(kind=COMMAND_MOVE, directions=tuple(tokens[1:]), raw=normalized)
    if tokens and tokens[0] == "EXIT" and len(tokens[1:]) == 1:
        return IntegratedCommand(kind=COMMAND_EXIT, directions=(tokens[1],), raw=normalized)
    return IntegratedCommand(kind=COMMAND_UNKNOWN, raw=normalized)


def _normalize_command_text(raw: str) -> str:
    stripped = raw.strip().upper().replace(",", " ")
    return re.sub(r"\s+", " ", stripped)


def _clean_command_input(text: str) -> str:
    cleaned: list[str] = []
    for character in text:
        if character in {"\b", "\x7f"}:
            if cleaned:
                cleaned.pop()
            continue
        if ord(character) < 32 and character != "\t":
            continue
        cleaned.append(character)
    return "".join(cleaned).strip()


def _read_command_line(stdin: TextIO) -> str | None:
    try:
        line = stdin.readline()
    except UnicodeDecodeError as exc:
        raise CommandInputInterrupted from exc
    if line == "":
        return None
    return _clean_command_input(line)
