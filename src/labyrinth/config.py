"""Central configuration for The Dark Labyrinth.

Keep tweakable constants here so designers can iterate without chasing them
through the codebase. Values are grouped by concern.
"""

from __future__ import annotations

from typing import Final

# -----------------------------------------------------------------------------
# Display
# -----------------------------------------------------------------------------
SCREEN_WIDTH: Final[int] = 960
SCREEN_HEIGHT: Final[int] = 720
WINDOW_TITLE: Final[str] = "The Dark Labyrinth"
FPS: Final[int] = 60

# -----------------------------------------------------------------------------
# World / tiles
# -----------------------------------------------------------------------------
TILE_SIZE: Final[int] = 32

# Maze dimensions in CELLS (each cell occupies one tile in the final grid,
# walls included). The maze generator produces a grid sized (2 * MAZE_W + 1).
MAZE_WIDTH_CELLS: Final[int] = 25
MAZE_HEIGHT_CELLS: Final[int] = 19

# -----------------------------------------------------------------------------
# Player
# -----------------------------------------------------------------------------
PLAYER_SPEED_PPS: Final[float] = 180.0  # pixels per second
PLAYER_SPRITE_SIZE: Final[int] = 24     # drawn inside the tile with margin

# -----------------------------------------------------------------------------
# Palette (gritty dark fantasy, 80s-arcade leaning)
# Hex values kept here so all art code pulls from the same source of truth.
# Swap these per biome later by loading from data/palettes.json.
# -----------------------------------------------------------------------------
# RGB tuples
COLOR_BG: Final[tuple[int, int, int]] = (10, 8, 14)
COLOR_WALL: Final[tuple[int, int, int]] = (46, 38, 52)
COLOR_WALL_HIGHLIGHT: Final[tuple[int, int, int]] = (72, 58, 80)
COLOR_FLOOR: Final[tuple[int, int, int]] = (28, 24, 34)
COLOR_FLOOR_ACCENT: Final[tuple[int, int, int]] = (38, 32, 44)
COLOR_PLAYER: Final[tuple[int, int, int]] = (198, 66, 52)      # rusty red
COLOR_PLAYER_DARK: Final[tuple[int, int, int]] = (128, 38, 30)
COLOR_TEXT: Final[tuple[int, int, int]] = (220, 212, 196)
COLOR_TEXT_DIM: Final[tuple[int, int, int]] = (140, 132, 120)
COLOR_DEBUG: Final[tuple[int, int, int]] = (120, 220, 140)

# -----------------------------------------------------------------------------
# Game behavior
# -----------------------------------------------------------------------------
DEBUG_OVERLAY_DEFAULT: Final[bool] = False
