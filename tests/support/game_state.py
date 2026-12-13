"""Stable comparison helpers for typed integrated-game observations."""
from __future__ import annotations

import dataclasses
import enum
import json
from collections.abc import Mapping


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def key(value):
    if isinstance(value, enum.Enum):
        return ['enum', type(value).__module__.removeprefix('galactic_exodus.') + '.' + type(value).__qualname__, cv(value.value)]
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return ['dataclass', type(value).__module__.removeprefix('galactic_exodus.') + '.' + type(value).__qualname__,
                [[f.name, cv(getattr(value, f.name))] for f in dataclasses.fields(value)]]
    if isinstance(value, tuple):
        return ['tuple', [key(x) for x in value]]
    if isinstance(value, frozenset):
        return ['frozenset', sorted((key(x) for x in value), key=canonical)]
    if value is None:
        return ['none']
    if type(value) in (str, int, float, bool):
        return [type(value).__name__, value]
    raise TypeError(type(value))


def cv(value):
    if isinstance(value, enum.Enum):
        return value.value
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return {f.name: cv(getattr(value, f.name)) for f in dataclasses.fields(value)}
    if isinstance(value, Mapping):
        entries = [[key(k), cv(v)] for k, v in value.items()]
        entries.sort(key=lambda item: canonical(item[0]))
        return {'__mapping_entries__': entries}
    if isinstance(value, (set, frozenset)):
        return sorted((cv(x) for x in value), key=canonical)
    if isinstance(value, (list, tuple)):
        return [cv(x) for x in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    raise TypeError(type(value))


def assert_game_state(test_case, state, recorded):
    """Compare both owned game states with a typed fixed observation."""
    test_case.assertEqual(cv(state.lrs_state), recorded['lrs_state'])
    test_case.assertEqual(cv(state.srs_state), recorded['srs_state'])


def game_state_snapshot(state):
    """Return detached, deterministic values for mutable integrated state."""
    return cv(state.lrs_state), cv(state.srs_state)
