from typing import List, Optional, Tuple, Dict

import pygame

from node import Node


GridPos = Tuple[int, int]


class Grid:
    """
    Represents the 2D grid of nodes and handles drawing and mouse interaction.
    """

    def __init__(self, rows: int, cols: int, width: int, height: int):
        self.rows = rows
        self.cols = cols
        self.width = width
        self.height = height

        # Each cell is a square
        self.cell_size = width // cols

        self.nodes: List[List[Node]] = [
            [Node(r, c, self.cell_size) for c in range(cols)] for r in range(rows)
        ]

        self.start: Optional[GridPos] = None
        self.end: Optional[GridPos] = None

        # Heatmap info: cost per node (r, c) and min/max for gradient
        self.costs: Dict[GridPos, float] = {}
        self.min_cost: float = 0.0
        self.max_cost: float = 1.0

    # ----------------------------------------------------------------------------------
    # Utility and state helpers
    # ----------------------------------------------------------------------------------
    def reset_search_state(self) -> None:
        """Clear visited/frontier/path flags, but keep obstacles and start/end."""
        self.costs.clear()
        self.min_cost = 0.0
        self.max_cost = 1.0

        for row in self.nodes:
            for node in row:
                node.is_visited = False
                node.in_frontier = False
                node.in_path = False
                node.cost = 0.0

    def reset_all(self) -> None:
        """Clear everything: obstacles, start, end, and search state."""
        self.start = None
        self.end = None
        self.costs.clear()
        for row in self.nodes:
            for node in row:
                node.is_start = False
                node.is_end = False
                node.is_obstacle = False
                node.is_visited = False
                node.in_frontier = False
                node.in_path = False
                node.cost = 0.0

    def in_bounds(self, r: int, c: int) -> bool:
        return 0 <= r < self.rows and 0 <= c < self.cols

    def is_obstacle(self, r: int, c: int) -> bool:
        return self.nodes[r][c].is_obstacle

    def get_node(self, r: int, c: int) -> Node:
        return self.nodes[r][c]

    def set_start(self, r: int, c: int) -> None:
        if self.start is not None:
            old_r, old_c = self.start
            self.nodes[old_r][old_c].is_start = False
        self.start = (r, c)
        self.nodes[r][c].is_start = True

    def set_end(self, r: int, c: int) -> None:
        if self.end is not None:
            old_r, old_c = self.end
            self.nodes[old_r][old_c].is_end = False
        self.end = (r, c)
        self.nodes[r][c].is_end = True

    def toggle_obstacle(self, r: int, c: int, value: bool) -> None:
        node = self.nodes[r][c]
        if node.is_start or node.is_end:
            return
        node.is_obstacle = value

    # ----------------------------------------------------------------------------------
    # Mouse handling
    # ----------------------------------------------------------------------------------
    def get_cell_from_mouse(self, pos: Tuple[int, int]) -> Optional[GridPos]:
        x, y = pos
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return None
        col = x // self.cell_size
        row = y // self.cell_size
        if not self.in_bounds(row, col):
            return None
        return row, col

    # ----------------------------------------------------------------------------------
    # Heatmap utilities
    # ----------------------------------------------------------------------------------
    def update_costs(self, costs: Dict[GridPos, float]) -> None:
        """Store per-cell costs and compute global min/max for heatmap."""
        self.costs = dict(costs)
        if not self.costs:
            self.min_cost, self.max_cost = 0.0, 1.0
            return

        values = list(self.costs.values())
        self.min_cost = min(values)
        self.max_cost = max(values)
        if self.max_cost == self.min_cost:
            # Avoid division by zero; treat all costs as the same.
            self.max_cost = self.min_cost + 1.0

        # Update each node's cost
        for (r, c), cost in self.costs.items():
            if self.in_bounds(r, c):
                self.nodes[r][c].cost = cost

    def _cost_to_heat_color(self, cost: float) -> Tuple[int, int, int]:
        """
        Map a cost value to an RGB color between blue (low) and red (high).

        Normalizes cost to [0, 1] and interpolates:
            t = 0.0 -> blue  (0, 0, 255)
            t = 1.0 -> red   (255, 0, 0)
        """
        if self.max_cost <= self.min_cost:
            t = 0.0
        else:
            t = (cost - self.min_cost) / (self.max_cost - self.min_cost)
            t = max(0.0, min(1.0, t))

        # Linear interpolation in RGB space between blue and red
        r = int(255 * t)
        g = 0
        b = int(255 * (1.0 - t))
        return r, g, b

    # ----------------------------------------------------------------------------------
    # Drawing
    # ----------------------------------------------------------------------------------
    def draw(self, screen: pygame.Surface, show_heatmap: bool = False) -> None:
        """Draw all nodes and grid lines."""
        for r in range(self.rows):
            for c in range(self.cols):
                node = self.nodes[r][c]

                # Determine base color
                if node.is_obstacle:
                    color = Node.color_obstacle()
                elif node.is_start:
                    color = Node.color_start()
                elif node.is_end:
                    color = Node.color_end()
                elif node.in_path:
                    color = Node.color_path()
                elif node.in_frontier:
                    color = Node.color_frontier()
                elif node.is_visited:
                    color = Node.color_visited()
                else:
                    color = Node.color_empty()

                # Optionally overlay heatmap for visited nodes
                if show_heatmap and node.is_visited and (r, c) in self.costs:
                    heat_color = self._cost_to_heat_color(node.cost)
                    # Mix heat color with base color (simple average)
                    color = (
                        (color[0] + heat_color[0]) // 2,
                        (color[1] + heat_color[1]) // 2,
                        (color[2] + heat_color[2]) // 2,
                    )

                x = c * self.cell_size
                y = r * self.cell_size
                pygame.draw.rect(
                    screen,
                    color,
                    (x, y, self.cell_size, self.cell_size),
                )

        # Draw grid lines on top
        for r in range(self.rows + 1):
            pygame.draw.line(
                screen,
                (200, 200, 200),
                (0, r * self.cell_size),
                (self.width, r * self.cell_size),
            )
        for c in range(self.cols + 1):
            pygame.draw.line(
                screen,
                (200, 200, 200),
                (c * self.cell_size, 0),
                (c * self.cell_size, self.height),
            )


