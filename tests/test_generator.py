"""Tests for the maze generator.

These tests deliberately avoid importing pygame — the generator should be
pure logic over a tile grid so it stays unit-testable.
"""

from __future__ import annotations

from labyrinth.world.generator import generate_maze
from labyrinth.world.tile import Tile


def test_generate_dimensions() -> None:
    gen = generate_maze(10, 8, seed=42)
    assert gen.width == 2 * 10 + 1
    assert gen.height == 2 * 8 + 1
    assert len(gen.grid) == gen.height
    assert all(len(row) == gen.width for row in gen.grid)


def test_borders_are_walls() -> None:
    gen = generate_maze(8, 6, seed=1)
    for x in range(gen.width):
        assert gen.grid[0][x] == Tile.WALL
        assert gen.grid[gen.height - 1][x] == Tile.WALL
    for y in range(gen.height):
        assert gen.grid[y][0] == Tile.WALL
        assert gen.grid[y][gen.width - 1] == Tile.WALL


def test_spawn_and_exit_are_floor() -> None:
    gen = generate_maze(8, 6, seed=7)
    sx, sy = gen.spawn_tile
    ex, ey = gen.exit_tile
    assert gen.grid[sy][sx] == Tile.FLOOR
    assert gen.grid[ey][ex] == Tile.FLOOR


def test_perfect_maze_connectivity() -> None:
    """Every floor tile should be reachable from the spawn (recursive-backtracker
    produces a perfect maze: all cells connected)."""
    gen = generate_maze(10, 10, seed=123)
    sx, sy = gen.spawn_tile
    w, h = gen.width, gen.height

    seen: set[tuple[int, int]] = set()
    stack = [(sx, sy)]
    while stack:
        x, y = stack.pop()
        if (x, y) in seen:
            continue
        if not (0 <= x < w and 0 <= y < h):
            continue
        if gen.grid[y][x] != Tile.FLOOR:
            continue
        seen.add((x, y))
        stack.extend([(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)])

    total_floor = sum(
        1 for row in gen.grid for cell in row if cell == Tile.FLOOR
    )
    assert len(seen) == total_floor, (
        f"Expected all {total_floor} floor tiles reachable, got {len(seen)}"
    )


def test_deterministic_with_seed() -> None:
    a = generate_maze(12, 9, seed=999)
    b = generate_maze(12, 9, seed=999)
    assert a.grid == b.grid
    assert a.spawn_tile == b.spawn_tile
    assert a.exit_tile == b.exit_tile


def test_rejects_tiny_mazes() -> None:
    import pytest
    with pytest.raises(ValueError):
        generate_maze(1, 5, seed=0)
    with pytest.raises(ValueError):
        generate_maze(5, 1, seed=0)
