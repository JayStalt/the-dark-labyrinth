"""Portrait renderer for NPC dialogue.

STUB. Implements the "art register shift" described in DESIGN.md §6: when
dialogue opens, the dungeon dims/blurs and a painted portrait slides in from
the side with a text box beneath.
"""

from __future__ import annotations

from pathlib import Path

import pygame

from labyrinth import config


class PortraitRenderer:
    """Loads and draws a single NPC portrait with a dimmed background."""

    def __init__(self, portrait_path: Path | str | None = None) -> None:
        self._portrait: pygame.Surface | None = None
        if portrait_path is not None:
            try:
                self._portrait = pygame.image.load(str(portrait_path)).convert_alpha()
            except (pygame.error, FileNotFoundError):
                # No asset yet — fall back to placeholder.
                self._portrait = None

    def draw(
        self,
        surface: pygame.Surface,
        *,
        slide_progress: float = 1.0,
    ) -> None:
        """Draw the portrait on the left half of the screen.

        ``slide_progress`` is 0.0 (off-screen) -> 1.0 (fully in) for the
        slide-in animation.
        """
        target_w = int(config.SCREEN_WIDTH * 0.42)
        target_h = int(config.SCREEN_HEIGHT * 0.78)
        final_x = 40
        start_x = -target_w
        x = int(start_x + (final_x - start_x) * max(0.0, min(1.0, slide_progress)))
        y = (config.SCREEN_HEIGHT - target_h) // 2

        if self._portrait is not None:
            scaled = pygame.transform.smoothscale(self._portrait, (target_w, target_h))
            surface.blit(scaled, (x, y))
        else:
            # Placeholder: a dark panel with a ? in the middle so we can see
            # where a portrait WILL go.
            panel = pygame.Surface((target_w, target_h))
            panel.fill((24, 20, 28))
            pygame.draw.rect(panel, config.COLOR_WALL_HIGHLIGHT, panel.get_rect(), 2)
            font = pygame.font.SysFont("serif", 96, bold=True)
            glyph = font.render("?", True, config.COLOR_TEXT_DIM)
            panel.blit(
                glyph,
                (
                    (target_w - glyph.get_width()) // 2,
                    (target_h - glyph.get_height()) // 2,
                ),
            )
            surface.blit(panel, (x, y))
