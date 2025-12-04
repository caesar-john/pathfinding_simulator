from dataclasses import dataclass
from typing import Tuple


Color = Tuple[int, int, int]


@dataclass
class Node:
    """Represents a single cell in the grid."""

    row: int
    col: int
    size: int

    is_start: bool = False
    is_end: bool = False
    is_obstacle: bool = False
    is_visited: bool = False
    in_frontier: bool = False
    in_path: bool = False

    # Optional cost used for heatmap visualization
    cost: float = 0.0

    def get_pos(self) -> Tuple[int, int]:
        return self.row, self.col

    # Base colors (without heatmap)
    @staticmethod
    def color_empty() -> Color:
        return 255, 255, 255  # white

    @staticmethod
    def color_obstacle() -> Color:
        return 0, 0, 0  # black

    @staticmethod
    def color_start() -> Color:
        return 0, 255, 0  # green

    @staticmethod
    def color_end() -> Color:
        return 255, 0, 0  # red

    @staticmethod
    def color_visited() -> Color:
        return 0, 0, 255  # blue

    @staticmethod
    def color_frontier() -> Color:
        return 255, 165, 0  # orange

    @staticmethod
    def color_path() -> Color:
        return 255, 255, 0  # yellow


