from dataclasses import dataclass

COMMAND_MOVE = "MOVE"
COMMAND_INTERACT = "INTERACT"
COMMAND_EXIT = "EXIT"


@dataclass(frozen=True, slots=True)
class IntegratedCommand:
    kind: str
    directions: tuple[str, ...] = ()
    raw: str = ""
