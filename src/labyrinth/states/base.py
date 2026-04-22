"""Base State class. Subclass for each scene (Title, Dungeon, Combat, etc.)."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from labyrinth.game import Game


class State:
    """A single scene in the game. Managed by the ``Game`` state stack."""

    def __init__(self, game: Game) -> None:
        self.game = game

    # --- lifecycle hooks ------------------------------------------------------
    def on_enter(self) -> None:
        """Called when this state becomes active (pushed or revealed)."""

    def on_exit(self) -> None:
        """Called when this state is popped."""

    # --- per-frame hooks ------------------------------------------------------
    def handle_events(self, events: list[pygame.event.Event]) -> None:  # noqa: B027
        """React to input events. Default: no-op."""

    def update(self, dt: float) -> None:  # noqa: B027
        """Advance state by ``dt`` seconds. Default: no-op."""

    def draw(self, surface: pygame.Surface) -> None:  # noqa: B027
        """Render to ``surface``. Default: no-op."""

    # --- debug ----------------------------------------------------------------
    def debug_lines(self) -> list[str]:
        """Extra lines for the F3 debug overlay. Override to contribute."""
        return []
