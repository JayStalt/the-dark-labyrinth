"""Main Game class — owns the window, clock, and state stack.

The state manager is intentionally simple: a stack of ``State`` objects. The
top of the stack is updated and drawn. States can ``push`` another state (e.g.
Dungeon pushes Dialogue when the player talks to an NPC) or ``pop`` themselves.
"""

from __future__ import annotations

import sys
from typing import TYPE_CHECKING

import pygame

from labyrinth import config

if TYPE_CHECKING:
    from labyrinth.states.base import State


class Game:
    """Owns the pygame window, clock, and the state stack."""

    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption(config.WINDOW_TITLE)
        self.screen: pygame.Surface = pygame.display.set_mode(
            (config.SCREEN_WIDTH, config.SCREEN_HEIGHT)
        )
        self.clock: pygame.time.Clock = pygame.time.Clock()
        self.running: bool = True
        self.debug_overlay: bool = config.DEBUG_OVERLAY_DEFAULT
        self._states: list[State] = []

        # Default font for debug / placeholder UI. Replace with a bitmap font
        # for the final 80s-arcade look.
        self.debug_font: pygame.font.Font = pygame.font.SysFont("monospace", 14)

    # ------------------------------------------------------------------ state stack

    def push_state(self, state: State) -> None:
        """Push a new state onto the stack. It becomes the active state."""
        self._states.append(state)
        state.on_enter()

    def pop_state(self) -> None:
        """Pop the top state. No-op if stack is empty."""
        if not self._states:
            return
        leaving = self._states.pop()
        leaving.on_exit()

    def replace_state(self, state: State) -> None:
        """Pop all states and push ``state``."""
        while self._states:
            self.pop_state()
        self.push_state(state)

    @property
    def active_state(self) -> State | None:
        return self._states[-1] if self._states else None

    # ------------------------------------------------------------------ main loop

    def run(self) -> int:
        """Run the main loop until ``self.running`` is False. Returns exit code."""
        from labyrinth.states.dungeon import DungeonState  # lazy import avoids cycles

        # Start straight in the dungeon for the MVP. Later: TitleState first.
        self.push_state(DungeonState(self))

        while self.running and self._states:
            dt_ms = self.clock.tick(config.FPS)
            dt = dt_ms / 1000.0  # seconds

            events = pygame.event.get()
            self._handle_global_events(events)

            state = self.active_state
            if state is None:
                break

            state.handle_events(events)
            state.update(dt)
            state.draw(self.screen)

            if self.debug_overlay:
                self._draw_debug_overlay()

            pygame.display.flip()

        pygame.quit()
        return 0

    # ------------------------------------------------------------------ internals

    def _handle_global_events(self, events: list[pygame.event.Event]) -> None:
        """Events that every state respects (quit, debug toggle)."""
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_F3:
                    self.debug_overlay = not self.debug_overlay

    def _draw_debug_overlay(self) -> None:
        fps = self.clock.get_fps()
        state_name = type(self.active_state).__name__ if self.active_state else "-"
        lines = [
            f"FPS: {fps:5.1f}",
            f"State: {state_name}",
            f"Stack depth: {len(self._states)}",
        ]
        # Ask the active state for extras if it wants to contribute.
        if self.active_state is not None:
            lines.extend(self.active_state.debug_lines())

        y = 4
        for line in lines:
            surf = self.debug_font.render(line, True, config.COLOR_DEBUG)
            self.screen.blit(surf, (6, y))
            y += surf.get_height() + 2


def main() -> int:
    """Script entry point."""
    try:
        return Game().run()
    except Exception:  # pragma: no cover — surfaced in dev
        pygame.quit()
        raise


if __name__ == "__main__":
    sys.exit(main())
