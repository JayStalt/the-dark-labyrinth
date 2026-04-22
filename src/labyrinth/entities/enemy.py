"""Enemy — hostile inhabitants of the Labyrinth.

STUB. Like companions, enemies are driven by data templates loaded from
``data/enemies.json``. Each floor has an encounter table that draws from this
pool.
"""

from __future__ import annotations

from dataclasses import dataclass

from labyrinth.entities.entity import Entity
from labyrinth.entities.stats import Stats


@dataclass
class EnemyTemplate:
    """Immutable enemy data loaded from JSON."""

    id: str
    name: str
    tier: int          # 1 (outer) - 4 (deep) - 5 (minotaur)
    stats: Stats
    # TODO: ai_profile, sprite, loot_table, audio_bark

    @classmethod
    def from_dict(cls, data: dict) -> EnemyTemplate:
        return cls(
            id=data["id"],
            name=data["name"],
            tier=int(data.get("tier", 1)),
            stats=Stats.from_dict(data.get("stats", {})),
        )


class Enemy(Entity):
    """An enemy instance in the world. TODO: AI state machine + attack logic."""

    def __init__(self, *, template: EnemyTemplate, x: float, y: float) -> None:
        super().__init__(x=x, y=y, stats=Stats(**template.stats.__dict__))
        self.template = template

    # TODO: update(dt, level, player) — patrol / chase / attack states
