"""Tile types for the dungeon grid.

Kept as an IntEnum so grids stay memory-cheap (array of ints) and comparisons
are fast. Add new tile types here as systems grow (doors, stairs, shop floor).
"""

from __future__ import annotations

from enum import IntEnum


class Tile(IntEnum):
    WALL = 0
    FLOOR = 1
    # TODO: STAIRS_DOWN, DOOR, SHOP_FLOOR, REST_FLOOR, SHRINE, SPAWN_MARKER
