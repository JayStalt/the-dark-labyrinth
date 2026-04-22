"""CombatState — entered when the party engages enemies.

STUB. Nothing is wired yet. The open design question is real-time vs.
turn-based (see DESIGN.md §5.2). Once decided, this state drives the encounter
and pops itself back to ``DungeonState`` when combat resolves.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from labyrinth import config
from labyrinth.states.base import State

if TYPE_CHECKING:
    from labyrinth.entities.enemy import Enemy
    from labyrinth.entities.player import Player
    from labyrinth.game import Game


class CombatState(State):
    """Encounter screen. TODO: implement once real-time/turn-based is decided."""

    def __init__(
        self,
        game: Game,
        *,
        player: Player,
        enemies: list[Enemy],
        # TODO: pass the party (up to 4 members) once the party system exists
    ) -> None:
        super().__init__(game)
        self.player = player
        self.enemies = enemies

    def draw(self, surface: pygame.Surface) -> None:
        # Placeholder so we can see we entered the state.
        surface.fill((20, 10, 10))
        font = self.game.debug_font
        msg = font.render(
            "[COMBAT STATE — TODO] Press Esc to quit.", True, config.COLOR_TEXT
        )
        surface.blit(
            msg,
            (
                (config.SCREEN_WIDTH - msg.get_width()) // 2,
                (config.SCREEN_HEIGHT - msg.get_height()) // 2,
            ),
        )
