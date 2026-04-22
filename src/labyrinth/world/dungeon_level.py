"""DungeonLevel — runtime representation of one floor of the Labyrinth.

Wraps a generated tile grid and exposes queries the game needs: wall tests,
rect collisions for movement, tile coordinates for spawn/exit.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import pygame

from labyrinth import config
from labyrinth.world.generator import GeneratedMap, generate_maze
from labyrinth.world.tile import Tile


@dataclass
class DungeonLevel:
    """One floor of the Labyrinth."""

    grid: list[list[Tile]]
    grid_width: int
    grid_height: int
    spawn_tile: tuple[int, int]
    exit_tile: tuple[int, int]
    # TODO: npcs: list[NPC], encounters: list[EncounterPoint], shops: list[Shop], ...
    _wall_rects: list[pygame.Rect] = field(default_factory=list)

    @classmethod
    def generate(
        cls,
        *,
        width: int,
        height: int,
        seed: int | None = None,
    ) -> DungeonLevel:
        gen: GeneratedMap = generate_maze(width, height, seed=seed)
        level = cls(
            grid=gen.grid,
            grid_width=gen.width,
            grid_height=gen.height,
            spawn_tile=gen.spawn_tile,
            exit_tile=gen.exit_tile,
        )
        level._wall_rects = level._build_wall_rects()
        return level

    # ---------------------------------------------------------------- queries

    def is_wall(self, tx: int, ty: int) -> bool:
        if tx < 0 or ty < 0 or tx >= self.grid_width or ty >= self.grid_height:
            return True  # out of bounds = solid
        return self.grid[ty][tx] == Tile.WALL

    def collides(self, rect: pygame.Rect) -> bool:
        """True if ``rect`` (in world pixels) overlaps any wall tile."""
        ts = config.TILE_SIZE
        x0 = max(0, rect.left // ts)
        x1 = min(self.grid_width - 1, rect.right // ts)
        y0 = max(0, rect.top // ts)
        y1 = min(self.grid_height - 1, rect.bottom // ts)
        for ty in range(y0, y1 + 1):
            for tx in range(x0, x1 + 1):
                if self.is_wall(tx, ty):
                    wall_rect = pygame.Rect(tx * ts, ty * ts, ts, ts)
                    if rect.colliderect(wall_rect):
                        return True
        return False

    # ------------------------------------------------------------- internals

    def _build_wall_rects(self) -> list[pygame.Rect]:
        """Not used by the broad-phase above, but handy for debug draws."""
        rects: list[pygame.Rect] = []
        ts = config.TILE_SIZE
        for ty, row in enumerate(self.grid):
            for tx, cell in enumerate(row):
                if cell == Tile.WALL:
                    rects.append(pygame.Rect(tx * ts, ty * ts, ts, ts))
        return rects
