"""Procedural dungeon generation.

v1: Recursive-backtracker maze. Produces a "perfect maze" — every cell
reachable, exactly one path between any two cells. Good enough to walk
around in; insufficient for the final design (we want rooms for shops,
combat arenas, etc. — see DESIGN.md §5.1).

The generator works on a CELL grid of size (width, height), then expands
to a TILE grid of size (2*width + 1, 2*height + 1) where each cell becomes
one floor tile surrounded by walls; carved passages knock out the wall
between neighbouring cells.

TODO(v2): Room-based generator (BSP or hand-authored room templates stitched
together). Must produce:
  - Combat arenas
  - Shop rooms (with an NPC anchor tile)
  - Rest rooms
  - Guaranteed path from spawn to stairs-down
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from labyrinth.world.tile import Tile

Grid = list[list[Tile]]


@dataclass(frozen=True)
class GeneratedMap:
    """The result of a generation pass."""

    grid: Grid
    width: int   # in tiles
    height: int  # in tiles
    spawn_tile: tuple[int, int]   # (tx, ty)
    exit_tile: tuple[int, int]    # (tx, ty) — placeholder until stairs exist


def generate_maze(
    width_cells: int,
    height_cells: int,
    *,
    seed: int | None = None,
) -> GeneratedMap:
    """Generate a recursive-backtracker maze.

    Args:
        width_cells: Number of cells horizontally (tile grid width will be
            ``2 * width_cells + 1``).
        height_cells: Number of cells vertically.
        seed: Optional RNG seed for reproducibility.

    Returns:
        A ``GeneratedMap`` with the tile grid, dimensions, and spawn/exit tiles.
    """
    if width_cells < 2 or height_cells < 2:
        raise ValueError("Maze must be at least 2x2 cells")

    rng = random.Random(seed)

    tile_w = 2 * width_cells + 1
    tile_h = 2 * height_cells + 1

    # Start all walls.
    grid: Grid = [[Tile.WALL for _ in range(tile_w)] for _ in range(tile_h)]

    # Cell (cx, cy) maps to tile (2*cx + 1, 2*cy + 1).
    def cell_to_tile(cx: int, cy: int) -> tuple[int, int]:
        return (2 * cx + 1, 2 * cy + 1)

    visited = [[False] * width_cells for _ in range(height_cells)]

    # Iterative DFS with an explicit stack to avoid Python recursion limits
    # on larger mazes.
    start = (rng.randrange(width_cells), rng.randrange(height_cells))
    stack: list[tuple[int, int]] = [start]
    visited[start[1]][start[0]] = True
    tx, ty = cell_to_tile(*start)
    grid[ty][tx] = Tile.FLOOR

    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while stack:
        cx, cy = stack[-1]
        neighbours: list[tuple[int, int, int, int]] = []
        for dx, dy in dirs:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < width_cells and 0 <= ny < height_cells and not visited[ny][nx]:
                neighbours.append((nx, ny, dx, dy))

        if not neighbours:
            stack.pop()
            continue

        nx, ny, dx, dy = rng.choice(neighbours)
        visited[ny][nx] = True

        # Carve the wall between (cx, cy) and (nx, ny), and the new cell itself.
        ctx, cty = cell_to_tile(cx, cy)
        ntx, nty = cell_to_tile(nx, ny)
        wall_tx = ctx + dx
        wall_ty = cty + dy
        grid[wall_ty][wall_tx] = Tile.FLOOR
        grid[nty][ntx] = Tile.FLOOR

        stack.append((nx, ny))

    spawn = cell_to_tile(0, 0)
    exit_ = cell_to_tile(width_cells - 1, height_cells - 1)

    return GeneratedMap(
        grid=grid,
        width=tile_w,
        height=tile_h,
        spawn_tile=spawn,
        exit_tile=exit_,
    )
