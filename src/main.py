import sys
from typing import Optional, Generator, Dict, Any, Tuple

import pygame

from algorithms import bfs, dijkstra, a_star
from grid import Grid


WINDOW_SIZE = 800
ROWS = 40
COLS = 40
FPS = 60


def run_algorithm_stepwise(
    grid: Grid,
    algo_generator: Generator[dict, None, None],
    clock: pygame.time.Clock,
    screen: pygame.Surface,
    show_heatmap: bool,
) -> None:
    """
    Consume an algorithm generator step-by-step while keeping the Pygame
    event loop responsive and drawing each frame.
    """
    for state in algo_generator:
        # Process events so the window stays responsive during search.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Update grid state from algorithm output
        current = state.get("current")
        visited = state.get("visited", set())
        frontier = state.get("frontier", set())
        path = state.get("path", [])
        costs = state.get("costs")

        # Reset node search flags
        for r in range(grid.rows):
            for c in range(grid.cols):
                node = grid.get_node(r, c)
                node.is_visited = False
                node.in_frontier = False
                node.in_path = False

        # Apply visited, frontier, and path flags
        for (r, c) in visited:
            if grid.in_bounds(r, c):
                grid.get_node(r, c).is_visited = True
        for (r, c) in frontier:
            if grid.in_bounds(r, c):
                grid.get_node(r, c).in_frontier = True
        for (r, c) in path:
            if grid.in_bounds(r, c):
                grid.get_node(r, c).in_path = True

        # Update costs for heatmap if provided
        if costs is not None:
            grid.update_costs(costs)

        # Draw current frame
        screen.fill((255, 255, 255))
        grid.draw(screen, show_heatmap=show_heatmap and costs is not None)
        pygame.display.flip()
        clock.tick(FPS)


def main() -> None:
    pygame.init()
    pygame.display.set_caption("Robot Pathfinding Simulator")
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    clock = pygame.time.Clock()

    grid = Grid(ROWS, COLS, WINDOW_SIZE, WINDOW_SIZE)

    running = True
    setting_start = False
    setting_end = False

    algo_running = False

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    # Reset entire grid
                    grid.reset_all()
                elif event.key == pygame.K_s:
                    # Next click sets start
                    setting_start = True
                    setting_end = False
                elif event.key == pygame.K_e:
                    # Next click sets end
                    setting_end = True
                    setting_start = False
                elif event.key == pygame.K_1:
                    # Run BFS
                    if grid.start is not None and grid.end is not None:
                        grid.reset_search_state()
                        algo_running = True
                        gen = bfs.search(grid, grid.start, grid.end)
                        run_algorithm_stepwise(grid, gen, clock, screen, show_heatmap=False)
                        algo_running = False
                elif event.key == pygame.K_2:
                    # Run Dijkstra
                    if grid.start is not None and grid.end is not None:
                        grid.reset_search_state()
                        algo_running = True
                        gen = dijkstra.search(grid, grid.start, grid.end)
                        run_algorithm_stepwise(grid, gen, clock, screen, show_heatmap=True)
                        algo_running = False
                elif event.key == pygame.K_3:
                    # Run A*
                    if grid.start is not None and grid.end is not None:
                        grid.reset_search_state()
                        algo_running = True
                        gen = a_star.search(grid, grid.start, grid.end)
                        run_algorithm_stepwise(grid, gen, clock, screen, show_heatmap=True)
                        algo_running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and not algo_running:
                pos = pygame.mouse.get_pos()
                cell = grid.get_cell_from_mouse(pos)
                if cell is None:
                    continue
                r, c = cell

                if setting_start:
                    grid.set_start(r, c)
                    setting_start = False
                elif setting_end:
                    grid.set_end(r, c)
                    setting_end = False
                else:
                    # Left click -> place obstacle, right click -> remove
                    if event.button == 1:
                        grid.toggle_obstacle(r, c, True)
                    elif event.button == 3:
                        grid.toggle_obstacle(r, c, False)

        # Draw current frame if no algorithm is running
        screen.fill((255, 255, 255))
        grid.draw(screen, show_heatmap=False)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()


