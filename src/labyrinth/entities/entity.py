"""Base Entity — anything with a position, bounds, and stats.

Subclassed by Player, Companion, Enemy. Keeps the common movement/collision
plumbing in one place.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from labyrinth import config
from labyrinth.entities.stats import Stats

if TYPE_CHECKING:
    from labyrinth.world.dungeon_level import DungeonLevel


class Entity:
    """A thing in the world with position, bounds, and stats."""

    def __init__(
        self,
        *,
        x: float,
        y: float,
        stats: Stats | None = None,
        size: int = config.PLAYER_SPRITE_SIZE,
    ) -> None:
        self.x = float(x)
        self.y = float(y)
        self.size = size
        self.stats: Stats = stats if stats is not None else Stats()

    # ---------------------------------------------------------------- geometry

    @property
    def rect(self) -> pygame.Rect:
        """AABB in world pixels, centered on (x, y)."""
        half = self.size // 2
        return pygame.Rect(int(self.x - half), int(self.y - half), self.size, self.size)

    # ---------------------------------------------------------------- movement

    def try_move(self, dx: float, dy: float, level: DungeonLevel) -> None:
        """Move by ``(dx, dy)`` in world pixels, blocking against walls.

        Uses axis-separated movement so sliding along walls feels right.
        """
        if dx != 0.0:
            self.x += dx
            if level.collides(self.rect):
                # Roll back and snap to the wall.
                self.x -= dx
        if dy != 0.0:
            self.y += dy
            if level.collides(self.rect):
                self.y -= dy
