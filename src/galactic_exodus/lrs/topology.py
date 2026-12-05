from __future__ import annotations

import heapq
from .model import *

def terrain_cost(symbol: str) -> int:
    try:
        return TERRAIN_COSTS[symbol]
    except KeyError as exc:
        raise ValueError(f"unknown terrain symbol: {symbol!r}") from exc


def plain_movement_cost(symbol: str) -> int:
    terrain_cost(symbol)
    return 1


def neighbors(position: Position) -> list[Position]:
    x, y = position
    adjacent: list[Position] = []
    for next_x, next_y in ((x, y + 1), (x + 1, y), (x, y - 1), (x - 1, y)):
        if 1 <= next_x <= WIDTH and 1 <= next_y <= HEIGHT:
            adjacent.append((next_x, next_y))
    return adjacent


def normalize_edge(start: Position, goal: Position) -> Edge:
    return (start, goal) if start <= goal else (goal, start)


def undirected_adjacent_edges() -> list[Edge]:
    edges: list[Edge] = []
    for y in range(1, HEIGHT + 1):
        for x in range(1, WIDTH + 1):
            position = (x, y)
            for neighbor in ((x + 1, y), (x, y + 1)):
                if 1 <= neighbor[0] <= WIDTH and 1 <= neighbor[1] <= HEIGHT:
                    edges.append((position, neighbor))
    return edges


def shortest_path(
    cells: Cells,
    start: Position,
    goal: Position,
    blocked_edges: set[Edge] | None = None,
    forbidden_nodes: set[Position] | None = None,
    cost_function: CostFunction = terrain_cost,
) -> PathResult | None:
    if start not in cells:
        raise ValueError(f"start position is outside map cells: {start}")
    if goal not in cells:
        raise ValueError(f"goal position is outside map cells: {goal}")
    blocked = blocked_edges or set()
    forbidden = forbidden_nodes or set()
    if start in forbidden or goal in forbidden:
        return None

    queue: list[tuple[int, int, Position]] = [(0, 0, start)]
    best: dict[Position, tuple[int, int]] = {start: (0, 0)}

    while queue:
        cost, steps, position = heapq.heappop(queue)
        if (cost, steps) != best.get(position):
            continue
        if position == goal:
            return PathResult(cost=cost, steps=steps)

        for neighbor in neighbors(position):
            if neighbor in forbidden:
                continue
            if normalize_edge(position, neighbor) in blocked:
                continue
            candidate = (cost + cost_function(cells[neighbor]), steps + 1)
            previous = best.get(neighbor)
            if previous is None or candidate < previous:
                best[neighbor] = candidate
                heapq.heappush(queue, (candidate[0], candidate[1], neighbor))

    return None


def shortest_path_cost(
    cells: Cells,
    start: Position,
    goal: Position,
    blocked_edges: set[Edge],
    *,
    forbid_home_on_route: bool = False,
) -> int | None:
    forbidden_nodes = {SPECIAL_H} if forbid_home_on_route else None
    result = shortest_path(
        cells,
        start,
        goal,
        blocked_edges,
        forbidden_nodes=forbidden_nodes,
    )
    return None if result is None else result.cost
