"""Companion — recruited party member.

STUB. The party can hold up to 3 companions alongside the player (see
DESIGN.md §5.3). Each companion is loaded from ``data/companions.json``.

Behaviour in exploration (follow leader in snake formation) and in combat
(auto-engage nearby enemies, ``atk``-gated) will live here.
"""

from __future__ import annotations

from dataclasses import dataclass

from labyrinth.entities.entity import Entity
from labyrinth.entities.stats import Stats


@dataclass
class CompanionTemplate:
    """Immutable data for a companion loaded from JSON."""

    id: str
    name: str
    role: str          # "tank" | "dps" | "support" | "skirmisher" | "caster"
    hook: str          # one-line flavor
    stats: Stats

    @classmethod
    def from_dict(cls, data: dict) -> CompanionTemplate:
        return cls(
            id=data["id"],
            name=data["name"],
            role=data.get("role", "dps"),
            hook=data.get("hook", ""),
            stats=Stats.from_dict(data.get("stats", {})),
        )


class Companion(Entity):
    """A recruited party member in the world. TODO: follow + auto-combat AI."""

    def __init__(self, *, template: CompanionTemplate, x: float, y: float) -> None:
        super().__init__(x=x, y=y, stats=Stats(**template.stats.__dict__))
        self.template = template

    # TODO: follow(leader, dt, level) — snake formation
    # TODO: update_combat(dt, level, enemies) — auto-engage nearest
