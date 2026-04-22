"""Real-time combat primitives.

Combat is **real-time** (see DESIGN.md §5.2). Most combat happens inline in
``DungeonState``; arena encounters push ``CombatState``. Either way, they
share the same primitives defined here:

- ``Hitbox``: a temporary AABB + damage payload emitted by an attack
- ``apply_hit``: damage resolution with defense + jitter + crit
- ``AttackSpec``: windup / active / recovery timings for any attack

TODO: implement attack state machine on Player & Enemy, wire hitboxes into
the world, add i-frames on dodge roll, knockback impulse on hit.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from labyrinth.entities.entity import Entity


# -----------------------------------------------------------------------------
# Attack specs
# -----------------------------------------------------------------------------

@dataclass(frozen=True)
class AttackSpec:
    """Timing + payload for a single attack action."""

    name: str
    windup_s: float       # frames where the attacker is committed but not hitting
    active_s: float       # frames where the hitbox is live
    recovery_s: float     # frames after, also committed
    damage_mult: float = 1.0
    reach: int = 28       # pixels past the entity edge
    knockback: float = 120.0
    can_crit: bool = True


LIGHT_ATTACK = AttackSpec(
    name="light", windup_s=0.08, active_s=0.10, recovery_s=0.18,
    damage_mult=1.0, reach=26, knockback=80.0,
)
HEAVY_ATTACK = AttackSpec(
    name="heavy", windup_s=0.24, active_s=0.12, recovery_s=0.38,
    damage_mult=1.9, reach=32, knockback=220.0,
)


# -----------------------------------------------------------------------------
# Hitbox
# -----------------------------------------------------------------------------

@dataclass
class Hitbox:
    """A live damaging rectangle. Consumed after hitting a target once."""

    rect: pygame.Rect
    damage: int
    source: "Entity"
    spec: AttackSpec
    ttl_s: float                # remaining active time
    already_hit: set[int]       # id()s of entities already struck this swing

    def is_dead(self) -> bool:
        return self.ttl_s <= 0.0

    def tick(self, dt: float) -> None:
        self.ttl_s -= dt


def make_hitbox(attacker: "Entity", spec: AttackSpec, facing_x: int, facing_y: int) -> Hitbox:
    """Build a hitbox projected in the direction the attacker is facing."""
    fx = facing_x or 0
    fy = facing_y or 1  # default to "down" if no facing

    attacker_rect = attacker.rect
    size = max(attacker.size, 16)
    if fx != 0 and fy == 0:
        rect = pygame.Rect(0, 0, spec.reach, size)
        if fx > 0:
            rect.midleft = attacker_rect.midright
        else:
            rect.midright = attacker_rect.midleft
    elif fy != 0 and fx == 0:
        rect = pygame.Rect(0, 0, size, spec.reach)
        if fy > 0:
            rect.midtop = attacker_rect.midbottom
        else:
            rect.midbottom = attacker_rect.midtop
    else:
        # Diagonal: a square pad in the direction of travel.
        rect = pygame.Rect(0, 0, spec.reach, spec.reach)
        cx = attacker_rect.centerx + fx * (size // 2 + spec.reach // 2)
        cy = attacker_rect.centery + fy * (size // 2 + spec.reach // 2)
        rect.center = (cx, cy)

    base_damage = int(round(attacker.stats.atk * spec.damage_mult))
    return Hitbox(
        rect=rect,
        damage=base_damage,
        source=attacker,
        spec=spec,
        ttl_s=spec.active_s,
        already_hit=set(),
    )


# -----------------------------------------------------------------------------
# Damage resolution
# -----------------------------------------------------------------------------

@dataclass
class HitResult:
    dealt: int
    crit: bool
    killed: bool


def apply_hit(
    hitbox: Hitbox,
    target: "Entity",
    *,
    rng: random.Random | None = None,
) -> HitResult | None:
    """Resolve damage from ``hitbox`` against ``target``.

    Returns ``None`` if the hit doesn't connect (already-hit, same source, or
    rectangles don't overlap). Otherwise returns a ``HitResult``.
    """
    if target is hitbox.source:
        return None
    tid = id(target)
    if tid in hitbox.already_hit:
        return None
    if not hitbox.rect.colliderect(target.rect):
        return None

    rng = rng or random
    jitter = 1.0 + rng.uniform(-0.10, 0.10)
    crit = hitbox.spec.can_crit and rng.random() < max(0.0, hitbox.source.stats.crit)
    crit_mult = 1.75 if crit else 1.0

    raw = hitbox.damage * jitter * crit_mult
    final = max(1, int(round(raw - target.stats.defense)))
    dealt = target.stats.take_damage(final)
    hitbox.already_hit.add(tid)

    return HitResult(dealt=dealt, crit=crit, killed=not target.stats.alive)
