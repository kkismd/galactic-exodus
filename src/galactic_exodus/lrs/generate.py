from __future__ import annotations

import random
from .model import *
from .topology import *

def generate_map(seed: int, resource_count: int, rift_density: float = DEFAULT_RIFT_DENSITY) -> GalacticMap:
    validate_resource_count(resource_count)
    validate_rift_density(rift_density)

    rng = random.Random(seed)
    b_position = rng.choice(CENTRAL_B_CANDIDATES)

    reserved = {SPECIAL_S, SPECIAL_H, b_position, *CENTRAL_B_CANDIDATES}
    resource_candidates = [
        (x, y)
        for y in range(1, HEIGHT + 1)
        for x in range(1, WIDTH + 1)
        if (x, y) not in reserved
    ]
    r_positions = rng.sample(resource_candidates, resource_count)

    cells: dict[tuple[int, int], str] = {}
    for y in range(1, HEIGHT + 1):
        for x in range(1, WIDTH + 1):
            cells[(x, y)] = weighted_terrain(rng)

    cells[SPECIAL_S] = "S"
    cells[SPECIAL_H] = "H"
    cells[b_position] = "B"
    for position in r_positions:
        cells[position] = "R"

    rift_edges = sample_rift_edges(seed, rift_density, cells)

    return GalacticMap(
        seed=seed,
        resource_count=resource_count,
        rift_density=rift_density,
        b_position=b_position,
        r_positions=sorted(r_positions, key=lambda pos: (-pos[1], pos[0])),
        rift_edges=rift_edges,
        cells=cells,
    )


def weighted_terrain(rng: random.Random) -> str:
    roll = rng.random()
    cumulative = 0.0
    for symbol, weight in zip(TERRAIN_SYMBOLS, TERRAIN_WEIGHTS):
        cumulative += weight
        if roll < cumulative:
            return symbol
    return TERRAIN_SYMBOLS[-1]


def rift_count_for_density(rift_density: float) -> int:
    validate_rift_density(rift_density)
    return round(TOTAL_UNDIRECTED_EDGES * rift_density)


def eligible_rift_edges(cells: Cells) -> list[Edge]:
    return [
        edge
        for edge in undirected_adjacent_edges()
        if cells[edge[0]] == "." or cells[edge[1]] == "."
    ]


def sample_rift_edges(seed: int, rift_density: float, cells: Cells) -> tuple[Edge, ...]:
    rift_count = rift_count_for_density(rift_density)
    edges = eligible_rift_edges(cells)
    if len(edges) < rift_count:
        raise ValueError(
            "eligible rift edges are insufficient for requested rift density: "
            f"eligible={len(edges)} requested={rift_count}"
        )
    rng = random.Random(f"{seed}:rift")
    selected = rng.sample(edges, rift_count)
    return tuple(sorted(selected))


def create_playable_map(
    requested_seed: int,
    settings: GameSettings,
    *,
    generate_candidate: CandidateGenerator | None = None,
    is_reachable: ReachabilityPredicate | None = None,
) -> tuple[GalacticMap, int, int]:
    if generate_candidate is None:
        generate_candidate = generate_map
    if is_reachable is None:
        is_reachable = is_goal_reachable
    last_candidate_seed: int | None = None
    for attempt in range(MAX_GENERATION_ATTEMPTS):
        candidate_seed = add_seed_offset(requested_seed, attempt)
        last_candidate_seed = candidate_seed
        galactic_map = generate_candidate(
            candidate_seed,
            settings.resource_count,
            settings.rift_density,
        )
        if is_reachable(galactic_map):
            return galactic_map, candidate_seed, attempt
    raise GenerationError(
        requested_seed=requested_seed,
        attempts=MAX_GENERATION_ATTEMPTS,
        last_candidate_seed=last_candidate_seed,
        reason="NO_REACHABLE_MAP",
        message=f"failed to generate a reachable map after {MAX_GENERATION_ATTEMPTS} attempts",
    )


def add_seed_offset(seed: int, offset: int) -> int:
    candidate = seed + offset
    if not MIN_INT64 <= candidate <= MAX_INT64:
        last_candidate_seed = None if offset == 0 else seed + offset - 1
        raise GenerationError(
            requested_seed=seed,
            attempts=offset + 1,
            last_candidate_seed=last_candidate_seed,
            reason="SEED_OVERFLOW",
            message=f"seed overflow while adding attempt {offset} to requested_seed={seed}",
        )
    return candidate


def is_goal_reachable(galactic_map: GalacticMap) -> bool:
    return (
        shortest_path(
            galactic_map.cells,
            SPECIAL_S,
            SPECIAL_H,
            set(galactic_map.rift_edges),
        )
        is not None
    )
