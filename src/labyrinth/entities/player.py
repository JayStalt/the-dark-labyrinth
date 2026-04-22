"""Player — the warrior. The one entity always in every run."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from labyrinth import config
from labyrinth.entities.entity import Entity
from labyrinth.entities.stats import Stats

if TYPE_CHECKING:
    from labyrinth.world.dungeon_level import DungeonLevel


# Default warrior stats. Overridden when other classes exist.
WARRIOR_STATS = Stats(
    max_hp=30, hp=30,
    atk=7,
    defense=3,
    spd=config.PLAYER_SPEED_PPS,
    crit=0.05,
)


class Player(Entity):
    """The player-controlled character. For v1, always the Warrior."""

    def __init__(self, *, x: float, y: float, stats: Stats | None = None) -> None:
        super().__init__(
            x=x,
            y=y,
            stats=stats if stats is not None else Stats(**WARRIOR_STATS.__dict__),
            size=config.PLAYER_SPRITE_SIZE,
        )
        # Facing: -1 / 0 / +1 on each axis. Used for attack direction later.
        self.facing_x = 0
        self.facing_y = 1

    # ----------------------------------------------------------- per-frame

    def move(self, dx_norm: float, dy_norm: float, dt: float, level: DungeonLevel) -> None:
        """Move given normalized input ``(dx_norm, dy_norm)`` and delta time."""
        if dx_norm != 0.0 or dy_norm != 0.0:
            self.facing_x = 0 if dx_norm == 0 else (1 if dx_norm > 0 else -1)
            self.facing_y = 0 if dy_norm == 0 else (1 if dy_norm > 0 else -1)

        dx = dx_norm * self.stats.spd * dt
        dy = dy_norm * self.stats.spd * dt
        self.try_move(dx, dy, level)

    # ----------------------------------------------------------- rendering

    def draw(self, surface: pygame.Surface, cam_x: float, cam_y: float) -> None:
        """Placeholder: a rusty-red square with a lighter core. Swap for a sprite."""
        half = self.size // 2
        rx = int(self.x - cam_x) - half
        ry = int(self.y - cam_y) - half

        body = pygame.Rect(rx, ry, self.size, self.size)
        pygame.draw.rect(surface, config.COLOR_PLAYER_DARK, body)
        inner = body.inflate(-6, -6)
        pygame.draw.rect(surface, config.COLOR_PLAYER, inner)

        # Tiny facing nub so you can see which way you're pointing.
        nx = body.centerx + self.facing_x * (half - 2)
        ny = body.centery + self.facing_y * (half - 2)
        pygame.draw.circle(surface, config.COLOR_TEXT, (nx, ny), 2)
