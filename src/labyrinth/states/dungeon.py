"""DungeonState — explore the Labyrinth.

The playable MVP scene: generates a maze, spawns the player, runs a camera
that follows the player, and renders everything. Combat encounters and NPC
dialogue will ``push`` their own states on top of this one.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from labyrinth import config
from labyrinth.entities.player import Player
from labyrinth.states.base import State
from labyrinth.world.dungeon_level import DungeonLevel

if TYPE_CHECKING:
    from labyrinth.game import Game


class DungeonState(State):
    """The player wandering the Labyrinth."""

    def __init__(self, game: Game, *, floor: int = 1, seed: int | None = None) -> None:
        super().__init__(game)
        self.floor = floor
        self.level = DungeonLevel.generate(
            width=config.MAZE_WIDTH_CELLS,
            height=config.MAZE_HEIGHT_CELLS,
            seed=seed,
        )

        spawn_tx, spawn_ty = self.level.spawn_tile
        self.player = Player(
            x=spawn_tx * config.TILE_SIZE + config.TILE_SIZE // 2,
            y=spawn_ty * config.TILE_SIZE + config.TILE_SIZE // 2,
        )

        # Camera offset in pixels. Positive values scroll the world left/up.
        self._camera_x = 0.0
        self._camera_y = 0.0

        # Pre-render the static map to a surface so we only paint once.
        self._map_surface = self._render_map_surface()

    # -------------------------------------------------------------------- input

    def handle_events(self, events: list[pygame.event.Event]) -> None:
        # No single-event actions yet (interact, open inventory, etc.).
        # Continuous movement is polled from key state in update().
        # TODO: bind interact key (E) -> trigger dialogue / shop / rest
        return

    # ------------------------------------------------------------------- update

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        dx = 0.0
        dy = 0.0
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy -= 1.0
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy += 1.0
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= 1.0
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += 1.0

        # Normalize so diagonals aren't faster.
        if dx != 0.0 and dy != 0.0:
            inv = 0.70710678  # 1 / sqrt(2)
            dx *= inv
            dy *= inv

        self.player.move(dx, dy, dt, self.level)

        # Camera follows player, clamped to world bounds.
        target_cx = self.player.x - config.SCREEN_WIDTH / 2
        target_cy = self.player.y - config.SCREEN_HEIGHT / 2

        world_w = self.level.grid_width * config.TILE_SIZE
        world_h = self.level.grid_height * config.TILE_SIZE

        # Clamp — but only if the world is larger than the viewport.
        if world_w > config.SCREEN_WIDTH:
            target_cx = max(0.0, min(target_cx, world_w - config.SCREEN_WIDTH))
        else:
            target_cx = (world_w - config.SCREEN_WIDTH) / 2
        if world_h > config.SCREEN_HEIGHT:
            target_cy = max(0.0, min(target_cy, world_h - config.SCREEN_HEIGHT))
        else:
            target_cy = (world_h - config.SCREEN_HEIGHT) / 2

        self._camera_x = target_cx
        self._camera_y = target_cy

    # ---------------------------------------------------------------------- draw

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(config.COLOR_BG)
        surface.blit(self._map_surface, (-int(self._camera_x), -int(self._camera_y)))
        self.player.draw(surface, self._camera_x, self._camera_y)

        # Floor indicator — temporary. Replace with HUD widget.
        label = self.game.debug_font.render(
            f"Floor {self.floor}", True, config.COLOR_TEXT
        )
        surface.blit(label, (config.SCREEN_WIDTH - label.get_width() - 10, 10))

    # --------------------------------------------------------------------- debug

    def debug_lines(self) -> list[str]:
        px = int(self.player.x)
        py = int(self.player.y)
        tx = px // config.TILE_SIZE
        ty = py // config.TILE_SIZE
        return [
            f"Player px: ({px}, {py})",
            f"Player tile: ({tx}, {ty})",
            f"Camera: ({int(self._camera_x)}, {int(self._camera_y)})",
            f"Level: {self.level.grid_width}x{self.level.grid_height}",
        ]

    # --------------------------------------------------------------- rendering

    def _render_map_surface(self) -> pygame.Surface:
        """Pre-render the static map tiles to a surface."""
        w = self.level.grid_width * config.TILE_SIZE
        h = self.level.grid_height * config.TILE_SIZE
        surf = pygame.Surface((w, h)).convert()
        surf.fill(config.COLOR_BG)

        ts = config.TILE_SIZE
        for ty in range(self.level.grid_height):
            for tx in range(self.level.grid_width):
                rect = pygame.Rect(tx * ts, ty * ts, ts, ts)
                if self.level.is_wall(tx, ty):
                    pygame.draw.rect(surf, config.COLOR_WALL, rect)
                    # A 1px highlight on the top/left for a bit of relief.
                    pygame.draw.line(
                        surf,
                        config.COLOR_WALL_HIGHLIGHT,
                        (rect.left, rect.top),
                        (rect.right - 1, rect.top),
                    )
                    pygame.draw.line(
                        surf,
                        config.COLOR_WALL_HIGHLIGHT,
                        (rect.left, rect.top),
                        (rect.left, rect.bottom - 1),
                    )
                else:
                    pygame.draw.rect(surf, config.COLOR_FLOOR, rect)
                    # Accent speckles on a deterministic hash for texture.
                    if (tx * 7 + ty * 13) % 11 == 0:
                        pygame.draw.rect(
                            surf,
                            config.COLOR_FLOOR_ACCENT,
                            pygame.Rect(rect.left + 4, rect.top + 4, 3, 3),
                        )

        return surf
