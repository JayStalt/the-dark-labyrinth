"""TitleState — main menu (stub).

Currently unused: the game boots straight into ``DungeonState`` for the MVP.
Wire this in once the Camp/hub screen and save/load exist.
"""

from __future__ import annotations

import pygame

from labyrinth import config
from labyrinth.states.base import State


class TitleState(State):
    """Main menu. TODO: implement."""

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(config.COLOR_BG)
        font = self.game.debug_font
        msg = font.render("[TITLE — TODO]", True, config.COLOR_TEXT)
        surface.blit(
            msg,
            (
                (config.SCREEN_WIDTH - msg.get_width()) // 2,
                (config.SCREEN_HEIGHT - msg.get_height()) // 2,
            ),
        )
