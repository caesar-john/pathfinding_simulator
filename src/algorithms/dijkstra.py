import heapq
from typing import Dict, Generator, List, Optional, Tuple, Set

GridPos = Tuple[int, int]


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
    Dijkstra's algorithm on a grid with uniform movement cost = 1.

    Yields state dictionaries:
        {
            "current": (r, c),
            "visited": set of (r, c),
            "frontier": set of (r, c),
            "path": list of (r, c),
            "costs": dict mapping (r, c) -> distance from start
        }
    """
    pq: List[Tuple[float, GridPos]] = []
    heapq.heappush(pq, (0.0, start))

    distances: Dict[GridPos, float] = {start: 0.0}
    came_from: Dict[GridPos, Optional[GridPos]] = {start: None}
    visited: Set[GridPos] = set()
    frontier: Set[GridPos] = {start}

    while pq:
        current_dist, current = heapq.heappop(pq)
        if current in visited:
            continue

        visited.add(current)
        frontier.discard(current)

        # Yield current exploration step with current best-known path to current
        yield {
            "current": current,
            "visited": set(visited),
            "frontier": set(frontier),
            "path": reconstruct_path(came_from, current),
            "costs": dict(distances),
        }

        if current == end:
            final_path = reconstruct_path(came_from, end)
            yield {
                "current": current,
                "visited": set(visited),
                "frontier": set(frontier),
                "path": final_path,
                "costs": dict(distances),
            }
            return

        for neighbor in get_neighbors(grid, current):
            new_cost = current_dist + 1.0  # uniform cost
            if neighbor not in distances or new_cost < distances[neighbor]:
                distances[neighbor] = new_cost
                came_from[neighbor] = current
                heapq.heappush(pq, (new_cost, neighbor))
                if neighbor not in visited:
                    frontier.add(neighbor)


