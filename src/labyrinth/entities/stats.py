"""Stats for any combatant.

Kept minimal and flat. Grow only when a system needs a new field. Loaded from
JSON for enemies and companions via ``from_dict``.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Stats:
    max_hp: int = 20
    hp: int = 20
    atk: int = 5
    defense: int = 2        # ``def`` is a Python keyword; keep ``defense`` in code
    spd: float = 180.0      # movement pixels/second — also used as initiative proxy
    crit: float = 0.05      # 0.0 – 1.0

    @classmethod
    def from_dict(cls, data: dict) -> Stats:
        return cls(
            max_hp=int(data.get("max_hp", 20)),
            hp=int(data.get("hp", data.get("max_hp", 20))),
            atk=int(data.get("atk", 5)),
            defense=int(data.get("def", data.get("defense", 2))),
            spd=float(data.get("spd", 180.0)),
            crit=float(data.get("crit", 0.05)),
        )

    @property
    def alive(self) -> bool:
        return self.hp > 0

    def take_damage(self, amount: int) -> int:
        """Apply damage, clamped to [0, max_hp]. Returns damage actually dealt."""
        before = self.hp
        self.hp = max(0, self.hp - max(0, amount))
        return before - self.hp

    def heal(self, amount: int) -> int:
        before = self.hp
        self.hp = min(self.max_hp, self.hp + max(0, amount))
        return self.hp - before
