from collections import deque
from typing import Generator, List, Optional, Tuple, Dict

GridPos = Tuple[int, int]


def reconstruct_path(came_from: Dict[GridPos, Optional[GridPos]], end: GridPos) -> List[GridPos]:
    """Reconstruct path from start to end using the came_from dictionary."""
    path: List[GridPos] = []
    current = end
    while current is not None and current in came_from:
        path.append(current)
        current = came_from[current]
    path.reverse()
    return path


def get_neighbors(grid, node: GridPos) -> List[GridPos]:
    """Return non-obstacle 4-connected neighbors of node."""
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
    Breadth-First Search on an unweighted grid.

    Yields dictionaries describing the current search state:
        {
            "current": (r, c),
            "visited": set of (r, c),
            "frontier": set of (r, c),
            "path": list of (r, c)  # current best-known path to `current` (or final at the end)
        }
    """
    queue: deque[GridPos] = deque()
    queue.append(start)
    visited = set([start])
    frontier = set([start])
    came_from: Dict[GridPos, Optional[GridPos]] = {start: None}

    while queue:
        current = queue.popleft()
        frontier.discard(current)

        # Yield current state before exploring neighbors
        yield {
            "current": current,
            "visited": set(visited),
            "frontier": set(frontier),
            "path": reconstruct_path(came_from, current),
            "costs": None,  # BFS has no weighted costs
        }

        if current == end:
            # Final state with full path from start to end
            final_path = reconstruct_path(came_from, end)
            yield {
                "current": current,
                "visited": set(visited),
                "frontier": set(frontier),
                "path": final_path,
                "costs": None,
            }
            return

        for neighbor in get_neighbors(grid, current):
            if neighbor not in visited:
                visited.add(neighbor)
                came_from[neighbor] = current
                queue.append(neighbor)
                frontier.add(neighbor)


