"""DialogueState — NPC conversations with the painterly portrait art register.

STUB. Pushed on top of ``DungeonState`` when the player interacts with an NPC.
The visual style here is intentionally different from the dungeon (see
DESIGN.md §6): corridors dim/blur, a painted portrait slides in, text box
below.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from labyrinth import config
from labyrinth.states.base import State

if TYPE_CHECKING:
    from labyrinth.game import Game


class DialogueState(State):
    """One-shot NPC dialogue overlay. TODO: implement."""

    def __init__(self, game: Game, *, npc_id: str) -> None:
        super().__init__(game)
        self.npc_id = npc_id
        # TODO: load dialogue tree from data/dialogue/<npc_id>.json
        # TODO: load portrait from assets/portraits/<npc_id>.png

    def draw(self, surface: pygame.Surface) -> None:
        # Dim whatever's behind (the dungeon) to push it back visually.
        dim = pygame.Surface(surface.get_size())
        dim.set_alpha(160)
        dim.fill((0, 0, 0))
        surface.blit(dim, (0, 0))

        font = self.game.debug_font
        msg = font.render(
            f"[DIALOGUE STATE — TODO] Talking to '{self.npc_id}'. Press Esc.",
            True,
            config.COLOR_TEXT,
        )
        surface.blit(
            msg,
            (
                (config.SCREEN_WIDTH - msg.get_width()) // 2,
                config.SCREEN_HEIGHT - 60,
            ),
        )
