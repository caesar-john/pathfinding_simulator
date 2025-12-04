import heapq
from typing import Dict, Generator, List, Optional, Tuple, Set

GridPos = Tuple[int, int]


def manhattan(a: GridPos, b: GridPos) -> float:
    """Manhattan distance heuristic for 4-connected grid."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reconstruct_path(came_from: Dict[GridPos, Optional[GridPos]], end: GridPos) -> List[GridPos]:
    path: List[GridPos] = []
    current = end
    while current is not None and current in came_from:
        path.append(current)
        current = came_from[current]
    path.reverse()
    return path


def get_neighbors(grid, node: GridPos) -> List[GridPos]:
    (r, c) = node
    neighbors: List[GridPos] = []
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if grid.in_bounds(nr, nc) and not grid.is_obstacle(nr, nc):
            neighbors.append((nr, nc))
    return neighbors


def search(grid, start: GridPos, end: GridPos) -> Generator[dict, None, None]:
    """
    A* search on a grid with Manhattan heuristic.

    Yields state dictionaries:
        {
            "current": (r, c),
            "visited": set of (r, c),
            "frontier": set of (r, c),
            "path": list of (r, c),
            "costs": dict mapping (r, c) -> g-score (distance from start)
        }
    """
    open_set: List[Tuple[float, GridPos]] = []
    heapq.heappush(open_set, (0.0, start))

    came_from: Dict[GridPos, Optional[GridPos]] = {start: None}
    g_score: Dict[GridPos, float] = {start: 0.0}

    visited: Set[GridPos] = set()
    frontier: Set[GridPos] = {start}

    while open_set:
        _, current = heapq.heappop(open_set)
        if current in visited:
            continue

        visited.add(current)
        frontier.discard(current)

        # Yield current step
        yield {
            "current": current,
            "visited": set(visited),
            "frontier": set(frontier),
            "path": reconstruct_path(came_from, current),
            "costs": dict(g_score),
        }

        if current == end:
            final_path = reconstruct_path(came_from, end)
            yield {
                "current": current,
                "visited": set(visited),
                "frontier": set(frontier),
                "path": final_path,
                "costs": dict(g_score),
            }
            return

        for neighbor in get_neighbors(grid, current):
            tentative_g = g_score[current] + 1.0
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                came_from[neighbor] = current
                f_score = tentative_g + manhattan(neighbor, end)
                heapq.heappush(open_set, (f_score, neighbor))
                if neighbor not in visited:
                    frontier.add(neighbor)


