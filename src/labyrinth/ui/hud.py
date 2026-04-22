"""HUD — in-dungeon heads-up display.

STUB. Draws party HP bars, current floor, gold, active ability cooldowns.
Kept as a separate module so the dungeon/combat states can both call into it.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from labyrinth import config

if TYPE_CHECKING:
    from labyrinth.entities.player import Player


def draw_hud(surface: pygame.Surface, player: Player, *, floor: int) -> None:
    """Very minimal placeholder HUD. Replace once art is in."""
    # HP bar
    bar_w, bar_h = 160, 10
    x, y = 12, 12
    pygame.draw.rect(surface, config.COLOR_WALL, (x - 2, y - 2, bar_w + 4, bar_h + 4))
    pygame.draw.rect(surface, (40, 20, 20), (x, y, bar_w, bar_h))
    frac = 0.0
    if player.stats.max_hp > 0:
        frac = max(0.0, min(1.0, player.stats.hp / player.stats.max_hp))
    pygame.draw.rect(
        surface, config.COLOR_PLAYER, (x, y, int(bar_w * frac), bar_h)
    )

    # Floor label (right side — we already draw this in DungeonState for now,
    # so this function is the forward-looking home for it).
    _ = floor
    # TODO: gold counter, minimap, companion portraits in a strip
