"""Engine module — currently a thin re-export of the package API.

Kept as a separate file so the combat package can grow (encounter tables,
spawn waves, arena director) without bloating ``__init__``. Import sites
should prefer the package-level API: ``from labyrinth.combat import ...``.
"""

from __future__ import annotations

from labyrinth.combat import (  # noqa: F401
    HEAVY_ATTACK,
    LIGHT_ATTACK,
    AttackSpec,
    Hitbox,
    HitResult,
    apply_hit,
    make_hitbox,
)
